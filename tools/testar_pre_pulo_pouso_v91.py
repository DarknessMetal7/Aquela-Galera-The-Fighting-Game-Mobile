#!/usr/bin/env python3
"""CLIPS DO PRE-PULO E DO POUSO (0.91.0).

Era a lacuna do pulo: pre-pulo reusava a fatia
0..9 do CLIP_AGACHAR (teleporte da guarda pra
pose agachada) e o pouso reusava a fatia 8..14
so parado -- andando/correndo/defendendo/
agachado trocava seco. CLIP_PRE_PULO 5
subquadros (teto dos 4,2 ticks do Batuta,
progresso pelo prePulo) e pouso em 4 variantes
de 11 (teto dos 10,8 ticks), saida pelo estado
real, duracao capturada no desenho (soltar a
frente nao volta o clip). Caixa por tick
identica (dx=0; fatia antiga no pre-pulo/pouso
parado, quadro real debaixo nas outras saidas).
PvP/replay sem campo novo. Parse na fonte +
simulacoes espelho + asserts de ligacao/
intocaveis. Sem Java/Kotlin local: nao e o APK,
nao prova o aparelho.
"""
import pathlib
import re
from fractions import Fraction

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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132) (pino atualizado)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    quadros = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            KT[ini:fim], re.S):
        args = q.group(3)

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        quadros.append({
            'pose': q.group(1), 'ticks': int(q.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hit': 'hit =' in args})
    return quadros


pre = parse_clip('PRE_PULO')
pousos = {n: parse_clip('POUSO' + s) for n, s in
          (('pouso', ''), ('pousoCorrida', '_CORRIDA'),
           ('pousoAndar', '_ANDAR'),
           ('pousoAgachado', '_AGACHADO'))}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle2': 1.0, 'idle3': 1.0, 'andar': 1.0,
         'andar2': 1.0, 'andar3': 1.0, 'correr': 0.959,
         'correr2': 0.964, 'correr3': 0.966, 'agachar': 0.875,
         'agachar2': 0.914, 'pular': 0.939, 'pular2': 0.986}

# ---------- os clips ----------
confere('prePulo: 5 subquadros/5 ticks, sem loop, em CLIPS_ANIM',
        len(pre) == 5 and sum(q['ticks'] for q in pre) == 5 and
        all(q['ticks'] == 1 for q in pre) and
        'CLIP_PRE_PULO, CLIP_POUSO, CLIP_POUSO_CORRIDA,' in KT and
        'CLIP_POUSO_ANDAR, CLIP_POUSO_AGACHADO,' in KT)
for nome, clip in pousos.items():
    confere(f'{nome}: 11 subquadros/11 ticks, sem loop',
            len(clip) == 11 and
            sum(q['ticks'] for q in clip) == 11 and
            all(q['ticks'] == 1 for q in clip))
for nome, clip in [('prePulo', pre)] + list(pousos.items()):
    confere(f'{nome}: dx=0, sem hitbox, esc sem esticar rosto',
            all(q['dx'] == 0 and not q['hit'] and
                q['escY'] <= 1.03 and q['escX'] <= 1.0
                for q in clip))
confere('prePulo: guarda inclinando -> dobra -> fundo',
        [q['pose'] for q in pre] ==
        ['idle3', 'pular3', 'pular3', 'pular3', 'pular3'] and  # v150
        pre[-1]['rot'] == 3.5)
for nome, clip in pousos.items():
    esperado = (['pular4', 'pular5', 'pular5', 'pular5',
                 'agachar'] if nome == 'pousoAgachado'
                else ['pular4', 'pular5', 'pular5',
                      'pular5', 'pular5'])
    confere(f'{nome}: entrada comum aerea -> compressao',
            [q['pose'] for q in clip[:5]] == esperado)
confere('saidas: guarda/passada/passo/agachado fundo',
        pousos['pouso'][-1]['pose'] == 'idle2' and
        pousos['pousoCorrida'][-1]['pose'] == 'andar5' and  # v150
        pousos['pousoAndar'][-1]['pose'] == 'andar4' and  # v150
        pousos['pousoAgachado'][-1]['pose'] == 'agachar')
for nome, clip in [('prePulo', pre)] + list(pousos.items()):
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto maior que 0,15',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.15
                for i in range(len(clip) - 1)),
            f'alturas={[round(a, 3) for a in alturas]}')
# entrada comum identica (indices 0-5); a saida
# diverge de proposito e a variante e capturada
# no comeco, entao trocar de estado no meio nao
# troca a saida com salto de altura
perfis = [[FATOR[q['pose']] * q['escY'] for q in c]
          for c in pousos.values()]
confere('variantes: entrada comum identica nos indices 0-3',  # v150
        all(max(p[i] for p in perfis) -
            min(p[i] for p in perfis) == 0
            for i in range(4)))
confere('nenhuma pose de golpe/especial nos cinco',
        all(q['pose'] not in ('especial', 'especial2', 'soco',
                              'chute', 'taunt', 'cair', 'cair2',
                              'bloquear', 'bloquear2')
            for c in [pre] + list(pousos.values()) for q in c))
# prePulo de cada estilo cabe nos 5 subquadros
tempos = [float(x) for x in re.findall(
    r'MovimentoPers\([\d.]+f, [\d.]+f, \d+f, \d+f, \d+f, '
    r'\d+f, [\d.]+f, [\d.]+f, [\d.]+f, ([\d.]+)f,', KT)]
confere('prePulo dos 6 estilos: teto 0,070s = 4,2 ticks',
        len(tempos) == 6 and max(tempos) == 0.070 and
        min(tempos) >= 0.040, f'tempos={tempos}')
confere('pouso mais longo 0,10+1,15*0,07 = 10,8 ticks <= 11',
        abs((0.10 + 1.15 * 0.07) * 60 - 10.83) < 0.01 and
        'l.pousoForca = (-vyAntes' in KT and
        '.coerceIn(0.35f, 1.15f)' in KT)

# ---------- linhas do tempo simuladas ----------
for nome, ticks, n in (('prePulo Batuta 0,070s',
                        Fraction(70, 1000), 5),
                       ('prePulo Alex 0,040s',
                        Fraction(40, 1000), 5),
                       ('pouso forte 0,1805s',
                        Fraction(1805, 10000), 11),
                       ('pouso retomando corrida 0,07s',
                        Fraction(7, 100), 11)):
    T, vistos = ticks, []
    while T > 0:
        prog = min(Fraction(999, 1000),
                   max(Fraction(0), 1 - T / ticks))
        vistos.append(int(prog * n))
        T -= Fraction(1, 60)
    confere(f'linha do tempo {nome}: comeca 0, anda ate o fim',
            vistos[0] == 0 and vistos[-1] >= n - 2 and
            vistos == sorted(vistos), f'vistos={vistos}')
# captura da duracao: soltar a frente no meio nao
# volta o clip (espelho da conta da selecao)
dur_cap, pouso_t, prog_ant = 0.07, 0.07, -1.0
ok_cap = True
for correndo in (True, True, False, False, False):
    dur_der = 0.07 if correndo else 0.10 + 1.0 * 0.07
    dur = dur_cap if dur_cap >= pouso_t else dur_der
    prog = 1 - pouso_t / dur
    ok_cap = ok_cap and prog >= prog_ant
    prog_ant, pouso_t = prog, pouso_t - 1 / 60
confere('captura: soltar a frente nao volta o progresso',
        ok_cap)

# ---------- pre-passe da captura ----------
des = KT.split('private fun desenharSprite')[1]
confere('pre-passe captura duracao antes de selecionar o quadro',
        des.index('pre-passe do POUSO') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animPousoDur = max(durNova, l.pousoT)' in des and
        'if (l.correndo) 0.07f' in des)
confere('captura limpa ao acabar e no salto',
        des.count('l.animPousoDur = 0f') >= 2 and
        des.count('l.animPousoTipo = 0') >= 2)
confere('tipo da saida capturado junto com a duracao',
        'l.animPousoTipo = when {' in des and
        'l.agachado -> 4' in des and
        'l.correndo -> 2' in des)

# ---------- selecao e cancelamentos ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('pre-pulo/pouso depois de golpe/hit/block, antes da defesa',
        sel.index('l.ataque in 1..8') < sel.index('CLIP_PRE_PULO') and
        sel.index('l.hitstun > 0f') < sel.index('CLIP_PRE_PULO') and
        sel.index('l.bloqueioT > 0f') < sel.index('CLIP_PRE_PULO') and
        sel.index('CLIP_POUSO_AGACHADO') <
        sel.index('indiceLoopFrac(clipDef, ritmo * 0.7f)'))
confere('pouso em toda saida, variante pelo estado real',
        'l.pousoT > 0.01f && l.noChao() &&' in sel and
        'l.dashT <= 0f' in sel and
        'when (l.animPousoTipo)' in sel and
        'CLIP_POUSO_AGACHADO_DARKNESS' in sel and
        'CLIP_POUSO_CORRIDA_DARKNESS' in sel and
        'l.andando != 0 && !l.defendendo' in sel and
        '!l.correndo && l.andando == 0' not in sel)
confere('progresso: prePulo do estilo e duracao capturada',
        'movimentoPers(l.def).prePulo' in sel and
        'l.animPousoDur >= l.pousoT' in sel and
        '0.10f + l.pousoForca * 0.07f' in sel)
confere('fatia antiga do agachar saiu da selecao',
        'AGACHAR_FUNDO + 2,\n                1f - (l.puloPreT' not in sel)

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('prePulo: hurtbox da fatia antiga 0..9 do agachar',
        '"prePulo", "prePuloDarkness", "prePuloBatuta", "prePuloNuscas", "prePuloAlex", "prePuloPiu", "prePuloMushi" -> {' in hurt and
        'AGACHAR_FUNDO + 2' in hurt)
confere('pouso parado: fatia antiga 8..fim, duracao antiga',
        '"pouso", "pousoDarkness", "pousoBatuta", "pousoNuscas", "pousoAlex", "pousoPiu", "pousoMushi", "pousoCorrida", "pousoCorridaDarkness", "pousoCorridaBatuta", "pousoCorridaNuscas", "pousoCorridaAlex", "pousoCorridaPiu", "pousoCorridaMushi", "pousoAndar", "pousoAndarDarkness", "pousoAndarBatuta", "pousoAndarNuscas", "pousoAndarAlex", "pousoAndarPiu", "pousoAndarMushi",' in hurt and
        '!l.defendendo && !l.agachado' in hurt and
        'AGACHAR_FUNDO,' in hurt)
confere('outras saidas: quadro real debaixo (hurt + dx)',
        'l.defendendo -> (if (l.agachado)' in hurt and
        'l.correndo -> CLIP_CORRER.quadros[' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'pouso' not in push and 'prePulo' not in push and
        'quadroAtual' not in push)
confere('fisica intacta: pouso/pre-pulo mecanicos iguais',
        'l.pousoT = if (retomaCorrida) 0.07f' in KT and
        'l.puloPreT = movimentoPers(l.def).prePulo' in KT and
        'animPousoDur' not in KT.split('private fun fisica')[1]
            .split('private fun aplicarDano')[0])

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpMontarSnapshot')[1] \
         .split('private fun pvpSonsDoSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animPousoDur' not in snap and 'animPousoTipo' not in snap and 'prePulo' not in snap and
        'l.puloPreT = f(29)' in KT and 'l.pousoT = f(31)' in KT)
confere('ease: pre-pulo ease-in, pouso sem hold ease-out',
        'clip.nome == "prePuloDarkness" || clip.nome == "prePuloBatuta" || clip.nome == "prePuloNuscas" || clip.nome == "prePuloAlex" || clip.nome == "prePuloPiu" || clip.nome == "prePuloMushi" -> u * u' in KT and
        'clip.nome == "pousoAgachadoDarkness" || clip.nome == "pousoAgachadoBatuta" || clip.nome == "pousoAgachadoNuscas" || clip.nome == "pousoAgachadoAlex" || clip.nome == "pousoAgachadoPiu" || clip.nome == "pousoAgachadoMushi" -> 0f' in KT and
        'clip.nome == "pousoCorrida" ||' in KT)
confere('alfa vizinha e transicao cobrem os cinco',
        'clipAtual.nome == "prePulo" ||' in KT and
        'clipAtual.nome == "pousoAgachado" ||' in KT and
        '"prePulo", "prePuloDarkness", "prePuloBatuta", "prePuloNuscas", "prePuloAlex", "prePuloPiu", "prePuloMushi", "pouso", "pousoDarkness", "pousoBatuta", "pousoNuscas", "pousoAlex", "pousoPiu", "pousoMushi", "pousoCorrida", "pousoCorridaDarkness", "pousoCorridaBatuta", "pousoCorridaNuscas", "pousoCorridaAlex", "pousoCorridaPiu", "pousoCorridaMushi",' in
        KT.split('val reacao = setOf')[1][:6000])  # v101

# ---------- geral ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S) is not None)
confere('sem raposa/bola roxa nos clips novos',
        all('raposa' not in q['pose']
            for c in [pre] + list(pousos.values()) for q in c))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
