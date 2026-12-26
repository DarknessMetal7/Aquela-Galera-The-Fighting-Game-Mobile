#!/usr/bin/env python3
"""Rodada 2026-12-25 10:04 -03 (silenciosa).

Defeito medido: os 6 principais (Darkness, Batuta, Nuscas, Alex, Piu,
Mushi) foram remapeados pras 24 poses padrao video SEM a logica de
variante que Sombra/Rafael/Gil/Jao/PV ganharam depois (def variante
nos remapear_clips.py deles): token v15/v25 e morph de mesma chave
colapsavam na pose-base, entao os clips deles usam so 30-33 poses
distintas com 444-644 slots seguidos da mesma imagem (so rot/esc de
codigo mudando), contra 48-57 distintas e 97-225 adjacentes nos
outros. Isso e a pose repetida fingindo fluidez que o Guigo proibiu.

Correcao: reaplicar o mapeamento a partir dos tokens ORIGINAIS (backup
antes de cada remapeamento), com a mesma logica de variante dos
outros, slot a slot nos clips atuais. So o token da pose muda:
ticks/dx/dy/esc/rot/hurt/hit/ghost/smear, frame data, caixas, dano,
save, replay e log intactos. Blends *_b_*33/67 sao derivados
declarados (nao e desenho a mao, nao declara pronto nem igual ao
video). 3DS/R36S ja usam slots de variante semanticos (idle15 etc.
-> blends) no gerador de paridade, sem este colapso; Jhonatan fora.

Uso: remapear_principais_variante.py [--aplicar]
Sem --aplicar: so mede e confere (dry-run).
"""
import ast
import collections
import os
import re
import sys
from pathlib import Path

RAIZ = Path.home() / "workspace"
KT = RAIZ / ("jogo-luta-3ds/mobile/app/src/main/java/br/com/"
             "darknessmetal7/guigofighters/MainActivity.kt")
APLICAR = "--aplicar" in sys.argv

# nome, sufixo clip, pasta sprites, dir tools, backup pre-remapeamento
LUTADORES = [
    ("Darkness", "DARKNESS", "guigo", "darkness-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/"
     "MainActivity-antes-0.224.0-darkness-video-2026-12-25.kt.bak"),
    ("Batuta", "BATUTA", "rodolpho", "batuta-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/batuta-video-2026-12-25/"
     "MainActivity-antes-0.225.kt.bak"),
    ("Nuscas", "NUSCAS", "nuscas", "nuscas-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/nuscas-video-2026-12-25/"
     "MainActivity-antes-0.226.kt.bak"),
    ("Alex", "ALEX", "alex", "alex-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/alex-video-2026-12-25/"
     "MainActivity-antes-0.227.kt.bak"),
    ("Piu", "PIU", "piu", "piu-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/piu-video-2026-12-25/"
     "MainActivity-antes-0.228.kt.bak"),
    ("Mushi", "MUSHI", "mushi", "mushi-video-2026-12-25",
     "jogo-luta-3ds/mobile/tools/mushi-video-2026-12-25/"
     "MainActivity-antes-0.229.kt.bak"),
]

TOKS = ['idle', 'idle2', 'idle3', 'andar', 'andar2', 'andar3',
        'andar4', 'andar5', 'andar6', 'correr', 'correr2', 'correr3',
        'correr4', 'correr5', 'correr6', 'pular', 'pular2', 'pular3',
        'pular4', 'pular5', 'pular6', 'agachar', 'agachar2',
        'agachar3', 'bloquear', 'bloquear2', 'bloquear3', 'hit',
        'hit2', 'hit3', 'hit4', 'hit5', 'hit6', 'cair', 'cair2',
        'cair3', 'cair4', 'cair5', 'cair6', 'levantar', 'soco',
        'soco2', 'chute', 'chute2', 'especial', 'especial2', 'taunt',
        'taunt2', 'vitoria', 'vitoria2', 'dash', 'dash2', 'dash3',
        'dash4', 'esquiva', 'esquiva2', 'esquiva3', 'esquiva4',
        'virar', 'virar2', 'tonto', 'tonto2']


def carregar_mapa(tools_dir):
    """Extrai pairs/blendmap/blend_name/base_map/map_pose do
    remapear_clips.py original sem executar o corpo dele."""
    fonte = (RAIZ / "jogo-luta-3ds/mobile/tools" / tools_dir /
             "remapear_clips.py").read_text()
    arvore = ast.parse(fonte)
    nos = []
    for no in arvore.body:
        if isinstance(no, ast.Assign) and isinstance(
                no.value, (ast.List, ast.Tuple, ast.Dict, ast.DictComp)):
            nos.append(no)
        elif isinstance(no, ast.FunctionDef):
            nos.append(no)
        elif isinstance(no, ast.For) and "blendmap" in ast.dump(no):
            nos.append(no)  # monta blendmap a partir de pairs
    modulo = ast.Module(body=nos, type_ignores=[])
    ns = {"re": re}
    exec(compile(modulo, "remapear_clips.py", "exec"), ns)
    return ns


def clips_de(src):
    pat = re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
    ms = list(pat.finditer(src))
    out = {}
    for i, m in enumerate(ms):
        ini = m.start()
        fim = ms[i + 1].start() if i + 1 < len(ms) else len(src)
        seg = src[ini:fim]
        mEnd = re.search(r'\n(?=val |// |/\*|private |fun |class |object )',
                         seg[50:])
        corpo = seg[:50 + mEnd.start() + 1] if mEnd else seg
        out[m.group(1)] = (ini, ini + len(corpo),
                           re.findall(r'QuadroAnim\("([a-z0-9_]+)"', corpo))
    return out


def eh_do_lutador(clip, sufixo):
    if clip.endswith("_" + sufixo) or f"_{sufixo}_" in clip:
        return True
    if sufixo == "DARKNESS" and (clip.startswith("CLIP_GARRA") or
                                 clip == "CLIP_TELEPORTE_SOMBRIO"):
        return True
    return False


def mapa_melhorado(ns):
    pairs, blend_name, base_map = ns["pairs"], ns["blend_name"], ns["base_map"]

    def variante(pose, frac):
        for a, b in pairs:
            if pose in (a, b):
                return (blend_name(a, b, frac) if pose == a
                        else blend_name(b, a, frac))
        return pose

    def melhorado(p, clip, atual=None):
        # Darkness: os marcadores de variante dele sao d_*NN
        # (profundidade 05-95) e u_*NN (sequencia numerada), o
        # equivalente ao v15/v25 dos outros. Clips de garra que
        # depois ganharam pose propria (chute/especial/soco)
        # mantem a pose atual como base, so ganham a variante.
        if atual and "_b_" not in atual:
            m = re.match(r'd_.+?(05|15|25|35|45|55|65|75|85|95)$', p)
            if m:
                num = int(m.group(1))
                return variante(atual, 0.67 if num < 50 else 0.33)
            m = re.match(r'u_.+?(\d\d)$', p)
            if m:
                return variante(atual,
                                0.33 if int(m.group(1)) % 2 else 0.67)
        if clip == "CLIP_TAUNT_DARKNESS" and p.startswith("d_garra"):
            return base_map(p, clip)
        m = re.match(r'(.+?)v(15|25)$', p)
        if m and not p.startswith(("m_", "t_")):
            b = base_map(m.group(1), clip)
            return variante(b, 0.33 if m.group(2) == "15" else 0.67)
        if p.startswith(("m_", "t_")) and "_" in p[2:]:
            rest, frac = p[2:], 0.5
            mm = re.match(r'(.+)_(33|67)$', rest)
            if mm:
                rest, frac = mm.group(1), int(mm.group(2)) / 100
            for a in sorted(TOKS, key=len, reverse=True):
                if rest.startswith(a + "_"):
                    b = rest[len(a) + 1:]
                    A, B = base_map(a, clip), base_map(b, clip)
                    if A == B:
                        return variante(A, frac if frac != 0.5 else 0.33)
                    r = blend_name(A, B, frac)
                    return r if r != A else variante(A, frac)
            return base_map(p, clip)
        return base_map(p, clip)

    return melhorado


def gerar_blends_darkness():
    """Os blends w_b_* do aplicar.py original sumiram do disco
    (sobraram 9); regenera os que faltam do mesmo jeito: blend
    alfa 1/3 e 2/3 das poses w_ atuais, base alinhada."""
    from PIL import Image
    ns = carregar_mapa("darkness-video-2026-12-25")
    dest = RAIZ / ("jogo-luta-3ds/mobile/app/src/main/assets/sprites/"
                   "guigo/skin1")
    criados = []
    for a, b in ns["pairs"]:
        A = Image.open(dest / f"{a}.png").convert("RGBA")
        B = Image.open(dest / f"{b}.png").convert("RGBA")
        W, H = max(A.width, B.width), max(A.height, B.height)
        ca = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cb = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ca.paste(A, ((W - A.width) // 2, H - A.height), A)
        cb.paste(B, ((W - B.width) // 2, H - B.height), B)
        for t, tag in [(1 / 3, "33"), (2 / 3, "67")]:
            nome = f"w_b_{a[2:]}_{b[2:]}{tag}"
            if not (dest / f"{nome}.png").exists():
                if APLICAR:
                    Image.blend(ca, cb, t).save(dest / f"{nome}.png")
                criados.append(nome)
    return criados


def main():
    src = KT.read_text()
    atuais = clips_de(src)
    # substituicoes por clip: lista de tokens novos (mesma ordem)
    novos_por_clip = {}
    for nome, sufixo, pasta, tools_dir, backup in LUTADORES:
        ns = carregar_mapa(tools_dir)
        antigo_map, melhorado = ns["map_pose"], mapa_melhorado(ns)
        orig = clips_de((RAIZ / backup).read_text())
        disco = {p.stem for p in (RAIZ / "jogo-luta-3ds/mobile/app/src/"
                                  "main/assets/sprites" / pasta /
                                  "skin1").glob("*.png")}
        if nome == "Darkness":
            disco |= {f"w_b_{a[2:]}_{b[2:]}{tag}"
                       for a, b in ns["pairs"] for tag in ("33", "67")}
        clips = [c for c in atuais if eh_do_lutador(c, sufixo)]
        slots = mudados = divergentes = sem_arquivo = 0
        antes_adj = depois_adj = 0
        distintas_antes, distintas_depois = set(), set()
        exemplos = collections.Counter()
        for clip in clips:
            if clip not in orig:
                print(f"  !! {nome}: {clip} sem original no backup")
                continue
            toks_orig = orig[clip][2]
            toks_atual = atuais[clip][2]
            if len(toks_orig) != len(toks_atual):
                print(f"  !! {nome}: {clip} slots {len(toks_orig)} "
                      f"orig x {len(toks_atual)} atual")
                continue
            novos = []
            for p_orig, p_atual in zip(toks_orig, toks_atual):
                slots += 1
                if antigo_map(p_orig, clip) != p_atual:
                    divergentes += 1
                    exemplos[(p_orig, p_atual,
                              antigo_map(p_orig, clip))] += 1
                novo = melhorado(p_orig, clip, p_atual)
                if (antigo_map(p_orig, clip) != p_atual
                        and novo == antigo_map(p_orig, clip)):
                    novo = p_atual  # pose propria posterior, nao desfaz
                if novo not in disco:
                    sem_arquivo += 1
                    novo = p_atual
                if novo != p_atual:
                    mudados += 1
                novos.append(novo)
            antes_adj += sum(1 for a, b in zip(toks_atual, toks_atual[1:])
                             if a == b)
            depois_adj += sum(1 for a, b in zip(novos, novos[1:])
                              if a == b)
            distintas_antes |= set(toks_atual)
            distintas_depois |= set(novos)
            novos_por_clip[clip] = novos
        print(f"{nome}: {len(clips)} clips/{slots} slots, "
              f"{mudados} slots ganham variante/blend, "
              f"distintas {len(distintas_antes)}->{len(distintas_depois)}, "
              f"adjacente mesma pose {antes_adj}->{depois_adj}, "
              f"divergentes do mapa antigo {divergentes}, "
              f"sem arquivo {sem_arquivo}")
        for (o, a, esperado), n in exemplos.most_common(5):
            print(f"    divergente x{n}: orig={o} atual={a} "
                  f"mapa_antigo={esperado}")
    criados = gerar_blends_darkness()
    print(f"blends w_b_* do Darkness a regenerar: {len(criados)} "
          f"{criados if criados else ''}")
    if not APLICAR:
        print("dry-run: nada alterado")
        return
    # aplica: troca so o token dentro de cada corpo de clip, em ordem
    partes, ultimo = [], 0
    for clip in sorted(novos_por_clip, key=lambda c: atuais[c][0]):
        ini, fim, _ = atuais[clip]
        corpo = src[ini:fim]
        it = iter(novos_por_clip[clip])
        corpo = re.sub(r'QuadroAnim\("[a-z0-9_]+"',
                       lambda _: f'QuadroAnim("{next(it)}"', corpo)
        partes.append(src[ultimo:ini])
        partes.append(corpo)
        ultimo = fim
    partes.append(src[ultimo:])
    KT.write_text("".join(partes))
    print("aplicado no MainActivity.kt (so tokens de pose)")


if __name__ == "__main__":
    main()
