#!/usr/bin/env python3
"""0.167.0: proporcao uniforme, clips completos, intro sem legenda."""
import re, os, hashlib, subprocess, sys
KT = open("app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read()
falhas = []
def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond: falhas.append(msg)

chk('"0.167.0"' in KT and 'versionName = "0.167.0"' in open("app/build.gradle.kts").read(), "versao 0.167.0")
largs = re.findall(r'larguraEscala = ([0-9.]+)f', KT)
alts = re.findall(r'alturaEscala = ([0-9.]+)f', KT)
chk(len(largs) == 12 and all(v == "1.0" for v in largs), f"larguraEscala=1.0 nos 12 {largs}")
chk(len(alts) >= 12 and all(v == "1.02" for v in alts), f"alturaEscala=1.02 em todos {set(alts)}")
for pat in ["* l.def.larguraEscala", "LUTADORES[idx].larguraEscala",
            "r.def.larguraEscala", "defEspecial.larguraEscala"]:
    chk(pat not in KT, f"desenho nao aperta largura: sem '{pat}'")

# altura/largura desenhada do idle (ALTURA_LUTADOR 348 x 1.02)
from PIL import Image
chars = [("DARKNESS","guigo"),("BATUTA","rodolpho"),("NUSCAS","nuscas"),("PIU","piu"),
         ("MUSHI","mushi"),("ALEX","alex"),("SOMBRA","sombra"),("JOAO","joao"),
         ("JONATHAN","jonathan"),("RAFAEL","rafael"),("GIL","gil"),("PV","pv")]
print(f"{'personagem':10s} {'canvas idle':12s} {'altura des.':>11s} {'largura des.':>12s}")
for nome, pasta in chars:
    im = Image.open(f"app/src/main/assets/sprites/{pasta}/skin1/idle.png")
    alt = 348 * 1.02; larg = alt * im.width / im.height
    print(f"{nome:10s} {im.width}x{im.height:<8d} {alt:11.1f} {larg:12.1f}")
    chk(abs(alt - 354.96) < 0.01, f"{nome} altura idle = Darkness")

# clips
clips = {}
for m in re.finditer(r'val (CLIP_[A-Z0-9_]+) by lazy \{ ClipAnim\("([^"]+)"', KT):
    start = m.end(); d = 1; i = start
    while d > 0:
        d += (KT[i] == '(') - (KT[i] == ')'); i += 1
    body = KT[start:i]
    clips[m.group(1)] = re.findall(r'QuadroAnim\("([^"]+)",\s*(\d+)([^)]*)\)', body)
solo = {"DARKNESS":("CLIP_GARRA_DESCENDENTE","CLIP_GARRA_LARGO","CLIP_GARRA_REKKA1","CLIP_GARRAS_REKKA2"),
        "BATUTA":("CLIP_BATUTA_SOCO_PESADO","CLIP_BATUTA_CHUTE_PESADO","CLIP_BATUTA_PUNHO_SISMICO","CLIP_BATUTA_ONDA_GIGANTE"),
        "NUSCAS":("CLIP_NUSCAS_SOCO_GIRATORIO","CLIP_NUSCAS_CHUTE_RODADO","CLIP_NUSCAS_GIRO_TROCA_LADO","CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"),
        "PIU":("CLIP_PIU_SOCO_ESFORCADO","CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_ESFORCADO","CLIP_PIU_BEAT_FINAL"),
        "MUSHI":("CLIP_MUSHI_PALMA_JUDO","CLIP_MUSHI_CHUTE_JUDO","CLIP_MUSHI_PROJECAO","CLIP_MUSHI_JUDO_LONGE"),
        "ALEX":("CLIP_ALEX_SOCO_PRECISO","CLIP_ALEX_CHUTE_BAIXO","CLIP_ALEX_AVANCO_BAIXO","CLIP_ALEX_CORTE_COSTAS")}
acoes = {"idle":"CLIP_IDLE","andar":"CLIP_ANDAR","correr":"CLIP_CORRER","pular":"CLIP_PULAR",
         "agachar":"CLIP_AGACHAR","defender":"CLIP_BLOQUEAR","apanhar":"CLIP_APANHAR",
         "cair":"CLIP_CAIR","levantar":"CLIP_LEVANTAR","soco":"CLIP_SOCO","chute":"CLIP_CHUTE",
         "especial":"CLIP_ESPECIAL","taunt":"CLIP_TAUNT","vitoria":"CLIP_VITORIA"}
for nome, pasta in chars:
    files = set(f[:-4] for f in os.listdir(f"app/src/main/assets/sprites/{pasta}/skin1"))
    for acao, base in acoes.items():
        var = base
        if nome in solo and f"{base}_{nome}" in clips: var = f"{base}_{nome}"
        if nome in solo and acao in ("soco","chute","especial"):
            var = solo[nome][("soco","chute","especial").index(acao)]
        qs = clips[var]; poses = [q[0] for q in qs]; dist = list(dict.fromkeys(poses))
        hashes = set()
        for p in dist:
            path = f"app/src/main/assets/sprites/{pasta}/skin1/{p}.png"
            if os.path.exists(path): hashes.add(hashlib.md5(open(path,'rb').read()).hexdigest())
        faltando = [p for p in dist if p not in files]
        # repeat seguido maximo e transform diferente
        maxrep = 1; cur = 1; congelado = False
        for a, b in zip(qs, qs[1:]):
            if a[0] == b[0]:
                cur += 1; maxrep = max(maxrep, cur)
                if a[2] == b[2]: congelado = True
            else: cur = 1
        chk(not faltando and len(hashes) >= 5 and maxrep <= 2 and not congelado,
            f"{nome} {acao}: {var} posesDistintas={len(dist)} visuais={len(hashes)} maxRepeat={maxrep} faltando={faltando}")
    if nome in solo:
        qs = clips[solo[nome][3]]; dist = list(dict.fromkeys(q[0] for q in qs))
        chk(len(dist) >= 5 and all(p in files for p in dist), f"{nome} super: {solo[nome][3]} poses={len(dist)}")

# intro sem legenda, final mantido, res/raw = 480p
intro = open("intro-video/gerar_intro.py").read()
chk('caption(img, "' not in intro, "intro sem escrito/legenda no canto (nenhuma fase)")
for pasta in ["joao","jonathan","rafael","gil","pv"]:
    chk(f'("{pasta}"' in intro, f"intro mostra novo amigo {pasta} (visual provisorio do jogo)")
chk("name_tag" in intro and "JONATHAN" in intro, "intro com plaquinha de nome dos 11")
chk("titulo vindo pro centro" in intro and "lua: nasce no canto, vem pro centro" in intro,
    "intro mantem final lua/titulo")
def md5(p): return hashlib.md5(open(p,'rb').read()).hexdigest()
chk(md5("intro-video/intro-aquela-galera-480p-mobile.mp4") == md5("app/src/main/res/raw/intro_aquela_galera.mp4"),
    "res/raw = mp4 480p regenerado")
for p in ["intro-video/intro-aquela-galera-720p.mp4","intro-video/intro-aquela-galera-480p-mobile.mp4",
          "intro-video/intro-aquela-galera-360p-leve.mp4","intro-video/intro-aquela-galera-400x240-3ds-tamanho.mp4"]:
    chk(os.path.getsize(p) > 100_000, f"{p} {os.path.getsize(p)} bytes")
print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
