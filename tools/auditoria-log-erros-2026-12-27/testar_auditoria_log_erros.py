#!/usr/bin/env python3
# Auditoria log/erros/tela de erro (2026-12-27): compila o
# log_jogo.c REAL (copia R36S, identica a do 3DS) no host e
# exercita abertura/tela/erro repetido/rotacao/storage
# falhando/sessao anterior/crash por sinal. Mobile: checagens
# estaticas do LogJogo/TelaErroView no MainActivity.kt.
import os, re, subprocess, sys, tempfile
from pathlib import Path

RAIZ = Path.home() / "workspace"
FALHAS = []
def ok(cond, nome):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: FALHAS.append(nome)

HARNESS = r'''
#include "log_jogo.h"
#include <signal.h>
#include <stdio.h>
#include <string.h>
int main(int argc, char **argv) {
    const char *modo = argc > 1 ? argv[1] : "basico";
    logJogoIniciar(NULL, "9.9.9-teste");
    if (!strcmp(modo, "basico")) {
        logJogoTela("MENU");
        logJogoTela("MENU"); /* repetida: ignorada */
        logJogoTela("LUTA");
        logJogo("ERRO", "teste_erro", "linha1\nlinha2\tfim");
        logJogoEncerrar("saiu_pelo_jogo");
    } else if (!strcmp(modo, "repetido")) {
        int i;
        for (i = 0; i < 10; i++)
            logJogo("ERRO", "atlas_falhou", "mesmo erro");
        logJogoEncerrar("saiu");
    } else if (!strcmp(modo, "crash")) {
        logJogoTela("LUTA");
        raise(SIGSEGV);
        return 3;
    } else { /* rotacao / storage: so abrir e gravar */
        logJogo("INFO", "depois_da_rotacao", "gravou=1");
        logJogoEncerrar("saiu");
    }
    return 0;
}
'''

def rodar(exe, modo, caminho):
    env = dict(os.environ, AQUELA_GALERA_LOG=str(caminho))
    return subprocess.run([str(exe), modo], env=env,
                          capture_output=True, text=True, timeout=30)

def main():
    tmp = Path(tempfile.mkdtemp(prefix="auditoria-log-"))
    (tmp / "harness.c").write_text(HARNESS)
    src = RAIZ / "r36s-ports/aquela-galera/src"
    exe = tmp / "harness"
    r = subprocess.run(["cc", "-O1", "-Wall", "-I", str(src),
                        str(tmp / "harness.c"), str(src / "log_jogo.c"),
                        "-o", str(exe)], capture_output=True, text=True)
    ok(r.returncode == 0, "compila log_jogo.c real no host")
    if r.returncode: print(r.stderr); return 1
    # copias 3DS x R36S identicas (mesmo modulo)
    ok((RAIZ/"jogo-luta-3ds/3ds/source/log_jogo.c").read_bytes()
       == (src/"log_jogo.c").read_bytes(), "log_jogo.c 3DS == R36S")

    # basico: abertura/versao/tela sem repetir/erro 1 linha/fim limpo
    log = tmp/"basico.log"; r = rodar(exe, "basico", log)
    t = log.read_text() if log.exists() else ""
    ok(r.returncode == 0 and "app_iniciou" in t and "versao=9.9.9-teste" in t,
       "abertura grava versao")
    ok(t.count("MENU -> LUTA") == 1 and t.count("-> MENU") == 1,
       "tela repetida nao duplica")
    ok("linha1 linha2 fim" in t, "detalhe com quebra vira uma linha")
    ok("encerramento_limpo" in t, "encerramento limpo gravado")

    # erro repetido em loop: cortado depois de 3
    log = tmp/"repetido.log"; rodar(exe, "repetido", log)
    t = log.read_text() if log.exists() else ""
    ok(t.count("atlas_falhou") == 3, "erro repetido cortado em 3 (C)")

    # sessao anterior sem encerramento vira aviso na abertura
    log = tmp/"aberta.log"
    log.write_text("2026-12-27 10:00:00 | s1 | INFO | app_iniciou | versao=x | tela=-\n"
                   "2026-12-27 10:01:00 | s1 | INFO | tela | MENU -> LUTA | tela=LUTA\n")
    rodar(exe, "basico", log); t = log.read_text()
    ok("sessao_anterior_sem_encerramento" in t, "sessao aberta detectada")

    # rotacao normal: >512KiB vai pra .1 e o novo comeca pequeno
    log = tmp/"rotacao.log"; log.write_bytes(b"x"*(512*1024+100))
    rodar(exe, "rotacao", log)
    ok(Path(str(log)+".1").exists() and log.stat().st_size < 4096
       and "depois_da_rotacao" in log.read_text(), "rotacao normal 512KiB")

    # DEFEITO: rotacao bloqueada (.1 e diretorio nao vazio, SD
    # travado/corrompido) nao pode deixar o log crescer sem teto
    log = tmp/"bloqueada.log"; log.write_bytes(b"x"*(512*1024+100))
    velho = Path(str(log)+".1"); velho.mkdir(); (velho/"preso").write_text("x")
    rodar(exe, "rotacao", log)
    ok(log.stat().st_size < 4096 and "depois_da_rotacao" in log.read_text(),
       "rotacao bloqueada respeita o teto (nao cresce sem fim)")

    # storage falhando (pasta inexistente): nao trava nem fecha
    r = rodar(exe, "rotacao", tmp/"nao-existe"/"aquela-galera.log")
    ok(r.returncode == 0, "storage falhando nao trava o jogo (C)")

    # crash por sinal: linha crash_sinal com a ultima tela
    log = tmp/"crash.log"; r = rodar(exe, "crash", log)
    t = log.read_text() if log.exists() else ""
    ok(r.returncode != 0 and "crash_sinal" in t, "crash grava crash_sinal")
    ok(re.search(r"crash_sinal.*tela=LUTA", t) is not None,
       "crash_sinal diz a ultima tela")

    # ---- Mobile (estatico no fonte real) ----
    kt = (RAIZ/"jogo-luta-3ds/mobile/app/src/main/java/br/com/"
          "darknessmetal7/guigofighters/MainActivity.kt").read_text()
    ini = kt.index("object LogJogo"); fim = kt.index("class AppJogo")
    bloco = kt[ini:fim]
    ok("app_iniciou" in bloco and "512L * 1024L" in bloco,
       "mobile abertura + teto 512KiB")
    ok("renameTo" in bloco and re.search(r"if\s*\(\s*!.*renameTo|=\s*.*renameTo", bloco),
       "mobile confere o resultado da rotacao (renameTo)")
    ok("ultimoEvento" in bloco and "repetidos" in bloco,
       "mobile corta erro repetido igual ao C")
    ok(re.search(r"fun registrar\([^)]*\)\s*:\s*Boolean", bloco) is not None
       and "if (!registrar(" in bloco,
       "mobile erro repetido nao grava a pilha de novo")
    ok("while (restante" in bloco, "mobile pula o rabo do log ate o fim")
    # sem dado pessoal: nada de IP/hostname/texto digitado no log
    ok(not re.search(r"getHost|InetAddress|ANDROID_ID|getString\(.*nome",
                     bloco), "mobile log sem dado pessoal")
    # tela de erro escala com a largura (retrato estreito nao corta)
    ini = kt.index("class TelaErroView"); fim = kt.index("class MainActivity")
    tela = kt[ini:fim]
    ok("coerceIn" in tela and "width" in tela,
       "tela de erro mobile escala com a largura")
    # 3DS/R36S tem tela de erro propria
    c3 = (RAIZ/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
    cr = (RAIZ/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
    ok("O jogo nao abriu desta vez" in c3 and "logJogoCaminho" in c3,
       "3DS tela de erro com caminho do log")
    ok("logTelaErro" in cr and "SDL_ShowSimpleMessageBox" in cr,
       "R36S tela de erro com caminho do log")

    print(f"\nFALHAS {len(FALHAS)}")
    return 1 if FALHAS else 0

if __name__ == "__main__":
    sys.exit(main())
