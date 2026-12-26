#!/usr/bin/env python3
"""Quebra pingue-pongue A-B-A-B >=6 nos clips do Mobile (2026-12-25).

A logica de variante (blend33/67 alternando) cria A-B-A-B em alguns
clips; Sombra/novos ja tinham 34 sequencias assim antes da rodada
10:04. Correcao so de token: a cada 4 slots da sequencia entra uma
terceira pose da mesma familia (outro blend do par ou uma das pontas),
ticks/transforms/caixas intactos. Blend derivado declarado, nao e
desenho a mao. Uso: quebrar_pingpong_variante.py [--aplicar]
"""
import ast
import collections
import re
import sys
from pathlib import Path

RAIZ = Path.home() / "workspace"
KT = RAIZ / ("jogo-luta-3ds/mobile/app/src/main/java/br/com/"
             "darknessmetal7/guigofighters/MainActivity.kt")
APLICAR = "--aplicar" in sys.argv

FERRAMENTAS = ["darkness", "batuta", "nuscas", "alex", "piu", "mushi",
               "sombra", "rafael", "gil", "jao", "pv"]
PASTAS = {"darkness": "guigo", "batuta": "rodolpho", "nuscas": "nuscas",
          "alex": "alex", "piu": "piu", "mushi": "mushi",
          "sombra": "sombra", "rafael": "rafael", "gil": "gil",
          "jao": "joao", "pv": "pv"}


def pares_de(ferramenta):
    fonte = (RAIZ / "jogo-luta-3ds/mobile/tools" /
             f"{ferramenta}-video-2026-12-25/remapear_clips.py").read_text()
    for no in ast.parse(fonte).body:
        if (isinstance(no, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "pairs"
                        for t in no.targets)):
            return ast.literal_eval(no.value)
    return []


# token -> poses da mesma familia (pontas + blends do par)
FAMILIA = collections.defaultdict(list)
DISCO = set()
for ferramenta in FERRAMENTAS:
    pasta = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/sprites" /
             PASTAS[ferramenta] / "skin1")
    DISCO |= {p.stem for p in pasta.glob("*.png")}
    for a, b in pares_de(ferramenta):
        prefixo = a.split("_")[0] + "_"
        blends = [f"{prefixo}b_{a[len(prefixo):]}_{b[len(prefixo):]}{tag}"
                  for tag in ("33", "67")]
        for token in [a, b] + blends:
            for outro in [a, b] + blends:
                if outro != token and outro not in FAMILIA[token]:
                    FAMILIA[token].append(outro)


def sequencias(p):
    runs, i = [], 0
    while i < len(p) - 1:
        a, b = p[i], p[i + 1]
        if a != b:
            j = i + 2
            while j < len(p) and p[j] == (a if (j - i) % 2 == 0 else b):
                j += 1
            if j - i >= 6:
                runs.append((i, j - i, a, b))
            i = max(j - 1, i + 1)
        else:
            i += 1
    return runs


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


def terceira(a, b):
    """Pose da familia de A ou B, distinta das duas, blend primeiro."""
    for fonte in (a, b):
        candidatos = sorted(FAMILIA.get(fonte, []),
                            key=lambda t: 0 if "_b_" in t else 1)
        for c in candidatos:
            if c not in (a, b) and c in DISCO:
                return c
    return None


def main():
    src = KT.read_text()
    atuais = clips_de(src)
    novos_por_clip, trocas = {}, 0
    sem_terceira = []
    for clip, (ini, fim, toks) in atuais.items():
        toks = list(toks)
        for _ in range(50):
            runs = sequencias(toks)
            if not runs:
                break
            i, tamanho, a, b = runs[0]
            pos = i + 3
            c = terceira(a, b)
            if c is None:
                sem_terceira.append((clip, a, b))
                break
            toks[pos] = c
            trocas += 1
        if toks != atuais[clip][2]:
            novos_por_clip[clip] = toks
    restantes = sum(len(sequencias(t)) for t in
                    [novos_por_clip.get(c, v[2])
                     for c, v in atuais.items()])
    print(f"clips mexidos {len(novos_por_clip)}, slots trocados "
          f"{trocas}, pingue-pongue >=6 restantes {restantes}, "
          f"sem terceira pose {sem_terceira}")
    if not APLICAR:
        print("dry-run: nada alterado")
        return
    partes, ultimo = [], 0
    for clip in sorted(novos_por_clip, key=lambda c: atuais[c][0]):
        ini, fim, _ = atuais[clip]
        it = iter(novos_por_clip[clip])
        corpo = re.sub(r'QuadroAnim\("[a-z0-9_]+"',
                       lambda _: f'QuadroAnim("{next(it)}"', src[ini:fim])
        partes.append(src[ultimo:ini])
        partes.append(corpo)
        ultimo = fim
    partes.append(src[ultimo:])
    KT.write_text("".join(partes))
    print("aplicado (so tokens de pose)")


if __name__ == "__main__":
    main()
