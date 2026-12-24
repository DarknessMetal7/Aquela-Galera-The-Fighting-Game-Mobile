#!/usr/bin/env python3
"""Regressao dos efeitos profissionais Mobile 2026-12-21.

Auditoria: hitstop/shake/flash/super/KO/cenario ja tinham
hierarquia (hitstop 2/3/4/6/8/12f, shake por tipo+dano,
flash proporcional, congelada do super 30f, K.O. 1.75).
Os buracos reais eram: (1) faiscas fixas (14) pra defesa,
soco, super e K.O.; (2) particula opaca ate sumir de
repente; (3) Path()/RectF()/iterador novos por efeito a
cada quadro em desenharEfeitos/atualizarParticulas;
(4) speedlines espalhando +-56px no K.O. (cruzava o
rosto); (5) convidado PvP/replay com impacto fixo 0.95.

Checagens estaticas honestas (sem Java/Kotlin local, sem
aparelho): hierarquia numerica simulada, zero alocacao
nas regioes quentes, fade da particula e intocados
(frame data/dano/caixas/save/PvP/replay/versao/retrato).
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
         "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
ANTES = (RAIZ / "tools/backup-efeitos-profissionais-2026-12-21/"
         "MainActivity.kt.antes").read_text(encoding="utf-8")
GRADLE = (RAIZ / "app/build.gradle.kts").read_text(encoding="utf-8")
falhas = []


def checa(cond, rotulo):
    print(("OK  " if cond else "FALHA ") + rotulo)
    if not cond:
        falhas.append(rotulo)


def regiao(inicio, fim):
    i = FONTE.index(inicio)
    return FONTE[i:FONTE.index(fim, i)]


# --- hierarquia das faiscas (formula espelhada) ---
def n_faiscas(forca):
    f = min(1.9, max(0.4, forca))
    return min(20, max(7, int(4 + f * 8)))


def forca_limpo(dano_final):
    return min(1.55, max(0.72, 0.72 + dano_final / 17))


checa("forca: Float = 1f" in FONTE and
      "val n = (4f + f * 8f).toInt().coerceIn(7, 20)" in FONTE,
      "faiscasImpacto recebe forca e escala a quantidade")
checa(n_faiscas(0.62) == 8 and n_faiscas(forca_limpo(5)) == 12
      and n_faiscas(forca_limpo(14)) == 16
      and n_faiscas(1.75) == 18,
      "hierarquia: defesa 8 < soco 12 < pesado/super 16 < K.O. 18")
checa(n_faiscas(0.62) < n_faiscas(forca_limpo(5)) <
      n_faiscas(forca_limpo(14)) < n_faiscas(1.75),
      "hierarquia estritamente crescente por forca")
checa("val velEsc = 0.72f + 0.28f * f" in FONTE and
      "val vidaEsc = 0.78f + 0.22f * f" in FONTE,
      "velocidade e vida da faisca tambem escalam")
for trecho, rotulo in [
        ("corImpacto, forcaImpacto)", "aplicarDano: nucleo e faisca na mesma forca"),
        ("ultimoContatoDir, Color.WHITE, 1.75f)", "K.O. no topo (1.75)"),
        ("Color.WHITE, 0.55f)", "defesa perfeita: acento menor"),
        ("Color.rgb(251, 146, 60), 1.25f)", "quebra de guarda 1.25"),
        ("Color.rgb(249, 115, 22), 0.7f)", "armadura 0.7 (absorveu)"),
        ("atacante.def.aura, forcaConvidado)", "convidado PvP pela queda de vida"),
        ("if (queda <= 1.05f) 0.62f", "chip no convidado = impacto de defesa")]:
    checa(trecho in FONTE, rotulo)
checa("0.95f)\n                faiscasImpacto" not in FONTE,
      "impacto fixo 0.95 do convidado saiu")

# --- particula apaga afinando (antes sumia opaca) ---
checa("val fracP = (pt[4] / 0.18f).coerceIn(0f, 1f)" in FONTE
      and "(alfaP shl 24) or" in FONTE
      and "3.4f * (0.45f + 0.55f * fracP)" in FONTE,
      "particula com fade + afinamento no fim da vida")

# --- speedline nao cruza o rosto ---
checa("* 46f * forca," in FONTE and "* 64f * forca," not in FONTE,
      "speedlines +-40px no K.O. (antes +-56px)")

# --- zero alocacao por quadro nas regioes quentes ---
desenho = regiao("private fun desenharEfeitos",
                 "private fun desenharRastros")
checa("Path()" not in desenho and "RectF(" not in desenho
      and "for (e in efeitos)" not in desenho,
      "desenharEfeitos sem Path/RectF/iterador novo por quadro")
checa(desenho.count("caminhoTemp") >= 7
      and desenho.count("retTemp.set") >= 5,
      "caminhoTemp/retTemp reutilizados em todos os tipos")
atualiza = regiao("private fun atualizarParticulas",
                  "// ---------------- PvP")
checa(".iterator()" not in atualiza
      and "downTo 0" in atualiza,
      "atualizarParticulas sem iteradores (indice reverso)")
checa("for (pt in particulas)" not in FONTE
      and "for (r in rastros)" not in FONTE,
      "desenho de particulas/rastros por indice")

# --- hierarquia que ja existia, preservada ---
for trecho, rotulo in [
        ("hitstopT = max(hitstopT, 12f / 60f)", "hitstop K.O. 12f"),
        ("hitstopT = max(hitstopT, 30f / 60f)", "congelada super 30f"),
        ("tremer(13f, ultimoContatoDir, 0.36f)", "shake K.O."),
        ("escalaFlashAcess()", "flash respeita acessibilidade"),
        ("escalaTremorAcess()", "tremor respeita acessibilidade")]:
    checa(trecho in FONTE, rotulo)

# --- intocados ---
checa('versionName = "0.162.0"' in GRADLE
      and "versionCode = 224" in GRADLE, "sem bump de versao")
for marcador in ["HELLO 3", "RFREPLAY2", "Corredor do Terror",
                 "Praça da Roldão", "Usina do Metal"]:
    checa(marcador in FONTE, f"marcador preservado: {marcador}")
linhas_fonte = set(FONTE.splitlines())
removidas = [l for l in ANTES.splitlines() if l not in linhas_fonte]
suspeitas = [l for l in removidas
             if any(k in l for k in ("dano =", "durSoco", "vidaMax",
                                     "hitbox", "hurtbox", "retrato",
                                     "desenharHud", "travaFrames"))]
checa(not suspeitas,
      f"sem remocao de dano/frame data/caixas/retrato/HUD "
      f"({len(suspeitas)})")

print()
if falhas:
    raise SystemExit(f"{len(falhas)} falha(s): {falhas}")
print("efeitos profissionais 2026-12-21: tudo verde "
      "(estatico, sem aparelho)")
