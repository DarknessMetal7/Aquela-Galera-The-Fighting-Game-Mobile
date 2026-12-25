#!/usr/bin/env python3
"""Teste Nuscas padrao video 0.226.0: 24 poses u_ desenhadas + 48 blends
u_b_ derivados declarados existem, fatorPose presente, clips NUSCAS so
usam poses u_ com arquivo, frame data identico ao backup pre-remapeio
(so nomes de pose mudaram), idle canvas 440, sem franja magenta,
versoes coerentes. Pingue-pongue/repeticao: mesmo padrao Darkness/Batuta
(transformacao por slot diferencia); reportado, nao assertado."""
import pathlib, re, json
import numpy as np
from PIL import Image
R = pathlib.Path.home()/"workspace/jogo-luta-3ds"
ktp = R/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
kt = ktp.read_text()
bak = (R/"mobile/tools/nuscas-video-2026-12-25/MainActivity-antes-0.226.kt.bak").read_text()
sprites = json.load(open(R/"mobile/tools/nuscas-video-2026-12-25/sprites-u.json"))
deriv = json.load(open(R/"mobile/tools/nuscas-video-2026-12-25/derivadas.json"))
dest = R/"mobile/app/src/main/assets/sprites/nuscas/skin1"
desenhadas = [n for n in sprites if not n.startswith('u_b_')]
assert len(desenhadas) == 24, desenhadas
assert len(deriv) == 48 and all(n.startswith('u_b_') for n in deriv)
for n, info in sprites.items():
    p = dest/(n+'.png'); assert p.exists() and p.stat().st_size > 0, n
    im = Image.open(p); assert (im.width, im.height) == (info['w'], info['h']), n
    assert f'"{n}" -> {info["fator"]}f' in kt, n
    a = np.asarray(im.convert('RGBA')).astype(int)
    m = np.minimum(a[:,:,0], a[:,:,2]) - a[:,:,1]
    assert int(((m > 60) & (a[:,:,3] > 40)).sum()) == 0, ('franja magenta', n)
for old in ('idle', 'idle2', 'idle3'):
    assert Image.open(dest/(old+'.png')).height == 440, old
    assert (R/f"mobile/tools/nuscas-video-2026-12-25/backup-antes/{old}.png").exists()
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
nus = {k: v for k, v in depois.items() if 'NUSCAS' in k}
assert len(nus) == 61, len(nus)
quadros = rep = pp = 0
for nome, body in nus.items():
    # frame data intacto: corpo identico tirando nomes de pose
    norm = lambda s: re.sub(r'QuadroAnim\("[a-z0-9_]+"', 'QuadroAnim("X"', s)
    assert norm(body) == norm(antes[nome]), nome
    poses = re.findall(r'QuadroAnim\("([a-z0-9_]+)"', body)
    quadros += len(poses)
    assert all(p in sprites for p in poses), (nome, poses)
    rep += sum(1 for a, b in zip(poses, poses[1:]) if a == b)
    cur = best = 1
    for j in range(2, len(poses)):
        cur = cur+1 if poses[j] == poses[j-2] and poses[j] != poses[j-1] else (2 if poses[j] != poses[j-1] else 1)
        best = max(best, cur)
    pp += best >= 6
assert quadros == 918, quadros
g = (R/"mobile/app/build.gradle.kts").read_text()
assert "versionCode = 289" in g and 'versionName = "0.226.0"' in g
assert 'VERSAO_JOGO = "0.226.0"' in kt and 'NUSCAS_VIDEO_2026_12_25' in kt
assert "0.226.0 LOCAL (NUSCAS PADRÃO VÍDEO" in (R/"mobile/README.md").read_text()
print(f"OK nuscas-video: 24 desenhadas + 48 derivadas, 61 clips/{quadros} quadros, "
      f"frame data intacto, repetidas seguidas {rep} (transformacao por slot, padrao Darkness/Batuta), "
      f"clips pingpong>=6 {pp}, FALHAS 0")
