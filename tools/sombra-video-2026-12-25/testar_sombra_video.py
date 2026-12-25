#!/usr/bin/env python3
"""Teste Sombra padrao video 0.230.0: 24 poses s2_ desenhadas + 48 blends
s2_b_ derivados declarados existem, fatorPose presente, os 48 clips
proprios _SOMBRA so usam poses s2_ com arquivo, frame data identico ao
backup pre-remapeio (so nomes de pose mudaram), clips nao-Sombra e
unlock identicos ao backup, idle canvas 440, sem franja magenta
(violeta da energia preservado), versoes coerentes."""
import pathlib, re, json
import numpy as np
from PIL import Image
R = pathlib.Path.home()/"workspace/jogo-luta-3ds"
ktp = R/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
kt = ktp.read_text()
bak = (R/"mobile/tools/sombra-video-2026-12-25/MainActivity-antes-0.230.kt.bak").read_text()
sprites = json.load(open(R/"mobile/tools/sombra-video-2026-12-25/sprites-s2.json"))
deriv = json.load(open(R/"mobile/tools/sombra-video-2026-12-25/derivadas.json"))
dest = R/"mobile/app/src/main/assets/sprites/sombra/skin1"
desenhadas = [n for n in sprites if not n.startswith('s2_b_')]
assert len(desenhadas) == 24, desenhadas
assert len(deriv) == 48 and all(n.startswith('s2_b_') for n in deriv)
for n, info in sprites.items():
    p = dest/(n+'.png'); assert p.exists() and p.stat().st_size > 0, n
    im = Image.open(p); assert (im.width, im.height) == (info['w'], info['h']), n
    assert f'"{n}" -> {info["fator"]}f' in kt, n
    a = np.asarray(im.convert('RGBA')).astype(int)
    m = np.minimum(a[:,:,0], a[:,:,2]) - a[:,:,1]
    v = a[:,:,2] - a[:,:,0]
    assert int(((m > 60) & (v < 40) & (a[:,:,3] > 40)).sum()) == 0, ('franja magenta', n)
for old in ('idle', 'idle2', 'idle3'):
    assert Image.open(dest/(old+'.png')).height == 440, old
    assert (R/f"mobile/tools/sombra-video-2026-12-25/backup-antes/{old}.png").exists()
def clips(src):
    pat = re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
    ms = list(pat.finditer(src)); out = {}
    for i, mm in enumerate(ms):
        end = ms[i+1].start() if i+1 < len(ms) else len(src)
        seg = src[mm.start():end]
        mEnd = re.search(r'\n(?=val |// |/\*|private |fun |class |object )', seg[50:])
        out[mm.group(1)] = seg[:50+mEnd.start()+1] if mEnd else seg
    return out
antes, depois = clips(bak), clips(kt)
assert set(antes) == set(depois)
som = {k: v for k, v in depois.items() if k.endswith('_SOMBRA')}
assert len(som) == 48, len(som)
# copia do copiado: nenhum clip fora dos proprios do Sombra mudou
for nome, body in depois.items():
    if not nome.endswith('_SOMBRA'):
        assert body == antes[nome], nome
# unlock intacto
for trecho in ('private fun sombraLiberado(): Boolean =\n        arcadeZeradas > 0',
               'Boolean = idx == 6 && !sombraLiberado()'):
    assert trecho in kt and trecho in bak, trecho
quadros = rep = pp = 0; usadas = set()
for nome, body in som.items():
    norm = lambda s: re.sub(r'QuadroAnim\("[a-z0-9_]+"', 'QuadroAnim("X"', s)
    assert norm(body) == norm(antes[nome]), nome
    poses = re.findall(r'QuadroAnim\("([a-z0-9_]+)"', body)
    quadros += len(poses); usadas.update(poses)
    assert all(p in sprites for p in poses), (nome, poses)
    rep += sum(1 for a, b in zip(poses, poses[1:]) if a == b)
    cur = best = 1
    for j in range(2, len(poses)):
        cur = cur+1 if poses[j] == poses[j-2] and poses[j] != poses[j-1] else (2 if poses[j] != poses[j-1] else 1)
        best = max(best, cur)
    pp += best >= 6
assert quadros == 672, quadros
g = (R/"mobile/app/build.gradle.kts").read_text()
assert "versionCode = 293" in g and 'versionName = "0.230.0"' in g
assert 'VERSAO_JOGO = "0.230.0"' in kt and 'SOMBRA_VIDEO_2026_12_25' in kt
assert "0.230.0 LOCAL (SOMBRA PADRÃO VÍDEO" in (R/"mobile/README.md").read_text()
print(f"OK sombra-video: 24 desenhadas + 48 derivadas, 48 clips/{quadros} quadros, "
      f"{len(usadas)} poses usadas, frame data intacto, copia/unlock intactos, "
      f"repetidas seguidas {rep} (transformacao por slot, padrao anteriores), "
      f"clips pingpong>=6 {pp}, FALHAS 0")
