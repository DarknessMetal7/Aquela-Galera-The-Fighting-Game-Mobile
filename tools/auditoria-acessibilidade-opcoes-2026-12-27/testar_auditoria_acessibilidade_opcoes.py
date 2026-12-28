#!/usr/bin/env python3
"""Auditoria acessibilidade/opcoes 2026-12-27 (host, sem aparelho).

Prova o defeito: a opcao Flashes Reduzidos/Desligados nao cobria
piscadas do titulo/intro nem o flash branco do sprite no 3DS
(reduzido = forca cheia), e no Mobile o desenho reserva piscava
a 28Hz e o flash vermelho da intro ignorava a escala.
Depois da correcao, tudo isso fica firme/escalado fora do Normal.
Tambem confere persistencia/clamp e que nenhuma opcao e morta.
"""
import pathlib, re, sys
ROOT = pathlib.Path.home() / "workspace"
MOB = (ROOT/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS = (ROOT/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (ROOT/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ")+nome)
    if not cond: falhas.append(nome)

# --- defeito: piscadas/flash fora da opcao ---
ok("mobile titulo/intro firme fora do Normal",
   MOB.count("acessFlash != 0 ||\n                    (tempoGlobal * 1.4f)") +
   MOB.count("acessFlash != 0 || (tempoGlobal * 1.4f)") >= 2)
ok("mobile pontuacoes firme fora do Normal",
   "acessFlash != 0 ||\n                    (tempoGlobal * 1.4f) % 1f < 0.72f" in MOB or
   MOB.count("acessFlash != 0") >= 5)
ok("mobile flash vermelho intro escalado",
   "kFlash * 90f * escalaFlashAcess()" in MOB)
ok("mobile desenho reserva sem piscar fora do Normal",
   "val piscando = acessFlash == 0 && l.piscar > 0f" in MOB)
ok("mobile luz aviso guindaste firme/escalada",
   "escalaFlashAcess()" in MOB.split("luz de aviso")[1][:400] if "luz de aviso" in MOB else False)
ok("3ds sprite flash reduzido a 35% (nao forca cheia)",
   DS.count("0.75f*escalaFlashAcess()") >= 2)
ok("3ds titulo/intro firme fora do Normal",
   DS.count("acessFlashes!=0||(frame/26)%2==0") >= 2)
ok("r36s titulo firme fora do Normal",
   "acessFlash!=0||(t%60)<42" in R36)

# --- persistencia / clamp / opcao viva ---
for nome, txt, chaves in [
  ("mobile", MOB, ["op_acess_flash","op_acess_tremor","op_acess_vibracao",
                    "op_acess_indicadores","op_acess_contraste","op_tamanho_toque",
                    "op_dificuldade","op_som","op_musica"]),
  ("3ds", DS, ["RFAC1","acessFlashes","acessTremor","acessForma","acessContraste"]),
  ("r36s", R36, ["acess_flash=","acess_tremor=","acess_indicadores=","acess_contraste="])]:
    for c in chaves:
        ok(f"{nome} persiste {c}", txt.count(c) >= 2)
ok("mobile clamp acess 0..2", MOB.count(".coerceIn(0, 2)") >= 4)
ok("3ds faixa acess validada", "v[0]<0||v[0]>2||v[1]<0||v[1]>2" in DS)
ok("r36s clamp acess 0..2", R36.count("clampi(v,0,2)") >= 2)
# nenhuma opcao morta: var usada fora de declaracao/save/menu
for nome, txt, vars_ in [
  ("mobile", MOB, ["acessFlash","acessTremor","acessVibracao","acessIndicadores",
                    "acessContraste","acessLeitura","acessPausaFoco","tamanhoToqueOpcao"]),
  ("3ds", DS, ["acessFlashes","acessTremor","acessForma","acessContraste"]),
  ("r36s", R36, ["acessFlash","acessTremor","acessIndicadores","acessContraste"])]:
    limpo = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
    for v in vars_:
        ok(f"{nome} {v} viva", len(re.findall(r"\b"+v+r"\b", limpo)) >= 6)
# tamanho botoes: raio+margem escala junto (40*escala)
ok("mobile tamanho toque escala desenho+area",
   "pos[2] * escalaToque" in MOB and "margem * escalaToque" in MOB)
print(f"FALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
