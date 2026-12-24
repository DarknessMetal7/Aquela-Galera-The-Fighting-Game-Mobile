#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.168.1 (2026-12-22, local).

Auditoria de quadros: 83 dos 433 clips nao tinham nenhum morph
intermediario -- justamente as transicoes de movimentacao
(andarInicio/Fim, corridaInicioParado, freada, pouso, prePulo,
sairGuarda, dashTras, virar) e assinaturas de deslocamento
(empurraoCD, ombrada, recuo, rodado do Piu). O gerador da
0.168.0 pulava esses slots porque par_sensato recusava pares de
familias diferentes (idle3->andar, dash3->esquiva4, pular5->
correr...). Aqui o slot de variante v15/v25, repetido ou ultimo
hold na borda da transicao vira o morph DERIVADO entre a pose
deste slot e a proxima pose-base, so nos clips dos 6 principais
+ Sombra (genericos ficam: asset novo neles exigiria gerar nas
pastas dos 5 novos provisorios, rosto nao aprovado -- nao mexer).
Ticks/dx/dy/esc/rot/smear/ghost/hurt/hit por indice identicos;
nenhum slot com hit muda; ativo intacto. Nao e desenho a mao
nem igual ao video.
"""
import os, re, shutil, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_morphs_fluidez_2026_12_22 as G

BAK = os.path.join(G.RAIZ, "tools/MainActivity-antes-morphs-"
                   "transicao-2026-12-22.kt.bak")
PRINCIPAIS = ["guigo", "rodolpho", "nuscas", "alex", "piu",
              "mushi", "sombra"]

def dono(nome):
    for suf, pasta in G.DONO.items():
        if nome.endswith(suf):
            return pasta
    for pre, pasta in G.ASSINATURA:
        if nome.startswith(pre):
            return pasta
    return None

def main():
    if not os.path.exists(BAK):
        shutil.copy(G.KT, BAK)
    src = open(BAK, encoding="utf-8").read()
    clips = G.parse_clips(src)
    morph_nome, tarefas, trocas = {}, {}, []
    afetados = set()
    for var, nome, ini, fim, quadros in clips:
        if any(q[0].startswith("m_") for q in quadros):
            continue
        pasta = dono(nome)
        if not pasta:
            continue
        bases = [G.base_pose(q[0], pasta) for q in quadros]
        for i, q in enumerate(quadros):
            if q[2]:  # ativo com hitbox: intacto
                continue
            variante = q[0] != bases[i]
            repetido = (i > 0 and q[0] == quadros[i-1][0]) or \
                (i + 1 < len(quadros) and
                 q[0] == quadros[i+1][0])
            borda = i > 0 and bases[i-1] == bases[i] and \
                i + 1 < len(bases) and bases[i+1] != bases[i]
            if not (variante or repetido or borda):
                continue
            prev = bases[i]
            prox = bases[i+1] if i + 1 < len(bases) else None
            if not prox or prev == prox:
                continue
            if G.par_sensato(prev, prox):
                continue  # ja era coberto pela 0.168.0
            if not (G.existe(pasta, prev) and
                    G.existe(pasta, prox)):
                continue
            chave = frozenset((prev, prox))
            nome_m = morph_nome.setdefault(
                chave, f"m_{prev}_{prox}")
            for p in PRINCIPAIS:
                if G.existe(p, prev) and G.existe(p, prox):
                    tarefas[(p, nome_m)] = (
                        os.path.join(G.SPR, p, "skin1",
                                     prev + ".png"),
                        os.path.join(G.SPR, p, "skin1",
                                     prox + ".png"))
            trecho = src[q[3]:q[4]]
            m = re.search(r'QuadroAnim\("([^"]+)"', trecho)
            trocas.append((q[3] + m.start(1),
                           q[3] + m.end(1), nome_m))
            afetados.add(nome)
    print(f"clips afetados {len(afetados)}, slots {len(trocas)}, "
          f"pares {len(morph_nome)}, PNGs {len(tarefas)}")
    lista = [(p, n, pa, pb) for (p, n), (pa, pb)
             in sorted(tarefas.items())]
    with Pool(4) as pool:
        for k, _ in enumerate(pool.imap_unordered(G._gerar,
                                                  lista), 1):
            if k % 50 == 0 or k == len(lista):
                print(f"  morphs {k}/{len(lista)}")
    # fatorPose dos morphs novos (media das poses-base)
    ini_f = src.index("private fun fatorPose")
    trecho_f = src[ini_f:src.index("else -> 1f", ini_f)]
    fatores = {}
    for nomes, val in re.findall(
            r'((?:\"[a-z0-9_]+\",?\s*)+)->\s*([\d.]+)f',
            trecho_f):
        for n in re.findall(r'"([a-z0-9_]+)"', nomes):
            fatores[n] = float(val)
    linhas = []
    for chave, nome_m in sorted(morph_nome.items(),
                                key=lambda kv: kv[1]):
        if nome_m in fatores:
            continue
        a, b = sorted(chave)
        f = (fatores.get(a, 1.0) + fatores.get(b, 1.0)) / 2
        linhas.append(f'        "{nome_m}" -> {f:.3f}f')
    bloco = ("        // 0.168.1 morphs de transicao de\n"
             "        // movimentacao: fator = media das\n"
             "        // poses-base (altura nao salta)\n"
             + "\n".join(linhas) + "\n")
    novo = src
    pos_else = src.index("else -> 1f", ini_f)
    edicoes = trocas + [(pos_else, pos_else, bloco)]
    # bump local 0.168.1 (sem subir)
    for velho, novo_v in [('VERSAO_JOGO = "0.168.0"',
                           'VERSAO_JOGO = "0.168.1"')]:
        i = src.index(velho)
        edicoes.append((i, i + len(velho), novo_v))
    for i, f, texto in sorted(edicoes, key=lambda e: -e[0]):
        novo = novo[:i] + texto + novo[f:]
    open(G.KT, "w", encoding="utf-8").write(novo)
    print("MainActivity religado:", len(trocas), "slots,",
          len(linhas), "fatores novos")

if __name__ == "__main__":
    main()
