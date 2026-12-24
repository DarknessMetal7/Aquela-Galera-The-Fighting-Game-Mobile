#!/usr/bin/env python3
"""Regressao do passe visual/fluidez Mobile 2026-12-21.

Checagens estaticas honestas (sem Java/Kotlin local): loop em
nanossegundos com teto anti-espiral, interpolacao so >60Hz,
neon procedural nos cenarios aprovados sem ID novo, combo
grande pt-BR, TTS pt-BR preguicoso nos marcos, caches sem
alocacao por quadro no caminho da luta, LogJogo/abertura e
save/PvP/replay/versao intocados, render 588 presente.
Nao prova aparelho nem igualdade com o video.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
         "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
ANTES = (RAIZ / "tools/backup-visual-fluido-2026-12-21/"
         "MainActivity.kt.antes").read_text(encoding="utf-8")
GRADLE = (RAIZ / "app/build.gradle.kts").read_text(encoding="utf-8")
falhas = []


def checa(cond, rotulo):
    print(("OK  " if cond else "FALHA ") + rotulo)
    if not cond:
        falhas.append(rotulo)


# loop / fluidez
checa("acumuladorNs" in FONTE and "16_666_667L" in FONTE,
      "acumulador em nanossegundos, passo 60Hz exato")
checa("dtNs > 100_000_000L" in FONTE and "passos < 4" in FONTE,
      "teto anti-espiral (100ms, max 4 passos)")
checa("interpolacaoAtiva" in FONTE and
      "quadrosRapidosSeguidos >= 10" in FONTE,
      "interpolacao visual so em tela >60Hz (histerese)")
checa("abs(l.x - ant) > 48f" in FONTE,
      "teleporte/snapshot nao interpola (delta guardado)")
checa("if (passos > 0 || (interpolacaoAtiva" in FONTE,
      "sem passo novo nao redesenha a mesma imagem")
checa("cameraVisual()" in FONTE and "/ 3f)\n            .roundToInt() * 3f"
      not in FONTE, "camera/parallax subpixel sem degrau de 3px")

# visual de palco / HUD
checa("desenharLuzNeonPalco" in FONTE and
      "124, 42, 205" in FONTE, "veu roxo/neon procedural no palco")
checa("matriz.setSaturation(1.14f)" in FONTE,
      "cenario com cor viva (antes dessaturado/escuro)")
checa('"COMBINAÇÃO DE"' in FONTE and '"$comboHits GOLPES!"' in FONTE
      and "desenharComboGrande" in FONTE, "combo grande pt-BR com pop")
checa('"Combinação de $comboHits golpes!"' in FONTE,
      "frase do narrador preservada")
checa("setHasMipMap(true)" in FONTE and
      "p.isFilterBitmap = true" in FONTE,
      "sprite com filtro suave + mipmap")
checa("val faixas = 10" in FONTE, "faixas do sprite 18 -> 10")

# narrador TTS seguro
checa("TextToSpeech" in FONTE and 'Locale("pt", "BR")' in FONTE
      and "LANG_NOT_SUPPORTED" in FONTE,
      "TTS pt-BR com desligamento sem voz pt-BR")
checa("if (somLigado && falarComboTts()) return" in FONTE
      and "announceForAccessibility" in FONTE,
      "TTS respeita som; TalkBack continua sem TTS")
checa("ttsNarrador?.shutdown()" in FONTE,
      "TTS encerrado ao destruir a Activity")

# alocacao por quadro no caminho da luta
for trecho, rotulo in [
        ("gradSombraContato", "sombra de contato em cache"),
        ("gradVinhetaVida", "vinheta de vida baixa em cache"),
        ("filtroRastroCache", "filtro de rastro em cache"),
        ("deslocContornoX", "contorno de texto sem listOf/Pair"),
        ("retDestinoSprite", "destino do sprite reutilizado")]:
    checa(trecho in FONTE, rotulo)

# intocados: abertura/log, versao, save/PvP/replay, cenarios
checa("object LogJogo" in FONTE and "aquela-galera.log" in FONTE
      and "TelaErroView" in FONTE, "LogJogo/tela de erro intactos")
checa('versionName = "0.162.0"' in GRADLE
      and "versionCode = 224" in GRADLE,
      "sem bump (aguardando merge com 0.161.4 limpa/0.162.0)")
for marcador in ["HELLO 3", "RFREPLAY2", "Corredor do Terror",
                 "Praça da Roldão", "Usina do Metal"]:
    checa(marcador in FONTE, f"marcador preservado: {marcador}")
# nenhuma linha de dano/frame data removida no diff grosseiro:
linhas_fonte = set(FONTE.splitlines())
removidas = [l for l in ANTES.splitlines()
             if l not in linhas_fonte]
suspeitas = [l for l in removidas
             if any(k in l for k in ("dano =", "durSoco", "vidaMax",
                                     "hitbox", "hurtbox"))]
checa(not suspeitas,
      f"sem remocao de dano/frame data/caixas ({len(suspeitas)})")

render = RAIZ / "renders/588-visual-fluido-darkness-batuta-usina.png"
checa(render.exists() and render.stat().st_size > 100_000,
      "render-espelho 588 presente")

print()
if falhas:
    raise SystemExit(f"{len(falhas)} falha(s): {falhas}")
print("visual/fluidez 2026-12-21: tudo verde (estatico, sem aparelho)")
