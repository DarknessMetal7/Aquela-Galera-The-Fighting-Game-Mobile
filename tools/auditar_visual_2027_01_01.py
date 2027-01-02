#!/usr/bin/env python3
"""Auditoria visual Mobile 2027-01-01 (host, sem aparelho).

Confere no fonte: efeitos/flash parcial, cenarios com vida e luz
do lugar, gravidade/pushbox/crossup, fluxo inicio-meio-fim,
musica por cenario, versao. Exit 1 em defeito duro.
"""
import pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
KT = (BASE / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(errors="ignore")
GRADLE = (BASE / "app/build.gradle.kts").read_text()
falhas = []

def check(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok:
        falhas.append(nome)

def trecho(inicio, fim):
    a = KT.index(inicio)
    return KT[a:KT.index(fim, a)]

# versao: consistencia codigo x gradle (sem pino fixo que apodrece
# a cada bump de outra frente; conferido 2027-01-02)
_m_kt = re.search(r'VERSAO_JOGO = "([^"]+)"', KT)
_m_gr = re.search(r'versionName = "([^"]+)"', GRADLE)
_m_cd = re.search(r"versionCode = (\d+)", GRADLE)
check("VERSAO_JOGO == Gradle versionName",
      bool(_m_kt and _m_gr and _m_kt.group(1) == _m_gr.group(1)))
check("Gradle versionCode presente",
      bool(_m_cd and int(_m_cd.group(1)) > 0))

# flash parcial: mistura, nao silhueta branca inteira; tela <=52/255
check("flash sprite parcial 0.42+148",
      "0.42f, 0f, 0f, 0f, 148f" in KT)
check("flash tela teto 52", "alfaFlash * 52f" in KT)
check("sem silhueta branca 1,0/255 no flash",
      "1f, 0f, 0f, 0f, 255f" not in KT)

# efeitos: tipos e tetos
for tipo in ["0 -> { // poeira", "1 -> { // anel de choque",
             "2 -> { // speedline", "5 -> { // nucleo",
             "6 -> { // rachadura", "7 -> { // folha",
             "8 -> { // corte", "9 -> { // anel de bounce",
             "10 -> { // anel de tatame"]:
    check("efeito " + tipo.split("// ")[1], tipo in KT)
check("teto particulas 220", "particulas.size > 220" in KT)
check("teto efeitos 180", "efeitos.size > 180" in KT)
check("particula gravidade 700", "pt[3] += 700f * dt" in KT)
check("projetil clash anula", "projeteis opostos se ANULAM" in KT)
check("projetil caixa x hurtbox", "contatoCaixaMulti(caixaProj, alvo)" in KT)

# cenarios: 7 assets, vida por cenario, neon so palco fechado
cen = BASE / "app/src/main/assets/cenarios"
for nome in ["bar", "garage", "amarelinho", "praca_manha",
             "praca_tarde", "praca_noite", "terror"]:
    check("asset " + nome, (cen / f"{nome}.png").exists())
neon = trecho("private fun desenharLuzNeonPalco",
              "private fun desenharCenario")
check("neon so 2/5/6",
      "cenario != 2 && cenario != 5 && cenario != 6" in neon)
vida = trecho("private fun desenharVidaCenario",
              "private fun desenharUsinaViva")
for ramo in ["1, 4 ->", "2 -> { // Usina", "3 -> { // Chatuba",
             "5 -> { // Amarelinho", "6 -> { // Garage",
             "7 -> { // Praca noite"]:
    check("vida cenario " + ramo, ramo in vida)
check("publico fundo mexe", "desenharEspectadorFundo" in vida)
check("plateia frente mexe", "PLATEIA_VISIVEL" in vida)
luz = trecho("val corLuz = when (cenario)", "val chaveFeixe")
check("corLuz 7 cenarios", luz.count("intArrayOf") == 7)
amb = trecho("private fun desenharAmbiente",
             "private fun espelhoNaTela")
check("ambiente 7 cores", amb.count("Color.argb(alfa") == 7)
check("poeira cor por cenario", "fun corPoeiraCenario" in KT)
check("musica tema = cenario na luta",
      "tela == Tela.LUTA || tela == Tela.ATTRACT ->\n"
      "            cenario.coerceIn(1, 7)" in KT)
check("cenario por oponente arcade",
      "0 -> return 2; 1 -> return 6; 4 -> return 1" in KT)

# gravidade / knockdown / pushback / canto / crossup
check("gravidade assimetrica 1.08/1.16/1.38",
      all(s in KT for s in ["vy > 140f -> 1.08f",
                            "vy < -140f -> 1.38f", "else -> 1.16f"]))
check("pouso apanhando desliza", "pousoApanhando" in KT)
check("caidoT segura no ar 0.44",
      "min(l.caidoT + dt, 0.44f)" in KT)
check("crossup passa por cima >115",
      "abs(j1.y - j2.y) > 115f" in KT)
check("pushbox canto clamp 50..VW-50",
      KT.count("coerceIn(50f, VW - 50f)") >= 6)
check("virar so livre no chao", "fun podeVirar" in KT)
check("ritmo 0,65x passo 25641026", "25_641_026L" in KT)

# fluxo inicio-meio-fim
for fn in ["mostrarLogoDesenvolvedora", "iniciarIntroVideo",
           "desenharTitulo", "desenharMenu", "desenharDificuldade",
           "desenharSelecao", "desenharHistoriaInicio",
           "desenharCreditos", "desenharFichas",
           "gravarJogoSalvo", "carregarJogoSalvo",
           "salvarOpcoes", "carregarOpcoes"]:
    check("fluxo " + fn, ("fun " + fn) in KT)
check("log arquivo", "aquela-galera.log" in KT or "LogJogo" in KT)
check("cards liberam zerando", "fun cardLiberado" in KT)
check("sombra bloqueado previa", "sombraBloqueadoIdx" in KT)

print(f"\n{len(falhas)} falhas")
sys.exit(1 if falhas else 0)
