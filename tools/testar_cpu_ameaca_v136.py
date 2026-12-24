#!/usr/bin/env python3
"""CPU LE A AMEACA (0.136.0, paridade R36S
v2.11.0). Antes a CPU nao lia a barra do
oponente: com SUPER pronto (70), MAX ativo
(+15%) ou SDM a vista (70 + vida <=1/4, +35%)
ela sorteava o neutro igual -- corria/pulava
pra dentro do super e cruzava por cima de
quem tinha a resposta mais forte do jogo.
Agora cpuAmeaca 1/2 (tonto/guarda quebrada/
caido/morto = 0, castigo manda; chip fecha
igual; pressao conectada nao solta), leitura
30/55/80% (ameaca 1 x0,65) sobre o plano
final depois de kits/canto e antes do relogio
(desespero forca o risco), cruzado 40%,
defesa/anti-aereo um fio mais certos, CD e
super proprio descontam fora do castigo, MAX
proprio sobe, plano interrompido ao entrar/
subir a ameaca. Parse + prova no backup +
simulacao antes/depois. Sem Java/Kotlin
local: nao e o APK."""
import pathlib
import random
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v136-cpu-ameaca'
         '.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def corpo(fonte, inicio, fim):
    return fonte.split(inicio, 1)[1].split(fim, 1)[0]


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142) (pino v140) (pino v139) (pino v137)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- bugs provados no backup ---
confere('bug backup: 0.135.0 sem leitura ameaca',
        'VERSAO_JOGO = "0.135.0"' in ANTES and
        'cpuAmeaca' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano cego pra barra dele',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes and
        'j1.energia' not in decisao_antes and
        'j1.maxT' not in decisao_antes)
confere('limiares reais: super 70, SDM vida/4',
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in KT and 'j2.energia >= 70f' in KT)

# --- implementacao ---
helper = corpo(KT, 'private fun cpuAmeaca(alvo',
               'private fun tipoCastigo')
for trecho in ['alvo.vida <= 0f || alvo.caido',
               'alvo.tonturaT > 0f',
               'alvo.guardaQuebradaT > 0f) return 0',
               'val superPronto = alvo.energia >= 70f',
               'cpuMaxOponenteNivel(alvo))',  # pino v148: soma relogio MAX
               'alvo.vida * 4f <= alvo.vidaMaxAtual() -> 2',
               'superPronto -> 1',
               'if (ameaca == 0) return acao',
               'alvo.hitstun > 0f',
               'alvo.blockstun > 0f) return acao',
               'if (cpuRelogioFechamento(alvo)) return acao',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               'if (ameaca == 1) chance *= 0.65f',
               'acao in listOf(2, 3, 4, 7, 9, 12) -> 5',
               'acao == 6 || acao == 11 -> 5',
               'if (dist > 320f) 1 else 5',
               'if (castigo) return 0f',
               'return -0.05f * cpuAmeaca(alvo) *',
               '0.05f * responde *',  # pino v148: so janela cheia
               'cpuCantoEscala(dif)']:
    confere(f'helper tem {trecho}', trecho in helper)

cpu = corpo(KT, 'private fun entradaCpu(dt: Float)',
            'private fun nomeSuper')
attract = corpo(KT, 'private fun entradaCpuAttract',
                '// ---- recordes')
confere('CPU da luta ajusta plano pela ameaca',
        'cpuAcao = cpuAmeacaAjustaPlano(cpuAcao,' in cpu)
confere('attract espelha leitura da ameaca',
        'attractCpuAcao = cpuAmeacaAjustaPlano('
        in attract)
confere('canto -> ameaca -> relogio no plano final',
        cpu.index('cpuCantoAjustaPlano(cpuAcao,') <
        cpu.index('cpuAmeacaAjustaPlano(cpuAcao,') <
        cpu.index('cpuRelogioAjustaPlano(cpuAcao,'))
confere('plano interrompido ao entrar/mudar ameaca (pino v148)',
        'ameacaCpu != cpuAmeacaAtual' in cpu and
        'ameacaAttract != attractAmeacaAtual'
        in attract)
confere('resets da ameaca no comecarRound',
        'cpuAmeacaAtual = 0' in KT and
        'attractAmeacaAtual = 0' in KT)
confere('super desconta + CD desconta (luta e demo)',
        'cpuAmeacaDeltaSuper(' in cpu and
        'cpuAmeacaDeltaSuper(' in attract and
        'chanceCd *= 1f - 0.20f * cpuAmeaca(j1)' in cpu
        and 'cpuAmeaca(j2)' in attract)
confere('MAX proprio sobe com a ameaca',
        'cpuAmeacaDeltaMax(outro,' in KT and
        'min(0.65f, max(0.03f,' in KT)
confere('cruzado cai pra 40% com ameaca',
        'chanceCruzadoFinal' in cpu and
        'chanceCruzadoRelogio * 0.4f' in cpu)
confere('defesa/anti-aereo um fio com ameaca',
        cpu.count('0.05f * cpuAmeaca(j1)') >= 2)
confere('COMANDOS ensina a ameaca em pt-BR',
        'AMEAÇA NA BARRA: a CPU lê o seu SUPER pronto'
        in KT)
confere('sem campo novo de protocolo',
        'cpuAmeaca' not in corpo(
            KT, 'fun montarSnapshot',
            'fun aplicarSnapshot')
        if 'fun montarSnapshot' in KT else True)


def quadros(fonte):
    return re.findall(
        r'QuadroAnim\("[a-z0-9_]+", [^)]*\)', fonte)


# pino v143: folhas D Batuta (156) + Nuscas (236)
# quadros (pose/escY); o resto identico
_qa, _qb = quadros(ANTES), quadros(KT)
_dif = sum(1 for a, b in zip(_qa, _qb) if a != b)
confere('QuadroAnim identicos ao backup fora do '
        'folhas D/C/E + corpo v150 (2634, pino v150)',
        len(_qa) == len(_qb) and _dif == 2634,
        f'({len(_qb)} quadros, {_dif} do Batuta D)')
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)

# --- espelho do nivel de ameaca ---
def ameaca(energia, max_t, frac_vida, tonto=False,
           guarda_quebrada=False, caido=False):
    if frac_vida <= 0 or caido or tonto or \
            guarda_quebrada:
        return 0
    super_pronto = energia >= 70
    if max_t > 0:
        return 2
    if super_pronto and frac_vida <= 0.25:
        return 2
    if super_pronto:
        return 1
    return 0


confere('sem barra = sem ameaca',
        ameaca(69, 0, 0.9) == 0 and
        ameaca(0, 0, 0.1) == 0)
confere('super pronto = 1, MAX/SDM = 2',
        ameaca(70, 0, 0.9) == 1 and
        ameaca(20, 5, 0.9) == 2 and
        ameaca(70, 0, 0.25) == 2 and
        ameaca(70, 0, 0.26) == 1)
confere('castigo/oki apaga a ameaca',
        ameaca(100, 5, 0.2, tonto=True) == 0 and
        ameaca(100, 5, 0.2, guarda_quebrada=True) == 0
        and ameaca(100, 5, 0.2, caido=True) == 0)

# --- simulacao antes/depois (espelho das listas) ---
def plano_antes(dif, dist, rng):
    if dist > 320:
        return rng.choice([1, 1, 8, 4] if dif == 0
                          else [8, 8, 11, 11, 1, 4, 9])
    if dist > 200:
        return rng.choice([1, 8, 9, 6] if dif == 0
                          else [8, 11, 11, 8, 9, 6])
    if dist > 130:
        return rng.choice([1, 8, 2, 3, 4, 9, 9, 6])
    return rng.choice([2, 2, 3, 5, 0, 6, 7, 10, 10, 9])


def ajusta(acao, nivel, dist, dif, rng,
           pressao=False, chip=False):
    if nivel == 0 or pressao or chip:
        return acao
    chance = [0.30, 0.55, 0.80][dif]
    if nivel == 1:
        chance *= 0.65
    if rng.random() >= chance:
        return acao
    if acao in (2, 3, 4, 7, 9, 12):
        return 5
    if acao in (6, 11):
        return 5
    if acao == 8:
        return 1 if dist > 320 else 5
    return acao


for dif, rotulo in enumerate(['facil', 'normal',
                              'dificil']):
    # de perto contra ameaca 2: expor = atacar/
    # pular/correr pra dentro (2,3,4,6,7,8,9,11,12)
    antes = [plano_antes(dif, 120, random.Random(s))
             for s in range(400)]
    a = sum(x in (2, 3, 4, 6, 7, 8, 9, 11, 12)
            for x in antes)
    for nivel in (1, 2):
        depois = [ajusta(plano_antes(dif, 120,
                                     random.Random(s)),
                         nivel, 120, dif,
                         random.Random(10000 * nivel + s))
                  for s in range(400)]
        d = sum(x in (2, 3, 4, 6, 7, 8, 9, 11, 12)
                for x in depois)
        confere(f'{rotulo} ameaca {nivel} expoe menos',
                d < a, f'({a} -> {d}/400)')
        confere(f'{rotulo} ameaca {nivel} nao e sempre',
                d > 0, f'({d}/400 restam)')
    # pressao conectada / chip: plano identico
    for kw in ({'pressao': True}, {'chip': True}):
        igual = [ajusta(plano_antes(dif, 120,
                                    random.Random(s)),
                        2, 120, dif,
                        random.Random(30000 + s), **kw)
                 for s in range(50)]
        confere(f'{rotulo} {list(kw)[0]} nao solta',
                igual == antes[:50])
    # sem ameaca: plano identico
    neutro = [ajusta(plano_antes(dif, 120,
                                 random.Random(s)),
                     0, 120, dif,
                     random.Random(40000 + s))
              for s in range(50)]
    confere(f'{rotulo} sem ameaca nao muda o plano',
            neutro == antes[:50])
    # de longe contra ameaca 2: avancar correndo/
    # pulando (8,11) cai; andar (1) segue fechando
    antes_l = [plano_antes(dif, 400, random.Random(s))
               for s in range(400)]
    depois_l = [ajusta(plano_antes(dif, 400,
                                   random.Random(s)),
                       2, 400, dif,
                       random.Random(50000 + s))
                for s in range(400)]
    al = sum(x in (8, 11) for x in antes_l)
    dl = sum(x in (8, 11) for x in depois_l)
    confere(f'{rotulo} ameaca longe corre/pula menos',
            dl < al, f'({al} -> {dl}/400)')

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
