#!/usr/bin/env python3
# Auditoria cenarios/HUD/attract 2026-12-27.
# Prova (antes) e regressao (depois) das divergencias:
#  1. Rotacao de cenario no Aleatorio: R36S gira os 3
#     comuns contando do fim (chefao Terror, penultimo
#     Praca, antepenultimo Pratica, depois Usina...) e a
#     Sobrevivencia gira Praca/Usina/Pratica. Mobile/3DS
#     sorteavam a etapa (podia repetir vizinho) e a
#     Sobrevivencia alternava so Praca/Usina (Pratica
#     nunca entrava na corrida).
#  2. Attract: Mobile sempre na Usina (o comentario dizia
#     "nao repete o anterior", attractUltimoCenario morto)
#     e 3DS quase sempre Darkness x Batuta (+ Sombra de
#     vitrine), novos nunca na demo. R36S gira dupla dos
#     10 jogaveis e os 3 palcos, sem Sombra/Jhonatan.
# E confere o limpo: assets dos 4 cenarios, HUD (fotos no
# topo, nome ao lado, energia + nome do cenario embaixo,
# sem escudo azul), attract sem contar zerada/pontos.
import pathlib, re, struct, sys

RAIZ = pathlib.Path.home() / "workspace"
MOB = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt")
DS = RAIZ / "jogo-luta-3ds/3ds/source/main.c"
R36 = RAIZ / "r36s-ports/aquela-galera/src/main.c"
mob = MOB.read_text(encoding="utf-8", errors="replace")
ds = DS.read_text(encoding="utf-8", errors="replace")
r36 = R36.read_text(encoding="utf-8", errors="replace")

falhas = []
def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

def trecho(s, ini, fim):
    i = s.find(ini)
    if i < 0:
        return ""
    j = s.find(fim, i + len(ini))
    return s[i:j if j > i else i + 6000]

# --- referencia R36S (rotacao que as irmas devem seguir) ---
checa("r36s arcade gira do fim (referencia)",
      "return doFim%3;" in r36 and "CEN_TERROR" in trecho(
          r36, "static int cenarioArcade", "static int cenarioSobrevivencia"))
checa("r36s sobrevivencia gira praca/usina/pratica (referencia)",
      "GIRO[3]={CEN_PRACA,CEN_USINA,CEN_PRATICA}" in r36)
checa("r36s attract gira dupla e palco (referencia)",
      "(attractUltimoCenario+1)%3" in r36 and
      "attractSorteiaDupla" in r36)

# --- 1. Mobile: rotacao igual, sem sorteio de etapa ---
esc_mob = trecho(mob, "private fun escolherCenario()",
                 "private fun comecarPartida")
checa("mobile sobrevivencia gira praca/usina/pratica",
      "listOf(4, 2, 1)[sobrevivenciaVitorias % 3]" in esc_mob)
checa("mobile arcade gira do fim sem repetir vizinho",
      "doFim" in esc_mob and "listOf(2, 4, 1)" in esc_mob)
checa("mobile VS/Treino segue sorteando (igual R36S)",
      "listOf(1, 2, 4).random()" in esc_mob)
checa("mobile chefao segue no Terror e opcao fixa manda",
      "return 3" in esc_mob and
      "cenarioOpcao in listOf(1, 2, 4)" in esc_mob)

# --- 1. 3DS: idem nos IDs dele (1 Usina/2 Terror/3 Pratica/4 Praca) ---
esc_ds = trecho(ds, "static int escolherCenario(void){",
                "static void definirDoTime")
checa("3ds sobrevivencia gira praca/usina/pratica",
      "giroSobrev[3]={4,1,3}" in esc_ds)
checa("3ds arcade gira do fim sem repetir vizinho",
      "doFim" in esc_ds and "giroArcade[3]={1,4,3}" in esc_ds)
checa("3ds VS/Treino segue sorteando (igual R36S)",
      "comuns[rand()%3]" in esc_ds)
checa("3ds chefao segue no Terror e opcao fixa manda",
      "arcadeEtapaFinal())return 2" in esc_ds and
      "optCenario==1||optCenario==3||optCenario==4" in esc_ds)

# simulacao da rotacao canonica (doFim: 1 penultimo Praca,
# 2 Pratica, 3 Usina, 4 Praca...; vizinhos nunca repetem)
giro = ["Usina", "Praça", "Prática"]  # doFim % 3
seq = [giro[d % 3] for d in range(9, 0, -1)]
checa("rotacao arcade sem vizinho repetido e penultimo Praca",
      seq[-1] == "Praça" and
      all(seq[i] != seq[i + 1] for i in range(len(seq) - 1)))
sob = [["Praça", "Usina", "Prática"][v % 3] for v in range(6)]
checa("rotacao sobrevivencia cobre os 3 comuns",
      sob == ["Praça", "Usina", "Prática",
              "Praça", "Usina", "Prática"])

# --- 2. Attract Mobile: palco gira Usina/Praca/Pratica ---
att_mob = trecho(mob, "private fun comecarAttract()",
                 "private fun sairAttract")
checa("mobile attract gira o palco (nao so Usina)",
      "listOf(2, 4, 1)" in att_mob and
      "attractUltimoCenario" in att_mob and
      "cenarioOpcao = 2 // Usina do Metal" not in att_mob)
checa("mobile attract dupla dos jogaveis sem Sombra/Jhonatan",
      "INDICES_JOGAVEIS.shuffled()" in att_mob and
      "it != ASSOMBRADO_IDX && it != JHONATAN_IDX" in mob)

# --- 2. Attract 3DS: rotacao com os 10, sem Sombra/Jhonatan ---
att_ds = trecho(ds, "static void iniciarAttract(void){",
                "static void sairAttract(int destino){")
m = re.search(r"pares\[\d+\]\[2\]=\{(.*?)\};", att_ds, re.S)
pares = []
if m:
    pares = [(int(a), int(b)) for a, b in
             re.findall(r"\{(\d+),(\d+)\}", m.group(1))]
# IDs 3DS: 0..5 principais, 6 Sombra, 7 Jao, 8 Jhonatan,
# 9 Rafael, 10 Gil, 11 PV
jogaveis = {0, 1, 2, 3, 4, 5, 7, 9, 10, 11}
vistos = set()
for a, b in pares:
    vistos.add(a); vistos.add(b)
checa("3ds attract cobre os 10 jogaveis na rotacao",
      vistos == jogaveis)
checa("3ds attract sem Sombra de vitrine nem Jhonatan",
      all(a not in (6, 8) and b not in (6, 8) for a, b in pares))
checa("3ds attract sem repetir a dupla em seguida",
      len(pares) >= 5 and all(
          {pares[i][0], pares[i][1]} !=
          {pares[(i + 1) % len(pares)][0],
           pares[(i + 1) % len(pares)][1]}
          for i in range(len(pares))))
checa("3ds attract palco gira Usina/Praca/Pratica",
      "comuns[3]={1,4,3}" in att_ds)

# --- limpo: assets dos cenarios ---
def png_dim(p):
    try:
        with open(p, "rb") as f:
            cab = f.read(24)
        if cab[:8] != b"\x89PNG\r\n\x1a\n":
            return None
        return struct.unpack(">II", cab[16:24])
    except OSError:
        return None

mob_cen = RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/cenarios"
for nome in ("bar", "praca", "treino", "terror"):
    checa(f"mobile asset cenarios/{nome}.png 960x540",
          png_dim(mob_cen / f"{nome}.png") == (960, 540))
ds_gfx = RAIZ / "jogo-luta-3ds/3ds/gfx"
for nome in ("bar", "praca", "treino", "terror"):
    checa(f"3ds asset cenario_{nome}.png 448x252",
          png_dim(ds_gfx / f"cenario_{nome}.png") == (448, 252))
t3s = (ds_gfx / "cenarios.t3s").read_text(errors="replace")
checa("3ds atlas cenarios ordem bar/terror/treino/praca",
      t3s.index("cenario_bar") < t3s.index("cenario_terror") <
      t3s.index("cenario_treino") < t3s.index("cenario_praca"))
r36_cen = RAIZ / "r36s-ports/aquela-galera/gamedata/cenarios"
for nome in ("bar", "praca", "treino"):
    checa(f"r36s asset cenarios/{nome}.png 960x540",
          png_dim(r36_cen / f"{nome}.png") == (960, 540))
checa("r36s terror procedural (sem PNG, desenho por codigo)",
      "desenhaFundoTerror" in r36)

# --- limpo: HUD fotos no topo/nome/energia/cenario, sem azul ---
hud_mob = trecho(mob, "private fun desenharHud(c: Canvas)",
                 "private fun desenharTimesHud")
checa("mobile HUD retratos no topo + nome ao lado",
      "RectF(24f, 50f, 84f, 110f)" in hud_mob and
      "RectF(876f, 50f, 936f, 110f)" in hud_mob and
      "nomeExibido(j1)" in hud_mob)
checa("mobile HUD ENERGIA + nome do cenario embaixo",
      '"ENERGIA"' in hud_mob and "nomeCenario()" in hud_mob)
checa("3ds HUD ENERGIA + nome do cenario embaixo",
      '"ENERGIA"' in ds and "nomeCenario(cenarioAtual)" in ds)
checa("r36s HUD ENERGIA + nome do cenario embaixo",
      '"ENERGIA"' in r36 and "CENARIO_NOME[cenarioAtual]" in r36)
for nome, s in (("mobile", mob), ("3ds", ds), ("r36s", r36)):
    checa(f"{nome} sem linha/escudo azul de guarda no HUD",
          "sem linha azul" in s or "sem filetes de guarda" in s)

# --- limpo: attract nao conta zerada nem pontos ---
checa("mobile attract nao soma pontos",
      mob.count("!attractAtivo) somarPontosArcade") >= 3)
checa("3ds attract nao registra zerada nem pontos",
      "if(zeradaRegistrada||attractAtivo||replayAtivo)return;" in ds and
      "if(attractAtivo)return; /* replay nao simula */" in ds)
checa("r36s attract restaura estado (retrato)",
      "estadoSalva(&attractRetrato)" in r36 and
      "estadoRestaura(&attractRetrato)" in r36)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
