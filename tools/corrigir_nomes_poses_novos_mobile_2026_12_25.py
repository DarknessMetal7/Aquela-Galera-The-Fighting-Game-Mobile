#!/usr/bin/env python3
"""0.222.0: nomes das poses dos novos corrigidos no Mobile.

As folhas aprovadas de Rafael/Gil/PV vieram fora da ordem dos
nomes (descoberta da rodada 03:04 de 2026-12-25; ex.: "agachar"
do Gil e chute alto, o soco dele esta em "pular"). Mesmo mapa
visual conferido pose a pose no gerador do R36S
(r36s-ports/aquela-galera/tools/
gerar_novos_aprovados_r36s_2026_12_25.py, MAPA_FAMILIA/MAPA_POSE):
cada arquivo das familias trocadas passa a mostrar a pose
visualmente certa, no MESMO canvas do arquivo (exibicao/
proporcao do motor intactas, conteudo proporcional, pes na
base do bbox antigo). Jao veio na ordem certa -- nao mexer.
Jhonatan segue fora. Variante sem pose-fonte propria usa a
mais proxima da familia certa ou derivado declarado por
squash/shear leve -- nunca a mesma imagem repetida, nunca
desenho a mao novo, visual aprovado intacto.
"""
import hashlib
import re
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[3]  # ~/workspace
SPRITES = RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/sprites"

MAPA_FAMILIA = {
    "rafael": {"correr": "taunt", "soco": "pular", "chute": "agachar",
               "especial": "bloquear", "agachar": "correr",
               "pular": "taunt", "hit": "soco", "cair": "especial",
               "levantar": "hit", "taunt": "levantar",
               "vitoria": "levantar", "bloquear": "agachar",
               "dash": "taunt", "esquiva": "chute"},
    "gil": {"correr": "chute", "soco": "pular", "chute": "agachar",
            "especial": "levantar", "agachar": "cair",
            "pular": "hit", "hit": "especial", "levantar": "cair",
            "taunt": "tonto", "vitoria": "taunt",
            "bloquear": "bloquear", "dash": "chute",
            "esquiva": "virar", "tonto": "vitoria"},
    "pv": {"chute": "agachar", "agachar": "hit", "hit": "cair",
           "cair": "levantar", "levantar": "tonto",
           "bloquear": "virar", "dash": "correr",
           "esquiva": "bloquear", "tonto": "cair"},
}
MAPA_POSE = {"gil": {"agachar": "cair2", "bloquear": "bloquear3",
                     "bloquear2": "dash2"}}


def familia(stem):
    return re.match(r"[a-z]+", stem).group(0)


def candidatos(stem, disponiveis, mapa):
    """Mesma logica do gerador do R36S: poses-fonte candidatas."""
    fam = familia(stem)
    resto = stem[len(fam):]
    fam = mapa.get(fam, fam)
    base = re.match(r"\d*", resto).group(0)
    sufixo = resto[len(base):]
    ordem = []
    if base in ("15", "25"):
        de = "1" if base == "15" else "2"
        ordem += [f"{fam}v{base}", f"m_{fam}{'' if de == '1' else de}_{fam}2",
                  f"{fam}{'' if de == '1' else de}v25", f"{fam}"]
    elif base:
        ordem += [f"{fam}{base}", f"{fam}{base}v15", f"{fam}{base}v25"]
    else:
        ordem += [fam, f"{fam}v15", f"{fam}v25"]
    if sufixo:
        ordem = [f"{fam}{base}v15", f"{fam}{base}v25",
                 f"m_{fam}{base}_{fam}2", f"{fam}{base}", fam] + ordem
    ordem += sorted(s for s in disponiveis
                    if familia(s.replace("m_", "").replace("t_", "")) == fam
                    or s.startswith(f"m_{fam}") or s.startswith(f"t_{fam}"))
    ordem += [fam, "idle"]
    vistos, out = set(), []
    for c in ordem:
        if c in disponiveis and c not in vistos:
            vistos.add(c)
            out.append(c)
    return out


def derivado(im, variante):
    sy, shear = [(0.985, 0.02), (1.015, -0.02), (0.975, -0.03),
                 (1.025, 0.03), (0.99, 0.04), (1.01, -0.04)][variante % 6]
    w, h = im.size
    im = im.resize((w, max(8, round(h * sy))), Image.LANCZOS)
    im = im.transform((w + round(abs(shear) * h), im.height),
                      Image.AFFINE, (1, shear, -shear * h if shear > 0 else 0,
                                     0, 1, 0), Image.BICUBIC)
    return im.crop(im.getchannel("A").getbbox())


def mapear_ponta(ponta, mapa):
    fam = familia(ponta)
    return mapa.get(fam, fam) + ponta[len(fam):]


def fonte_de(stem, disponiveis, mapa, mapa_pose):
    """Lista ordenada de poses-fonte pro arquivo alvo."""
    if stem in mapa_pose:
        return [mapa_pose[stem]]
    if stem.startswith(("m_", "t_")):
        corpo = stem[2:]
        partes = corpo.split("_")
        sufixo = ""
        if partes[-1] in ("33", "67"):
            sufixo = "_" + partes.pop()
        if len(partes) == 2:
            a, b = (mapear_ponta(p, mapa) for p in partes)
            ordem = [f"{stem[:2]}{a}_{b}{sufixo}", f"m_{a}_{b}"]
            ordem += candidatos(partes[0], disponiveis, mapa)
            ordem += candidatos(partes[1], disponiveis, mapa)
            return [c for c in dict.fromkeys(ordem) if c in disponiveis]
    return candidatos(stem, disponiveis, mapa)


def afetado(stem, mapa):
    if stem.startswith(("m_", "t_")):
        pontas = stem[2:].split("_")
        return any(familia(p) in mapa for p in pontas if p not in ("33", "67"))
    return familia(stem) in mapa


def main():
    for nome, mapa in MAPA_FAMILIA.items():
        pasta = SPRITES / nome / "skin1"
        originais = {p.stem: Image.open(p).convert("RGBA")
                     for p in sorted(pasta.glob("*.png"))}
        disponiveis = set(originais)
        usados, derivados, trocados = {}, 0, 0
        resultado = {}
        for stem in sorted(originais):
            if not afetado(stem, mapa):
                resultado[stem] = originais[stem]
                continue
            cands = fonte_de(stem, disponiveis, mapa,
                             MAPA_POSE.get(nome, {}))
            fonte = next((c for c in cands if c not in usados), None)
            if fonte is None:
                fonte = cands[0]
            variante = usados.get(fonte, 0)
            usados[fonte] = variante + 1
            im = originais[fonte]
            im = im.crop(im.getchannel("A").getbbox())
            if variante:
                derivados += 1
                im = derivado(im, variante)
            antigo = originais[stem]
            bb = antigo.getchannel("A").getbbox()
            alt = bb[3] - bb[1]
            escala = alt / im.height
            if im.width * escala > bb[2] - bb[0]:
                escala = (bb[2] - bb[0]) / im.width
            im = im.resize((max(8, round(im.width * escala)),
                            max(8, round(im.height * escala))),
                           Image.LANCZOS)
            tela = Image.new("RGBA", antigo.size, (0, 0, 0, 0))
            tela.alpha_composite(
                im, ((bb[0] + bb[2] - im.width) // 2, bb[3] - im.height))
            resultado[stem] = tela
            trocados += 1
        # nenhuma imagem exata repetida no personagem inteiro
        vistos, repetidos = {}, 0
        for stem in sorted(resultado):
            im = resultado[stem]
            h = hashlib.md5(im.tobytes()).hexdigest()
            if h in vistos:
                repetidos += 1
                bb = im.getchannel("A").getbbox()
                conteudo = derivado(im.crop(bb), repetidos)
                tela = Image.new("RGBA", im.size, (0, 0, 0, 0))
                tela.alpha_composite(
                    conteudo,
                    ((bb[0] + bb[2] - conteudo.width) // 2,
                     bb[3] - conteudo.height))
                resultado[stem] = tela
                h = hashlib.md5(tela.tobytes()).hexdigest()
            vistos[h] = stem
        for stem, im in resultado.items():
            im.save(pasta / f"{stem}.png", optimize=True)
        print(f"{nome}: {trocados} arquivos remapeados, "
              f"{derivados} derivados declarados, "
              f"{repetidos} repetidos desfeitos, "
              f"{len(resultado)} PNG, {len(vistos)} unicos")


if __name__ == "__main__":
    main()
