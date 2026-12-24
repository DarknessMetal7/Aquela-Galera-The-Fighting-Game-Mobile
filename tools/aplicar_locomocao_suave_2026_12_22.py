#!/usr/bin/env python3
"""Locomocao suave 2026-12-22 (feedback do Guigo: personagens
"travados como se faltasse animacoes" andando/correndo).

Diagnostico medido no codigo/assets:
- andar: 30 subquadros = 6 poses repetidas 5x; passada fixa
  205px/ciclo -> Darkness (460px/s) repetia a sequencia de
  6 poses 11x/s (pose nova a cada ~0,9 tick, pulando pose);
  Batuta 7,5x/s. Correr: 18 = 6 poses 3x, passada 325px ->
  Darkness (989px/s) 9x/s, pose a cada ~1,1 tick.
- dy era rampa com reset seco a cada passo (salto de
  2-4px num tick), dx=0, rot quase constante; rastro da
  corrida sempre na pose estatica "andar".
- pular: A-B-A (base/variante/base) em 16 faixas de vy,
  pular5/pular6 fora do clip.

Correcao (sem PNG novo, sem tocar ticks/hurt/hit/dx=0,
frame data/dano/save/PvP intactos):
1) passadaCiclo por velocidade+ritmo do lutador: ciclo de
   2 passos com duracao natural (Darkness andar 0,68s,
   correr 0,46s; Batuta 0,85s/0,53s; Sombra herda do
   estilo copiado). Fase continua por deslocamento real.
2) Clips andar/correr/pular de Darkness/Batuta/Sombra e
   generico religados como UM ciclo de 2 passos usando
   poses+variantes/intermediarios ja existentes (distintas
   andar 6->8..11, correr 6->8..14, pular 4 familias ->
   16 poses monotonicas 3->2->1->4->5->6), dy em bob de
   2x/ciclo sem reset, rot com balanco do passo.
3) Rastro da corrida/dash usa a pose atual do clip.
"""
import math
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT_PATH = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
           "guigofighters/MainActivity.kt")
GRADLE = RAIZ / "app/build.gradle.kts"
README = RAIZ / "README.md"

# sequencias: um ciclo = 2 passos (15+15 andar, 9+9 correr)
SEQ = {
    "CLIP_ANDAR": (
        "andar andar2 andar2 andar4 andar6 andar6v15 andar5 andar5 "
        "andar3 andar4 andar6v25 andar6 andar2 andar4 andar4 "
        "andar3 andar5 andar6 andar6v25 andar5 andar2 andar2 andar4 "
        "andar6v15 andar6 andar andar2 andar4 andar5 andar6").split(),
    "CLIP_CORRER": (
        "correr correr2 correr4 correr5 correr6 correr6v15 correr3 "
        "correr2 correr4 correr5 correr5 correr6 correr6v25 correr3 "
        "correr2 correr4 correr5 correr6").split(),
    "CLIP_PULAR": (
        "pular3 pular3v15 pular3v25 pular2 pular2v15 pular2v25 "
        "pular pularv15 pularv25 pular4 pular4v15 pular4v25 "
        "pular5 pular5v15 pular5v25 pular6").split(),
    "CLIP_ANDAR_DARKNESS": (
        "andar d_andar15 andar2 andar2 andar4 d_andar45 andar6 "
        "d_andar65 andar6v15 andar5 andar5 andar3 andar3 andar2 andar4 "
        "d_andar45 andar6v25 andar6v15 andar d_andar15 andar2 andar4 "
        "andar4 andar6 d_andar65 andar5 andar3 andar3 andar2 andar4").split(),
    "CLIP_CORRER_DARKNESS": (
        "correr d_correr15 correr2 correr4 d_correr45 correr5 correr6 "
        "d_correr65 correr6v15 correr3 correr4 correr2 correr5 correr5 "
        "correr6 correr6v25 d_correr15 correr2").split(),
    "CLIP_PULAR_DARKNESS": (
        "pular3 d_pular35 pular3v15 pular2 d_pular25 pular2v15 "
        "pular d_pular15 pularv15 pular4 d_pular45 pular4v15 "
        "pular5 d_pular55 pular5v15 d_pular65").split(),
    "CLIP_ANDAR_BATUTA": (
        "andar andar2 andar2 andar4 andar6 b_andar6v15 andar3 andar3 "
        "andar2 andar4 andar5 andar5 andar6 andar6v15 andar6v25 "
        "andar andar2 andar4 andar4 andar6 b_andar6v25 andar3 andar2 "
        "andar2 andar4 andar5 andar6 andar6v15 andar6v25 andar6").split(),
    "CLIP_CORRER_BATUTA": (
        "correr b_correrv15 correr2 b_correr2v15 correr4 correr5 "
        "correr6 b_correr6v15 correr6v15 correr3 correr4 b_correrv25 "
        "correr2 b_correr2v25 correr5 correr6 b_correr6v25 "
        "correr6v25").split(),
    "CLIP_PULAR_BATUTA": (
        "pular3 b_pular3v15 b_pular3v25 pular2 b_pular2v15 b_pular2v25 "
        "pular b_pularv15 pularv15 b_pularv25 pular4 b_pular4v15 "
        "b_pular4v25 pular5 b_pular5v15 pular6").split(),
    "CLIP_ANDAR_SOMBRA": (
        "andar andar2 andar2 andar4 andar6 s_andar6v15 andar5 andar5 "
        "andar3 andar4 andar6v15 andar6v25 andar6 andar2 andar4 "
        "andar3 andar5 andar4 andar6 s_andar6v25 andar5 andar2 andar2 "
        "andar4 andar6v25 andar6v15 andar6 andar3 andar2 andar4").split(),
    "CLIP_CORRER_SOMBRA": (
        "correr correr2 correr4 correr5 correr6 s_correr6v15 correr6v15 "
        "correr3 correr2 correr4 correr5 correr5 correr6 s_correr6v25 "
        "correr6v25 correr3 correr2 correr4").split(),
    "CLIP_PULAR_SOMBRA": (
        "pular3 s_pular3v15 s_pular3v25 pular2 s_pular2v15 s_pular2v25 "
        "pular s_pularv15 pularv15 s_pularv25 pular4 s_pular4v15 "
        "s_pular4v25 pular5 s_pular5v15 pular6").split(),
}
# (amplitude bob dy, inclinacao base, balanco rot) por clip
CURVA = {
    "CLIP_ANDAR": (6.0, 2.0, 0.9),
    "CLIP_CORRER": (9.5, 4.5, 1.2),
    "CLIP_ANDAR_DARKNESS": (7.0, 5.0, 1.1),
    "CLIP_CORRER_DARKNESS": (10.0, 9.5, 1.4),
    "CLIP_ANDAR_BATUTA": (5.0, 3.6, 0.9),
    "CLIP_CORRER_BATUTA": (8.0, 6.4, 1.2),
    "CLIP_ANDAR_SOMBRA": (6.0, 5.0, 1.0),
    "CLIP_CORRER_SOMBRA": (10.0, 9.5, 1.3),
}


def entradas_clip(src, nome):
    """(inicio, fim, [(ini, fim, texto)]) do listOf do clip."""
    ini = src.index(f"val {nome} by lazy")
    ini_lista = src.index("listOf(", ini) + len("listOf(")
    pos, profundidade, ents = ini_lista, 1, []
    i = ini_lista
    while profundidade > 0:
        c = src[i]
        if c == "(":
            profundidade += 1
        elif c == ")":
            profundidade -= 1
            if profundidade == 0:
                break
        i += 1
    fim_lista = i
    j = ini_lista
    while True:
        k = src.find("QuadroAnim(", j, fim_lista)
        if k < 0:
            break
        prof, m = 0, k + len("QuadroAnim")
        while True:
            if src[m] == "(":
                prof += 1
            elif src[m] == ")":
                prof -= 1
                if prof == 0:
                    break
            m += 1
        ents.append((k, m + 1, src[k:m + 1]))
        j = m + 1
    return ini_lista, fim_lista, ents


def fmt(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return (s if s not in ("-0", "") else "0") + "f"


def reescrever_clip(src, nome):
    seq = SEQ[nome]
    _, _, ents = entradas_clip(src, nome)
    assert len(ents) == len(seq), (nome, len(ents), len(seq))
    novos = []
    for idx, ((a, b, texto), pose) in enumerate(zip(ents, seq)):
        novo = re.sub(r'QuadroAnim\("[^"]+"',
                      f'QuadroAnim("{pose}"', texto, count=1)
        if nome in CURVA:
            amp, lean, sway = CURVA[nome]
            fase = idx / len(seq)
            # bob 2x/ciclo: baixo no contato, alto na passagem/voo
            dy = -amp * (0.5 + 0.5 * math.sin(4 * math.pi * fase
                                               - math.pi / 2))
            rot = lean + sway * math.sin(4 * math.pi * fase)
            for chave, valor in (("dy", dy), ("rot", rot)):
                padrao = re.compile(rf"\b{chave} = -?[\d.]+f")
                if padrao.search(novo):
                    novo = padrao.sub(f"{chave} = {fmt(valor)}",
                                      novo, count=1)
                else:
                    novo = novo.replace(
                        f'QuadroAnim("{pose}", 1,',
                        f'QuadroAnim("{pose}", 1, {chave} = {fmt(valor)},',
                        1)
        novos.append((a, b, novo))
    for a, b, novo in reversed(novos):
        src = src[:a] + novo + src[b:]
    return src


def main():
    src = KT_PATH.read_text(encoding="utf-8")
    if "13.6f / mov.andarFreq" in src:
        print("ja aplicado; nada a fazer")
        return
    for nome in SEQ:
        src = reescrever_clip(src, nome)

    velho = """    private fun passadaCiclo(l: Lutador, correndo: Boolean): Float =
        (if (correndo) 325f else 205f) * l.def.alturaEscala"""
    novo = """    // 2026-12-22 LOCOMOCAO SUAVE: a passada fixa antiga
    // (205/325px) fazia a sequencia de 6 poses repetir
    // 7-11x/s (pose pulando a cada tick = "travado como se
    // faltasse animacao", feedback do Guigo). Agora o ciclo
    // de 2 passos dura o tempo natural do ritmo de cada um
    // (Darkness andar 0,68s/correr 0,46s, Batuta pesado
    // 0,85s/0,53s, Sombra herda do estilo copiado) e a
    // passada sai da velocidade real: fase por deslocamento
    // continua, pe plantado sem deslize, sem tocar
    // velocidade/dano/caixas/save (fasePasso e so fase).
    private fun passadaCiclo(l: Lutador, correndo: Boolean): Float {
        val mov = movimentoPers(l.def)
        val vel = l.def.velocidade * if (correndo)
            estiloMecanica(l.def).corridaMult else 1f
        val ciclo = if (correndo) 13.8f / mov.correrFreq
            else 13.6f / mov.andarFreq
        return vel * ciclo * l.def.alturaEscala / 1.02f
    }"""
    assert velho in src
    src = src.replace(velho, novo, 1)
    # comentario da passada antiga acima da funcao
    src = src.replace(
        "     * proporcional a altura: andar ~205px/ciclo (Darkness a\n"
        "     * 420px/s = ciclo de 0,50s, igual aos 30 ticks do clip;\n"
        "     * Batuta lento/pesado demora mais, Piu rapidinho), correr\n"
        "     * ~325px/ciclo (passada longa de voo). E ISTO que amarra a",
        "     * proporcional a velocidade e ao ritmo de cada lutador\n"
        "     * (2026-12-22; antes fixa em 205/325px, ciclo curto\n"
        "     * demais pra velocidade real). E ISTO que amarra a", 1)

    rastro_velho = """                rastros.add(Rastro(l.x, CHAO, l.virado,
                    if (l.dashT > 0f && !l.correndo) "andar" else "andar","""
    rastro_novo = """                // 2026-12-22: rastro na pose ATUAL do clip
                // (antes sempre "andar" estatico, mesmo
                // correndo -- fantasma travado atras do corpo)
                val (clipRastro, idxRastro) = quadroAtual(l)
                rastros.add(Rastro(l.x, CHAO, l.virado,
                    clipRastro.quadros[idxRastro].pose,"""
    assert rastro_velho in src
    src = src.replace(rastro_velho, rastro_novo, 1)

    assert 'VERSAO_JOGO = "0.163.0"' in src
    src = src.replace('VERSAO_JOGO = "0.163.0"',
                      'VERSAO_JOGO = "0.164.0"', 1)
    KT_PATH.write_text(src, encoding="utf-8")

    gradle = GRADLE.read_text(encoding="utf-8")
    gradle = gradle.replace("versionCode = 226", "versionCode = 227", 1)
    gradle = gradle.replace('versionName = "0.163.0"',
                            'versionName = "0.164.0"', 1)
    GRADLE.write_text(gradle, encoding="utf-8")

    readme = README.read_text(encoding="utf-8")
    nota = (
        "> **0.164.0 LOCAL (LOCOMOÇÃO SUAVE, 2026-12-22, sem subir):** "
        "feedback do Guigo — personagens andando/correndo \"travados "
        "como se faltasse animações\". Diagnóstico medido: andar era "
        "6 poses repetidas 5× em 30 subquadros com passada fixa de "
        "205px/ciclo (Darkness repetia a sequência 11×/s, pose pulando "
        "a cada tick; Batuta 7,5×/s), correr 6 poses 3× com 325px "
        "(Darkness 9×/s), `dy` em rampa com reset seco a cada passo, "
        "rastro da corrida sempre na pose estática `andar` e pulo em "
        "A-B-A sem `pular5/pular6`. Correção sem PNG novo: passada do "
        "ciclo de 2 passos pela velocidade+ritmo de cada lutador "
        "(Darkness andar 0,68s/correr 0,46s, Batuta 0,85s/0,53s, "
        "Sombra herda do estilo copiado; fase continua por "
        "deslocamento real, pé plantado sem deslize), clips "
        "andar/correr/pular de Darkness/Batuta/Sombra e genérico "
        "religados como um ciclo só com poses+variantes/"
        "intermediários já existentes (distintas andar 6→8–11, "
        "correr 6→8–14, pulo 16 poses monotônicas "
        "3→2→1→4→5→6), bob 2×/ciclo sem reset, balanço de tronco "
        "do passo e rastro na pose atual. Ticks/hurt/hit/`dx=0`/frame "
        "data/dano/save 3 slots/PvP intactos (hurt por índice "
        "idêntica ao backup). Honestidade: poses-base seguem as "
        "aprovadas com variantes derivadas — **não é desenho à mão "
        "quadro a quadro padrão do vídeo**; Nuscas/Alex/Piu/Mushi "
        "ganham o ritmo novo pela passada, mas a sequência própria "
        "deles segue 1–6 até a vez do DLC. Teste "
        "`tools/testar_locomocao_suave_2026_12_22.py`; vídeo-espelho "
        "da corrida em `capturas-reais/` (simulação fiel do motor, "
        "não captura de aparelho). Sem Java/Kotlin local: não "
        "compilado aqui, sem teste em aparelho, sem upload — ainda "
        "não é a vez do Guigo testar.\n>\n")
    assert readme.startswith("# Aquela Galera")
    cab, resto = readme.split("\n\n", 1)
    README.write_text(cab + "\n\n" + nota + resto, encoding="utf-8")
    print("aplicado: 12 clips + passada + rastro + 0.164.0/227")


if __name__ == "__main__":
    main()
