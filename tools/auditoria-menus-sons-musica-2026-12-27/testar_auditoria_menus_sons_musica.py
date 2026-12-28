#!/usr/bin/env python3
# Auditoria menus/sons/musica 2026-12-27: tabela canonica de
# musica por tela nas tres versoes (splash silencio; intro/
# historia tema do show/Praca; luta/attract/VS/replay tema do
# palco; opcoes da pausa tema do palco; cutscene final cena0
# Usina, cena1-2 Praca, cena3 menu; resto menu), sons de menu,
# opcoes Som/Musica persistidas, narrador emocao 3/5/7+ (TTS
# embutida, sem voz gravada), sem sobrepor duas musicas.
import pathlib, re, sys
R = pathlib.Path.home() / "workspace"
mob = (R/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (R/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
dsa = (R/"jogo-luta-3ds/3ds/source/audio.c").read_text(errors="ignore")
r36 = (R/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# --- tabela canonica: Mobile (referencia do show 2026-12-22) ---
m = re.search(r"fun temaMusicaDesejado\(\).*?\n    \}", mob, re.S)
tema_mob = m.group(0) if m else ""
ok("Mobile splash silencio", "Tela.SPLASH -> -1" in tema_mob)
ok("Mobile intro/historia tema Praca(4)",
   "Tela.INTRO -> 4" in tema_mob and "Tela.HISTORIA_INICIO -> 4" in tema_mob)
ok("Mobile luta/attract/opcoes-pausa tema do palco",
   "Tela.LUTA || tela == Tela.ATTRACT" in tema_mob
   and "Tela.OPCOES && opcoesDeLuta" in tema_mob)
ok("Mobile cutscene cena0 Usina(2), cena1-2 Praca(4), cena3 menu",
   "cutsceneCena == 0 -> 2" in tema_mob
   and "cutsceneCena in 1..2 -> 4" in tema_mob)

# --- 3DS: mesma tabela (MUSICA_PRACA=4, USINA=1, MENU=0) ---
m = re.search(r"static void audioTick\(void\)\{.*?\n\}", ds, re.S)
tick = m.group(0) if m else ""
ok("3DS splash silencio", "TELA_SPLASH?-1" in tick)
ok("3DS intro/historia tema Praca", "MUSICA_PRACA" in tick
   and "TELA_INTRO" in tick and "TELA_HISTORIA_INICIO" in tick)
ok("3DS luta/opcoes-pausa tema do palco",
   "TELA_LUTA||optVeioDaPausa" in tick)
ok("3DS ending cena0 Usina, cena1-2 Praca, resto menu",
   "endingCena==0?MUSICA_USINA" in tick
   and "endingCena<=2?MUSICA_PRACA" in tick)

# --- R36S: tema 0 Usina/menu, 1 Praca, 2 Pratica, 3 Terror ---
m = re.search(r"musicaIntensidade =\n.*?musicaTema=.*?;\n", r36, re.S)
trecho = m.group(0) if m else ""
ok("R36S intro/historia tema Praca(1)",
   "TELA_INTRO||tela==TELA_HISTORIA_INICIO)?1" in trecho)
ok("R36S luta/attract/VS/replay tema do palco",
   "clampi(cenarioAtual,0,3)" in trecho and "TELA_VS" in trecho)
ok("R36S final cena0 Usina forte, cena1-2 Praca, cena3 menu",
   "finalCena(finalT)<=2)?1:" in trecho
   and "finalCena(finalT)==1||" in trecho
   and "finalCena(finalT)==2)?1:0" in trecho)
ok("R36S pausa na luta tema do palco, intensidade baixa",
   "(pausa?0:(ehChefao()?2:1))" in trecho)

# --- sem sobrepor: uma musica por vez nas tres ---
ok("Mobile para a anterior e guarda geracao",
   "pararMusica()\n        musicaTema = tema" in mob
   and "geracao == musicaGeracao" in mob)
ok("3DS limpa canal de musica ao trocar",
   "ndspChnWaveBufClear(CANAL_MUSICA)" in dsa)
ok("R36S sequenciador unico no callback",
   r36.count("musicaGera(buf,m,musicaIntensidade)") == 1)

# --- sons de menu mover/confirmar/voltar/erro nas tres ---
ok("Mobile somMenu mover/confirmar/voltar/erro",
   '"mover", "roleta" -> 0.55f' in mob and "fun somMenu" in mob)
ok("3DS sons de menu no enum",
   all(s in (R/"jogo-luta-3ds/3ds/source/audio.h").read_text(errors="ignore")
       for s in ("SOM_MENU_MOVER","SOM_MENU_CONFIRMAR",
                 "SOM_MENU_VOLTAR","SOM_MENU_ERRO")))
ok("R36S somMenu/somConfirma/somVolta",
   "static void somMenu(void)" in r36
   and "static void somConfirma(void)" in r36
   and "static void somVolta(void)" in r36)

# --- opcoes Som/Musica ligadas/desligadas e persistidas ---
ok("Mobile op_som/op_musica salvos e lidos",
   'lerBool("op_som"' in mob and 'putBoolean("op_musica"' in mob)
ok("3DS optSom/optMusica no audioTick",
   "optSom,optMusica" in ds)
ok("R36S musica/efeitos salvos na config",
   '"musica"' in r36 and '"efeitos"' in r36)
ok("desligar musica para na hora nas tres",
   "else pararMusica()" in mob
   and "int desejada=musicaLigada?musicaDesejada:-1;" in dsa
   and "if(musicaLigada) musicaGera" in r36)

# --- narrador emocao 3/5/7+ (TTS embutida, sem voz gravada) ---
ok("narrador volume 3<5<7 nas tres",
   "3 -> 0.90f; 5 -> 0.95f; else -> 1.0f" in mob
   and "marco==3?0.72f:marco==5?0.82f:0.88f" in dsa
   and "golpes==3?0.90f:golpes==5?0.95f:1.0f" in r36)

print(f"\nFALHAS {len(falhas)}: {falhas}")
sys.exit(1 if falhas else 0)
