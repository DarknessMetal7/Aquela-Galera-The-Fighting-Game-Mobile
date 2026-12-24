#!/usr/bin/env python3
"""Testes estaticos da 0.30.0 (estilos KOF da turma).
Sem compilador Kotlin local: confere no MainActivity.kt que
cada estilo entrou, que os temas removidos nao voltaram como
mecanica/texto visivel e que ninguem solta projetil."""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text()
GRADLE = (RAIZ / "app/build.gradle.kts").read_text()
falhas = []

def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)

ok('versionName = "0.30.0"' in GRADLE and "versionCode = 79" in GRADLE,
   "versao 0.30.0 / code 79")

# Ninguem solta projetil: funcao vazia e nenhum pendente ligado
ok("vazio de proposito (0.30.0): sem projetil pra ninguem" in KT,
   "soltarProjetil vazio")
ok("projetilPendente = true" not in KT,
   "nenhum especial agenda projetil")
for tema in ["ondaRiff = l.def.nome", "folhaTech = l.def.nome",
             "raioCibernetico = l.def.nome",
             "notaMusical = l.def.nome"]:
    ok(tema not in KT, f"sem spawn de {tema.split()[0]}")

# Temas removidos nao sao ligados como mecanica
for campo in ["lagT = 2.0f", "lagT = max", "escudoT = 2.2f",
              "escudoT = max", "overclockT = 3.2f"]:
    ok(campo not in KT, f"sem ligar {campo}")
# Textos visiveis sem os temas antigos
visivel = re.findall(r'"([^"]*)"', KT)
for proibido in ["CARREGANDO", "OVERCLOCK", "Teclado Voador",
                 "Lag carregando", "Escudo Overclock",
                 "Campo Magnético", "Punho Voltaico",
                 "Programador Lerdo", "SOCÃO", "BEAT"]:
    ok(not any(proibido in t for t in visivel),
       f"texto visivel sem '{proibido}'")

# Cada estilo presente
for rotulo in ["Ombrada Pesada", "Agarrão Forte",
               "Giro que Troca de Lado", "Chute Rodado",
               "Chute Rodado Esforçado", "Crítico Atrapalhado!",
               "Projeção de Judô", "Queda Pesada",
               "Contra-Ataque de Judô", "Avanço Baixo Preciso",
               "Sumiço pelas Costas", "Sumiço Curto",
               "Giro que Muda de Lado", "Esforço do Piu"]:
    ok(rotulo in KT, f"golpe '{rotulo}'")
ok("trocarDeLado(l, outro)" in KT, "Nuscas troca de lado no acerto")
ok("l.costasT = 0.9f" in KT and "pelas Costas" in KT,
   "Alex bonus pelas costas")
ok("alvo.contraT > 0f" in KT, "Mushi contra-ataque de agarrão")
ok("val agarrao = atacante.golpeAgarrao" in KT and
   "!ignorarDefesa && !agarrao" in KT,
   "agarrão ignora defesa")
ok('tipo == "taunt") "pato" else tipo' in KT,
   "Piu quack sempre no taunt")
# Darkness/expressoes da 0.29.0 intactos
ok("Garras das Trevas" in KT and "desenharTrilhasGarra" in KT,
   "garras do Darkness intactas")
ok("expressaoAtual" in KT and "desenharExpressao" in KT,
   "expressoes por estado intactas")
# PvP aditivo
ok("l.contraT.toString(), l.costasT.toString()" in KT and
   "if (v.size > 58)" in KT, "snapshot PvP aditivo 0.30.0")
# Comandos pt-BR novos
for txt in ["Ninguém solta projétil", "BATUTA força bruta",
            "NUSCAS giro rápido", "MUSHI judô",
            "ALEX preciso", "PIU esforçado atrapalhado"]:
    ok(txt in KT, f"comandos: '{txt}'")

print("\n%d falhas" % len(falhas))
sys.exit(1 if falhas else 0)
