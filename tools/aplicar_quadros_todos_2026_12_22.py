#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.163.0 (2026-12-22).

Autorizacao do Guigo (09:21 -03): Darkness escolhe o melhor em
tudo que falta de aprovacao, personagens 100% pro Natal.
Coreografias dos especiais do Darkness escolhidas: TODAS A-E,
mapeadas nos golpes que ja existem (A Eclipse cruzado = garra
cruzada/rekka, B Rasgo ascendente = gancho, C Teleporte de
sombra, D Rekka tres rasgos, E Garra descendente/aerea) -- sem
golpe, comando, dano ou frame data novos.

Fecha os 22 repeats de garra/teleporte do Darkness e, na ordem
dele (Batuta, Nuscas, Alex, Piu, Mushi, Sombra + generico dos
novos provisorios), zera as transicoes na mesma pose de TODOS
os clips: subquadro repetido alterna variante de movimento
secundario da MESMA pose aprovada (dobras/luz de borda na
direcao aprovada de cada um; pele/rosto/maos pixel-identicos;
Darkness magrinho, garra sempre, sem projetil, uma skin).
So o nome da pose muda: ticks/dx/dy/escala/rot/ghost/smear/
hit/hurt/dano/save/PvP/replay intactos.
Honestidade: intermediario derivado da folha aprovada, nao
desenho a mao quadro a quadro padrao do video.
Backup: docs/backup-2026-12-22-quadros/MainActivity.kt.antes
"""
import os, re, sys, zipfile, collections
sys.path.insert(0, os.path.expanduser('~/workspace/jogo-luta-3ds/tools'))
from editar_variante_movimento import variante

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'

DONO = {  # dono -> (pasta, prefixo variante)
    'Darkness': ('guigo', 'd_'), 'Batuta': ('rodolpho', 'b_'),
    'Nuscas': ('nuscas', 'n_'), 'Alex': ('alex', 'a_'),
    'Piu': ('piu', 'p_'), 'Mushi': ('mushi', 'm_'),
    'Sombra': ('sombra', 's_'), 'generico': (None, ''),
}
TODAS_PASTAS = ['guigo', 'rodolpho', 'nuscas', 'alex', 'piu',
                'mushi', 'sombra', 'joao', 'jonathan', 'rafael',
                'gil', 'pv']


def dono(nome):
    n = nome.upper()
    for novo in ("JOAO", "JONATHAN", "RAFAEL", "GIL", "PV"):
        if re.search(rf"(^|_){novo}(_|$)", n):
            return 'generico'
    if "SOMBRA" in n: return "Sombra"
    if "BATUTA" in n: return "Batuta"
    if "NUSCAS" in n: return "Nuscas"
    if "ALEX" in n: return "Alex"
    if "PIU" in n: return "Piu"
    if "MUSHI" in n: return "Mushi"
    if "DARK" in n or "GARRA" in n or "TELEPORTE" in n or "TREVA" in n:
        return "Darkness"
    return "generico"


def clips(src):
    starts = [(m.start(), m.group(1)) for m in
              re.finditer(r'\bval (CLIP_[A-Z0-9_]+) by lazy', src)]
    out = []
    for i, (pos, nome) in enumerate(starts):
        fim = starts[i + 1][0] if i + 1 < len(starts) else pos + 20000
        bloco = src[pos:fim]
        corte = bloco.find('"))) }')
        if corte > 0:
            fim = pos + corte
            bloco = src[pos:fim]
        quadros = list(re.finditer(r'QuadroAnim\("([a-z0-9_]+)"', bloco))
        if quadros:
            out.append((nome, pos, fim, quadros))
    return out


def fatores(src):
    ini = src.index('private fun fatorPose')
    trecho = src[ini:src.index('else -> 1f', ini)]
    fat = {}
    for m in re.finditer(r'((?:"[a-z0-9_]+",?\s*)+)->\s*([0-9.]+)f', trecho):
        for nome in re.findall(r'"([a-z0-9_]+)"', m.group(1)):
            fat[nome] = float(m.group(2))
    return fat


SUFIXOS = ('15', '25', '35', '45', '55', '65', '75', '85', '95')


def raiz_variante(prefixo, base):
    tronco = base[len(prefixo):] if prefixo and base.startswith(prefixo) else base
    m = re.fullmatch(r'(.*?)(15|25|35|45|55|65|75|85|95)', tronco)
    if m and prefixo:  # base ja e variante (d_garra15): irmaos d_garraXX
        return prefixo + m.group(1), True
    return f'{prefixo}{tronco}v', False


def nome_variante(prefixo, base, fase, existentes):
    raiz, _ = raiz_variante(prefixo, base)
    for suf in SUFIXOS:
        cand = f'{raiz}{suf}'
        if cand != base and cand not in existentes:
            existentes.add(cand)
            return cand
    raise RuntimeError(base)


def main():
    src = open(KT, encoding='utf-8').read()
    fat = fatores(src)
    # arquivos existentes por pasta
    arquivos = {p: {f[:-4] for f in os.listdir(f'{SPR}/{p}/skin1')
                    if f.endswith('.png')} for p in TODAS_PASTAS}
    # pool de variantes por (dono, base): existentes + geradas
    pool = {}
    gerar = []  # (pasta, nome, base, fase)

    def variantes_de(dn, base):
        chave = (dn, base)
        if chave in pool:
            return pool[chave]
        pasta, prefixo = DONO[dn]
        raiz, _ = raiz_variante(prefixo, base)
        ref = arquivos[pasta] if pasta else arquivos['sombra']
        exist = sorted(x for x in ref if x != base and
                       re.fullmatch(rf'{re.escape(raiz)}(15|25|35|45|55|65|75|85|95)', x))
        lista = list(exist)
        pastas = [pasta] if pasta else TODAS_PASTAS
        while len(lista) < 2:
            usados = set()
            for p in pastas:
                usados |= arquivos[p]
            nome = nome_variante(prefixo, base, len(lista), usados)
            lista.append(nome)
            for p in pastas:
                if base in arquivos[p]:
                    gerar.append((p, nome, base, len(lista) - 1))
                    arquivos[p].add(nome)
        pool[chave] = lista
        return lista

    trocas = collections.Counter()
    repet_antes = repet_depois = 0
    novos_nomes = collections.defaultdict(set)  # dono -> nomes gerados
    # religar de tras pra frente (offsets estaveis)
    for nome, pos, fim, quadros in reversed(clips(src)):
        dn = dono(nome)
        poses = [q.group(1) for q in quadros]
        repet_antes += sum(1 for a, b in zip(poses, poses[1:]) if a == b)
        novas = list(poses)
        for i in range(1, len(novas)):
            if novas[i] == novas[i - 1]:
                cands = [c for c in variantes_de(dn, poses[i])
                         if c != novas[i - 1]
                         and (i + 1 >= len(novas) or c != novas[i + 1])]
                if not cands:
                    cands = [c for c in variantes_de(dn, poses[i])
                             if c != novas[i - 1]]
                novas[i] = cands[0]
                trocas[dn] += 1
        repet_depois += sum(1 for a, b in zip(novas, novas[1:]) if a == b)
        bloco = src[pos:fim]
        for q, nova in zip(reversed(quadros), reversed(novas)):
            if q.group(1) != nova:
                bloco = (bloco[:q.start()] + f'QuadroAnim("{nova}"'
                         + bloco[q.end():])
        src = src[:pos] + bloco + src[fim:]
    print('repeats', repet_antes, '->', repet_depois, dict(trocas))
    assert repet_depois == 0
    for p, nome, base, fase in gerar:
        novos_nomes[p].add(nome)
    # gerar PNGs
    for i, (p, nome, base, fase) in enumerate(gerar):
        destino = f'{SPR}/{p}/skin1/{nome}.png'
        if os.path.exists(destino):
            continue  # retomada apos falha pos-geracao
        im = variante(f'{SPR}/{p}/skin1/{base}.png',
                      seed=700 + i, fase=fase)
        im.save(destino, optimize=True)
    print('PNGs gerados', len(gerar),
          {p: len(v) for p, v in sorted(novos_nomes.items())})
    # preload + fatorPose
    def lista_kt(nomes):
        nomes = sorted(nomes)
        return ',\n        '.join(
            ', '.join(f'"{n}"' for n in nomes[i:i + 4])
            for i in range(0, len(nomes), 4))
    ancoras = {
        'generico': ('"tonto2")', None),
        'guigo': ('"d_levantar35", "d_pular05", "d_pular85", "d_pular95",\n        "d_tonto35", "d_tonto45", "d_virar35")', None),
        'rodolpho': ('"b_carga", "b_punho", "b_retorno")', None),
        'nuscas': ('"n_chama", "n_giro_baixo", "n_giro_alto")', None),
        'alex': ('"a_aponta", "a_sumico", "a_corte")', None),
        'piu': ('"p_aponta", "p_soco", "p_rastro")', None),
        'mushi': ('"m_judo", "m_agarra", "m_palma")', None),
        'sombra': ('"d_guarda2", "d_garra", "d_cruzado2")\n    // 0.162.0', None),
    }
    # generico: variantes sem prefixo geradas em todas as pastas
    gen = set()
    for (dn, base), lista in pool.items():
        if dn == 'generico':
            gen |= {x for x in lista}
    # so as geradas agora (nao existiam): estao em novos_nomes de joao
    # retomada: variantes ja geradas em disco entram igual
    padrao_var = re.compile(r'v(15|25|35|45|55|65|75|85|95)$')
    for pasta in TODAS_PASTAS:
        for n in arquivos[pasta]:
            if padrao_var.search(n) and f'"{n}"' not in src:
                novos_nomes[pasta].add(n)
    gen_geradas = {n for n in novos_nomes.get('joao', set())
                   if not re.match(r'^(d_|b_|n_|a_|p_|m_|s_)', n)}
    insercoes = {'generico': gen_geradas}
    for pasta in ('guigo', 'rodolpho', 'nuscas', 'alex', 'piu',
                  'mushi', 'sombra'):
        insercoes[pasta] = {n for n in novos_nomes.get(pasta, set())
                            if n not in gen_geradas}
    for chave, nomes in insercoes.items():
        if not nomes:
            continue
        ancora = ancoras[chave][0]
        assert src.count(ancora) == 1, (chave, src.count(ancora))
        if chave == 'sombra':
            novo = ('"d_guarda2", "d_garra", "d_cruzado2",\n'
                    '        // 2026-12-22 variantes Sombra D\n        '
                    + lista_kt(nomes) + ')\n    // 0.162.0')
        else:
            novo = (ancora[:-1] + ',\n'
                    '        // 2026-12-22 variantes movimento secundario\n'
                    '        ' + lista_kt(nomes) + ')')
        src = src.replace(ancora, novo, 1)
    # fatorPose das variantes geradas = fator da base
    base_de = {}
    for (dn, base), lista in pool.items():
        for x in lista:
            base_de.setdefault(x, base)
    linhas = []
    vistos = set()
    # base da variante pelo nome (retomada): tira vNN / prefixo
    for pasta, nomes in novos_nomes.items():
        for nome in nomes:
            if nome not in base_de:
                m = re.fullmatch(r'(.+?)v(15|25|35|45|55|65|75|85|95)', nome)
                if m:
                    tronco = m.group(1)
                    base_de[nome] = tronco
    gerar_fator = [(p, n, base_de.get(n, n), 0)
                   for p, nomes in novos_nomes.items() for n in nomes]
    for p, nome, base, fase in gerar + gerar_fator:
        if nome in vistos or nome in fat:
            continue
        vistos.add(nome)
        f = fat.get(base, 1.0)
        linhas.append(f'        "{nome}" -> {f}f' if f != 1.0
                      else f'        "{nome}" -> 1f')
    ancora_f = '        "m_palma" -> 0.92f\n        else -> 1f'
    assert src.count(ancora_f) == 1
    src = src.replace(ancora_f,
                      '        "m_palma" -> 0.92f\n'
                      '        // 2026-12-22 variantes: fator da base\n'
                      + '\n'.join(linhas) + '\n        else -> 1f', 1)
    # versao
    assert src.count('VERSAO_JOGO = "0.162.0"') == 1
    src = src.replace('VERSAO_JOGO = "0.162.0"',
                      'VERSAO_JOGO = "0.163.0"', 1)
    open(KT, 'w', encoding='utf-8').write(src)
    # gradle + zips + workflow
    gpath = f'{MOB}/app/build.gradle.kts'
    g = open(gpath, encoding='utf-8').read()
    g = g.replace('versionCode = 224', 'versionCode = 226')
    g = g.replace('versionName = "0.162.0"', 'versionName = "0.163.0"')
    open(gpath, 'w', encoding='utf-8').write(g)
    total = 0
    for p in TODAS_PASTAS:
        nomes = sorted(f for f in os.listdir(f'{SPR}/{p}/skin1')
                       if f.endswith('.png'))
        total += len(nomes)
        with zipfile.ZipFile(f'{MOB}/tools/sprites-{p}.zip', 'w',
                             zipfile.ZIP_DEFLATED) as z:
            for n in nomes:
                z.write(f'{SPR}/{p}/skin1/{n}', f'sprites/{p}/skin1/{n}')
        print(p, len(nomes))
    wf = f'{MOB}/.github/workflows/build.yml'
    t = open(wf, encoding='utf-8').read()
    t = t.replace('Darkness 160 PNGs', f'Darkness {len(os.listdir(SPR+"/guigo/skin1"))} PNGs')
    t = re.sub(r'\b875\b', str(total), t)
    t = t.replace('demais 65 cada', 'variantes 2026-12-22 em todos')
    open(wf, 'w', encoding='utf-8').write(t)
    print('total sprites', total)


if __name__ == '__main__':
    main()
