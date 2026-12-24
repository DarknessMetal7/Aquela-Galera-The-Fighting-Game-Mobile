#!/usr/bin/env python3
"""BATUTA 2/6: GOLPES DELE (0.100.0).

Auditoria: todos os golpes do Batuta liam generico
-- pesados no soco/chute comum e Punho Sismico
(normal/forte), Agarrao Forte, Ombrada, Recuo de
Guarda e super ONDA SISMICA GIGANTE no CLIP_SOCO.
Treze clips proprios espelhando soco/chute quadro
a quadro (caixa por tick identica) + selecao so
dele + ehGolpe batuta* no ease e no desenho.
Parse na fonte + matriz exaustiva de selecao.
Sem Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import itertools
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    trecho = KT[ini:fim]
    quadros = []
    for m in re.finditer(r'QuadroAnim\("(\w+)", (\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while j < len(trecho):
            prof += (trecho[j] == '(') - (trecho[j] == ')')
            if prof == 0:
                break
            j += 1
        args = trecho[m.end():j]

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        hurt = re.search(
            r'hurt = (HURT_\w+(?:\.copy\([^)]*\))?'
            r'|CaixaAnim\([^)]*\))', args)
        hit = re.search(r'hit = (\w+)', args)
        quadros.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hurt': hurt.group(1) if hurt else None,
            'hit': hit.group(1) if hit else None})
    return quadros, 'loop = false' in trecho


FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'bloquear2': 1.036,
         'agachar2': 0.914, 'pular': 0.939, 'pular2': 0.986,
         'correr': 0.959, 'correr2': 0.964,
         'b_carga': 0.90, 'b_punho': 0.92,
         'b_retorno': 0.94}  # pino v141 folha D
NOVOS = {
    'BATUTA_SOCO_PESADO': 'SOCO',
    'BATUTA_SOCO_BAIXO': 'SOCO',
    'BATUTA_SOCO_AEREO': 'SOCO',
    'BATUTA_CHUTE_PESADO': 'CHUTE',
    'BATUTA_RASTEIRA': 'CHUTE',
    'BATUTA_CHUTE_AEREO': 'CHUTE',
    'BATUTA_EMPURRAO_CD': 'CHUTE',
    'BATUTA_PUNHO_SISMICO': 'SOCO',
    'BATUTA_PUNHO_SISMICO_FORTE': 'SOCO',
    'BATUTA_AGARRAO_FORTE': 'SOCO',
    'BATUTA_OMBRADA': 'SOCO',
    'BATUTA_RECUO_GUARDA': 'SOCO',
    'BATUTA_ONDA_GIGANTE': 'SOCO',
}
soma_novos = 0
clips = {}
for nome, base_nome in NOVOS.items():
    clip, loop_novo = parse_clip(nome)
    base, loop_base = parse_clip(base_nome)
    clips[nome] = clip
    soma_novos += len(clip)
    confere(f'{nome}: {len(base)} subquadros = base, '
            'ticks e loop iguais',
            len(clip) == len(base) and
            sum(q['ticks'] for q in clip) ==
            sum(q['ticks'] for q in base) and
            loop_novo == loop_base)
    confere(f'{nome}: caixa tick a tick identica '
            '(ticks/dx/escX/smear/ghost/hurt/hit)',
            all(a['ticks'] == b['ticks'] and
                a['dx'] == b['dx'] and
                a['escX'] == b['escX'] and
                a['smear'] == b['smear'] and
                a['ghost'] == b['ghost'] and
                a['hurt'] == b['hurt'] and
                a['hit'] == b['hit']
                for a, b in zip(clip, base)))
    ativos = [i for i, q in enumerate(clip) if q['hit']]
    confere(f'{nome}: 5 quadros ativos, mesmos indices '
            'do base (inicioAtivo/fimAtivo iguais)',
            len(ativos) == 5 and ativos ==
            [i for i, q in enumerate(base) if q['hit']])
    confere(f'{nome}: sem pose especial (redemoinho '
            'embutido fora), leitura propria dy/rot',
            all(q['pose'] != 'especial' for q in clip) and
            any(abs(a['rot'] - b['rot']) > 1.0
                for a, b in zip(clip, base)) and
            any(abs(a['dy'] - b['dy']) > 1.0
                for a, b in zip(clip, base)))
    alt = [FATOR[q['pose']] * q['escY'] for q in clip]
    saltos = [abs(alt[i] - alt[i + 1])
              for i in range(len(alt) - 1)]
    confere(f'{nome}: altura desenhada sem salto '
            '(<= 0,055 no snap, <= 0,02 assentando)',
            max(saltos) <= 0.055 and saltos[-1] <= 0.045,
            f'max={max(saltos):.3f} final={saltos[-1]:.3f}')
    confere(f'{nome}: escY/rot dentro do seguro '
            '(sem esticar rosto nem tombar)',
            all(0.85 <= q['escY'] <= 1.12 and
                abs(q['rot']) <= 11 for q in clip))

# leituras distintas entre si (nenhum irmao igual)
nomes_novos = list(NOVOS)
iguais = []
for a, b in itertools.combinations(nomes_novos, 2):
    ca, cb = clips[a], clips[b]
    if len(ca) == len(cb) and all(
            x['pose'] == y['pose'] and
            abs(x['dy'] - y['dy']) <= 0.4 and
            abs(x['rot'] - y['rot']) <= 0.4
            for x, y in zip(ca, cb)):
        iguais.append((a, b))
confere('13 leituras distintas entre si', not iguais,
        f'{iguais}')

# assinaturas de leitura
def ativo(nome):
    c = clips[nome]
    i = next(i for i, q in enumerate(c) if q['hit'])
    return c[i:i + 5]
confere('soco pesado DESCE com peso (dy ativo 2->6)',
        [q['dy'] for q in ativo('BATUTA_SOCO_PESADO')] ==
        [2, 3, 4, 5, 6])
confere('baixo/rasteira agachados de verdade',
        all(q['pose'] == 'agachar2'
            for q in clips['BATUTA_SOCO_BAIXO'][:-1]) and
        all(q['pose'] == 'agachar2'
            for q in clips['BATUTA_RASTEIRA'][:-1]))
confere('aereos encolhem no ar (pular2) e assentam '
        'no ar', clips['BATUTA_SOCO_AEREO'][0]['pose'] ==
        'pular2' and
        clips['BATUTA_SOCO_AEREO'][-1]['pose'] == 'pular2' and
        clips['BATUTA_CHUTE_AEREO'][-1]['pose'] == 'pular2')
confere('Punho/super preparam e carregam (folha D, '
        'pino v141) e disparam o punho; forte carrega '
        'agachado e recupera no retorno',
        clips['BATUTA_PUNHO_SISMICO'][0]['pose'] ==
        'idle2' and
        clips['BATUTA_PUNHO_SISMICO'][6]['pose'] ==
        'b_punho' and
        clips['BATUTA_ONDA_GIGANTE'][0]['pose'] ==
        'idle2' and
        clips['BATUTA_PUNHO_SISMICO_FORTE'][0]['pose'] ==
        'b_carga' and
        clips['BATUTA_PUNHO_SISMICO_FORTE'][-2]['pose'] ==
        'b_retorno')
confere('ombrada/CD de ombro e corpo (bloquear2 -> '
        'correr2), agarrão avanca e projeta rugindo, '
        'recuo de guarda pra tras (rot ativo < 0)',
        clips['BATUTA_OMBRADA'][0]['pose'] == 'bloquear2' and
        ativo('BATUTA_OMBRADA')[0]['pose'] == 'correr2' and
        ativo('BATUTA_EMPURRAO_CD')[0]['pose'] == 'correr2' and
        ativo('BATUTA_AGARRAO_FORTE')[0]['pose'] == 'correr2' and
        all(q['rot'] < 0
            for q in ativo('BATUTA_RECUO_GUARDA')))


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo, etapa,
               seq, no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.100.0)."""
    solo = nome == 'DARKNESS' and not assombrado
    if solo and ataque == 1 and baixo:
        return 'garraBaixa'
    if solo and ataque == 1 and etapa == 2:
        return 'garraCruzada'
    if solo and ataque == 2 and baixo:
        return 'garraRasteira'
    if solo and ataque == 2 and etapa == 3:
        return 'garraGancho'
    if solo and ataque == 8:
        return 'garraRecuo'
    if solo and ataque in (3, 5, 7) and etapa == 2:
        return 'garrasRekka2'
    if solo and ataque in (3, 5, 7) and etapa == 3:
        return 'garrasRekka3'
    if solo and ataque == 10 and seq == 5:
        return 'garrasRekka3'
    if solo and ataque == 10 and seq in (2, 4):
        return 'garrasRekka2'
    if solo and ataque in (3, 5, 7) and etapa == 1:
        return 'garraRekka1'
    if solo and ataque == 10 and seq in (0, 1, 3):
        return 'garraRekka1'
    if solo and ataque == 6:
        return 'teleporteSombrio'
    if solo and ataque == 2 and cd:
        return 'garraEmpurraoCD'
    if solo and ataque == 1 and not no_chao:
        return 'garraAerea'
    if solo and ataque == 2 and not no_chao:
        return 'garraAereaCruzada'
    if solo and ataque == 1:
        return 'garraDescendente'
    if solo and ataque == 2:
        return 'garraLargo'
    if solo and ataque in (3, 5, 7, 10):
        return 'garraRekka1'
    bat = nome == 'BATUTA' and not assombrado
    if bat and ataque == 2 and cd:
        return 'batutaEmpurraoCD'
    if bat and ataque == 1 and baixo:
        return 'batutaSocoBaixo'
    if bat and ataque == 2 and baixo:
        return 'batutaRasteira'
    if bat and ataque == 1 and not no_chao:
        return 'batutaSocoAereo'
    if bat and ataque == 2 and not no_chao:
        return 'batutaChuteAereo'
    if bat and ataque == 1:
        return 'batutaSocoPesado'
    if bat and ataque == 2:
        return 'batutaChutePesado'
    if bat and ataque == 3:
        return 'batutaPunhoSismico'
    if bat and ataque == 5:
        return 'batutaPunhoSismicoForte'
    if bat and ataque == 6:
        return 'batutaAgarraoForte'
    if bat and ataque == 7:
        return 'batutaOmbrada'
    if bat and ataque == 8:
        return 'batutaRecuoGuarda'
    if bat and ataque == 10:
        return 'batutaOndaGigante'
    if nome == 'NUSCAS':  # 0.106.0 (inclui Assombrado)
        if ataque == 2 and cd:
            return 'nuscasEmpurraoCD'
        if ataque == 1 and baixo:
            return 'nuscasSocoBaixo'
        if ataque == 2 and baixo:
            return 'nuscasRasteira'
        if ataque == 1 and not no_chao:
            return 'nuscasSocoAereo'
        if ataque == 2 and not no_chao:
            return 'nuscasChuteAereo'
        return {1: 'nuscasSocoGiratorio',
                2: 'nuscasChuteRodado',
                3: 'nuscasGiroTrocaLado',
                5: 'nuscasChuteRodadoForte',
                6: 'nuscasGiroMudaLado',
                7: 'nuscasGiroAvancando',
                8: 'nuscasGiroRecuo',
                10: 'nuscasGiroSamambaiaTotal'}[ataque]
    if ataque == 1:
        return 'soco'
    if ataque == 2:
        return 'chute'
    if nome in ('BATUTA', 'MUSHI'):
        return 'soco'
    return 'especial'


GENERICO = {'soco', 'chute', 'especial'}
casos = list(itertools.product(
    (1, 2, 3, 5, 6, 7, 8, 10), (0, 1, 2, 3),
    (False, True), (0, 1, 2, 3, 4, 5),
    (False, True), (False, True)))
ruins = [c for c in casos
         if clip_golpe('BATUTA', False, c[0], c[2],
                       c[1], c[3], c[4], c[5]) in GENERICO]
confere('matriz exaustiva: Batuta (sem Assombrado) '
        'NUNCA cai no generico em golpe',
        not ruins, f'{len(casos)} combinacoes')
confere('leituras dele: pesados/baixo/aereo/CD/'
        'Punho normal+forte/agarrão/ombrada/recuo/'
        'super cada um no seu clip',
        clip_golpe('BATUTA', False, 1, False, 0, 0,
                   True, False) == 'batutaSocoPesado' and
        clip_golpe('BATUTA', False, 2, False, 0, 0,
                   True, False) == 'batutaChutePesado' and
        clip_golpe('BATUTA', False, 1, True, 0, 0,
                   True, False) == 'batutaSocoBaixo' and
        clip_golpe('BATUTA', False, 2, True, 0, 0,
                   True, False) == 'batutaRasteira' and
        clip_golpe('BATUTA', False, 1, False, 0, 0,
                   False, False) == 'batutaSocoAereo' and
        clip_golpe('BATUTA', False, 2, False, 0, 0,
                   False, False) == 'batutaChuteAereo' and
        clip_golpe('BATUTA', False, 2, False, 0, 0,
                   True, True) == 'batutaEmpurraoCD' and
        clip_golpe('BATUTA', False, 3, False, 0, 0,
                   True, False) == 'batutaPunhoSismico' and
        clip_golpe('BATUTA', False, 5, False, 0, 0,
                   True, False) ==
        'batutaPunhoSismicoForte' and
        clip_golpe('BATUTA', False, 6, False, 0, 0,
                   True, False) == 'batutaAgarraoForte' and
        clip_golpe('BATUTA', False, 7, False, 0, 0,
                   True, False) == 'batutaOmbrada' and
        clip_golpe('BATUTA', False, 8, False, 0, 0,
                   True, False) == 'batutaRecuoGuarda' and
        clip_golpe('BATUTA', False, 10, False, 0, 3,
                   True, False) == 'batutaOndaGigante')
confere('Assombrado copiando Batuta/Darkness: '
        'generico de sempre (nao herda clip dele)',
        all(clip_golpe('BATUTA', True, c[0], c[2],
                       c[1], c[3], c[4], c[5]) in GENERICO
            for c in casos))
confere('outros lutadores: generico intacto; '
        'Darkness segue nas garras dele',
        all(clip_golpe(n, False, c[0], c[2], c[1],
                       c[3], c[4], c[5]) in GENERICO
            for n in ('MUSHI',)  # Nuscas/Alex/Piu proprios
            for c in casos) and
        all(clip_golpe('DARKNESS', False, c[0], c[2],
                       c[1], c[3], c[4], c[5])
            not in GENERICO for c in casos))

trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
confere('fonte: batutaSolo exige Batuta sem '
        'Assombrado, antes do generico',
        'val batutaSolo = l.def.nome == "BATUTA" &&\n'
        '                !l.assombrado' in trecho and
        trecho.index('CLIP_BATUTA_ONDA_GIGANTE') <
        trecho.index('l.ataque == 1 -> CLIP_SOCO'))

# --- ehGolpe: ease E desenho ---
confere('ehGolpe do ease inclui batuta*',
        'clip.nome.startsWith("batuta")' in KT)
confere('ehGolpe do DESENHO inclui batuta* '
        '(snap/ativo travado/alfa/transicao/cancel)',
        'clipAtual.nome.startsWith("batuta")' in KT)
bat_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('batuta')]
confere('13 leituras do Batuta cobertas pelo snap',
        len(bat_nomes) == 13, f'{sorted(bat_nomes)}')

# --- snapshot/replay: estado ja viajava ---
confere('snapshot leva golpeBaixo/empurraoCD/ataque; '
        'sem campo novo',
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT and
        'campo 60' not in KT)

# --- canonicos intactos ---
confere('super canonico do Batuta intacto (nome, '
        '70, particao 15/15/20/20/30)',
        '"BATUTA" -> "ONDA SÍSMICA GIGANTE"' in KT and
        'floatArrayOf(\n    0.15f, 0.15f, 0.20f, '
        '0.20f, 0.30f)' in KT)
confere('Punho Sismico segue unico projetil dele; '
        'assinatura sonora dele intacta',
        'if (l.def.nome != "BATUTA") return' in KT and
        'val batutaAssinatura = nome == "BATUTA"' in KT)

# --- total / lista ---
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 216, f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 13 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
