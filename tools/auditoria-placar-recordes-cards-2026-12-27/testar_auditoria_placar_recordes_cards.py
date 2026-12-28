#!/usr/bin/env python3
# Auditoria placar/recordes/cards-galeria 2026-12-27.
# Prova (antes) e regressao (depois) dos defeitos:
#  1. Mobile: rodape das Pontuacoes dizia "SOMBRA jogavel"
#     mesmo com 0 zeradas (R36S ja era condicional).
#  2. Jhonatan vindo de save antigo aparecia no placar das
#     tres (nome/retrato); igual PvP/replay, vira Darkness
#     mantendo os pontos.
#  3. R36S: recorde do Arcade/Sobrevivencia zerando com o
#     Sombra registrava o estilo copiado, nao SOMBRA
#     (Mobile/3DS registram o Sombra).
# E confere o limpo: cards 11 sem Jhonatan, gira frente/
# verso, libera ao zerar, recorde salva e volta.
import pathlib, re, sys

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
    return s[i:j if j > i else i + 4000]

# 1. Mobile rodape condicional
pont = trecho(mob, "private fun desenharPontuacoes",
              "// ---- cutscene")
checa("mobile rodape SOMBRA so com zerada",
      "arcadeZeradas > 0" in pont and
      "zere pra liberar a SOMBRA" in pont)
checa("r36s subtitulo SOMBRA condicional (referencia)",
      "zeradasArcade>0" in r36 and
      "ZERE PRA LIBERAR A SOMBRA" in r36)

# 2. Jhonatan de save antigo fora do placar (vira Darkness)
carrega = trecho(mob, "private fun carregarRecordes",
                 "private fun salvarRecordes")
checa("mobile recorde JHONATAN antigo vira DARKNESS",
      "JHONATAN" in carrega and "DARKNESS" in carrega)
conf = trecho(mob, "private fun confirmarRecorde",
              "private fun iniciarEnding")
checa("mobile confirmarRecorde saneia quem",
      "sanearQuem(selJogador)" in conf)
ler = trecho(ds, "static int lerSaveArquivo",
             "static void carregarPontos")
checa("3ds placar quem=Jhonatan vira Darkness na leitura",
      "IDX_JHONATAN" in ler)
reg = trecho(ds, "static void registrarPontos",
             "static int pontosComMultiplicador")
checa("3ds registrarPontos saneia lider Jhonatan",
      "IDX_JHONATAN" in reg)
sob = trecho(ds, "static int lerSobrevivenciaArquivo",
             "static void salvarSobrevivencia")
checa("3ds recorde sobrevivencia Jhonatan saneado",
      "IDX_JHONATAN" in sob)
val = trecho(r36, "static int recordeValido",
             "static int recordeAntes")
checa("r36s recorde aceita SOMBRA (11) e nao Jhonatan cru",
      "CH_SOMBRA" in val)
carga = trecho(r36, "static void placarCarrega",
               "static int placarSalva")
checa("r36s placar antigo Jhonatan vira Darkness",
      "CH_JHONATAN" in carga)
ins = trecho(r36, "static int placarInsere",
             "static int pontosEncerraCorrida")
checa("r36s placarInsere saneia Jhonatan",
      "CH_JHONATAN" in ins)

# 3. R36S recorde do Sombra = SOMBRA, nao estilo copiado
encerra = trecho(r36, "static int pontosEncerraCorrida",
                 "static int placarZeradasVisiveis")
checa("r36s recorde arcade lider Sombra grava 11",
      "CH_SOMBRA" in encerra and "equipeShadow" in encerra
      and "F[0].shadow" in encerra)
des = trecho(r36, "static void desenhaPlacar",
             "enum { CENA_ENTRADA")
checa("r36s placar desenha SOMBRA sem estourar CHAR_NAME",
      "CH_SOMBRA" in des and '"SOMBRA"' in des)
sobr = trecho(r36, "static void sobrevivenciaEncerraCorrida",
              "static void anuncia")
checa("r36s recorde sobrevivencia Sombra grava 11",
      "CH_SOMBRA" in sobr and "F[0].shadow" in sobr)
checa("r36s config sobrevivencia aceita lutador 11",
      "m[2]<=CH_SOMBRA" in r36)
checa("r36s placar sobrevivencia desenha SOMBRA",
      des.count("CH_SOMBRA") >= 2)

# Limpo conferido: cards/galeria
checa("mobile galeria 11 (ORDEM sem Jhonatan, Sombra ultimo)",
      "INDICES_JOGAVEIS + ASSOMBRADO_IDX" in mob and
      "it != ASSOMBRADO_IDX && it != JHONATAN_IDX" in mob)
checa("mobile card gira frente/verso e reseta na abertura",
      "fun virarCardFicha" in mob and
      "fun resetarGiroCardFicha" in mob and
      "desenharVersoCard" in mob)
checa("3ds cards total 11 sem Jhonatan + gira",
      "i!=IDX_JHONATAN&&cardLiberado(i)" in ds and
      "static void cardsVirar" in ds)
checa("r36s cards ordem 11 sem Jhonatan + gira",
      "CARD_ORDEM[11]={0,1,2,3,4,5,6,8,9,10,11}" in r36
      and "static void fichasVira" in r36)
checa("recorde salva e volta nas tres",
      "salvarRecordes()" in mob and "carregarRecordes()" in mob
      and "salvarPontos()" in ds and "carregarPontos" in ds
      and "placarSalva()" in r36 and "placarCarrega()" in r36)
checa("pontuacao qualifica/registra 1x",
      "pontuacaoQualifica" in mob
      and "if(pontosRegistrado||pontosArcade<=0)return;" in ds
      and "pontosCorridaRegistrada" in r36)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
