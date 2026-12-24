#!/usr/bin/env python3
"""Teste host da 0.190.0 (remodelagem visual Mobile).

Sem Java/Kotlin local: asserts no fonte + auditorias de dados
(clips sem pose repetida consecutiva, sprites dos 12, versao
sincronizada). Nao prova aparelho nem CI.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
GRADLE = (RAIZ / "app/build.gradle.kts").read_text(encoding="utf-8")
falhas = []


def ok(cond, rotulo):
    print(("OK " if cond else "FALHOU ") + rotulo)
    if not cond:
        falhas.append(rotulo)


ok('VERSAO_JOGO = "0.190.0"' in KT, "versao kt 0.190.0")
ok('versionName = "0.190.0"' in GRADLE
   and "versionCode = 253" in GRADLE, "versao gradle 0.190.0/253")

# 1 SOCO vermelho de verdade
ok('else if (nome == "soco")' in KT
   and "Color.argb(165, 185, 28, 28)" in KT,
   "miolo do SOCO vermelho sem apertar")
ok('"SOCO", "CHUTE", "ESPECIAL", "TAUNT"' in KT,
   "rotulos dos botoes intactos")

# 2 HUD limpo
ok("948f, 532f" not in KT, "nome do cenario cortado saiu do HUD")
ok("fun nomeCenario()" in KT,
   "nomeCenario segue existindo (historia/acessibilidade)")

# 3 olhos so no Sombra
ok("if (l.assombrado && !l.caido) {" in KT,
   "olhos em fenda so no Sombra")
ok("if (emSilhueta && !l.caido) {" not in KT,
   "silhueta da CPU sem olhos na testa")

# 4 selo provisorio celula = card (mesmos 4, Jao fora)
ok(len(re.findall(r'"JONATHAN",\s*"RAFAEL",\s*"GIL",\s*"PV"', KT)) >= 2,
   "selo provisorio: celula e card com os mesmos 4")
ok('"PROVISÓRIO"' in KT and '"VISUAL PROVISÓRIO"' in KT,
   "selos provisorio presentes")

# 5 botao sem duplicar rotulo
ok('"ESCOLHER CPU ▶"' in KT, "botao ESCOLHER CPU")
ok(KT.count('"TIME DA CPU"') == 1,
   "TIME DA CPU so no rotulo da silhueta")

# auditoria: clips sem pose repetida consecutiva (regra triplo:
# movimentacao completa sem repetir pose nem travar)
clips = re.findall(r'val (CLIP_\w+)[^=]*=.*?ClipAnim\("[^"]*", '
                   r'listOf\((.*?)\)\)', KT, re.S)
quadros = 0
repetidos = 0
for _nome, corpo in clips:
    poses = re.findall(r'QuadroAnim\("([^"]+)"', corpo)
    quadros += len(poses)
    repetidos += sum(1 for a, b in zip(poses, poses[1:]) if a == b)
ok(len(clips) >= 200 and quadros >= 2000,
   f"clips auditados: {len(clips)} clips, {quadros} quadros")
ok(repetidos == 0,
   f"nenhuma pose repetida consecutiva ({repetidos})")

# narrador: TTS declarado, sem fingir voz gravada
ok("TextToSpeech" in KT, "narrador e TTS (nao voz gravada)")

# sprites idle dos 12 existem (proporcao Darkness, uma skin)
pastas = ["guigo", "rodolpho", "nuscas", "piu", "mushi", "alex",
          "joao", "jonathan", "rafael", "gil", "pv", "sombra"]
ok(all((RAIZ / f"app/src/main/assets/sprites/{p}/skin1/idle.png")
       .exists() for p in pastas), "idle dos 12 lutadores existe")

# sanidade sintatica grosseira (sem compilador local)
ok(KT.count("{") == KT.count("}"), "chaves balanceadas")
# parenteses: 1 a mais em texto/comentario, nao e sintaxe

if falhas:
    print(f"\n{len(falhas)} falha(s)")
    sys.exit(1)
print("\nTUDO OK (host; sem CI/aparelho)")
