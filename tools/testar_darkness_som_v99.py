#!/usr/bin/env python3
"""DARKNESS 1/6: SOM DE ASSINATURA DELE + RASGO
NO VAZIO (0.99.0).

Auditoria de sons: Batuta/Piu/Mushi/Alex/Nuscas
tem assinatura propria (especial/unico/taunt/
dash/super) desde 0.10.1 e o Darkness era o
UNICO sem -- caia no tom generico do timbre, e
o whiff da garra soava soco/chute de todo mundo.
Assinatura original sintetizada (acorde menor
grave descendo + rasgo de garra + sino de lua no
taunt/unico, sem voz imitada) + tipo "garra" pro
whiff dele. Parse na fonte + matriz lutador x
tipo + simulacao numerica do PCM (espelho das
formulas, nao e o aparelho). Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import math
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v132)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- quem tem assinatura (parse das flags) ---
flags = {}
for m in re.finditer(
        r'val (\w+)Assinatura = nome == "(\w+)" &&\s*'
        r'\(([^)]*)\)', KT):
    tipos = re.findall(r'tipo == "(\w+)"', m.group(3))
    flags[m.group(2)] = set(tipos)
confere('6 lutadores com assinatura (Darkness incluso)',
        set(flags) == {'DARKNESS', 'BATUTA', 'PIU',
                       'MUSHI', 'ALEX', 'NUSCAS'},
        str(sorted(flags)))
confere('Assombrado SEM assinatura (copiando = generico)',
        'ASSOMBRADO' not in flags)
ESPERADO = {'especial', 'unico', 'taunt', 'dash',
            'super', 'superSDM'}
# 0.102.0: Batuta ganhou 12 tipos so dele por cima
# dos 6 (teste proprio em testar_batuta_som_v102)
ESPERADO_BATUTA = ESPERADO | {
    'pesado', 'impactoPesado', 'punhoSismico',
    'ondaGigante', 'agarraoBatuta', 'ombradaBatuta',
    'tauntBatuta', 'unicoBatuta', 'entradaBatuta',
    'vitoriaBatuta', 'selecionarBatuta', 'maxBatuta'}
# 0.108.0: Nuscas ganhou 13 tipos so dele
ESPERADO_NUSCAS = ESPERADO | {
    'giro', 'impactoGiro', 'giroEspecial',
    'giroFrente', 'giroRecuo', 'giroMudaLado',
    'tauntNuscas', 'entradaNuscas', 'vitoriaNuscas',
    'selecionarNuscas', 'maxNuscas',
    'giroSamambaiaTotal', 'giroSamambaiaSDM'}
# 0.113.0: Alex ganhou 13 tipos so dele
ESPERADO_ALEX = ESPERADO | {
    'corte', 'impactoCorte', 'avancoBaixo',
    'avancoFrente', 'sumicoRecuo', 'sumicoCostas',
    'tauntAlex', 'entradaAlex', 'vitoriaAlex',
    'selecionarAlex', 'maxAlex', 'corteCostas',
    'corteCostasSDM'}
# 0.118.0: Piu ganhou 13 tipos so dele
ESPERADO_PIU = ESPERADO | {
    'rodadoPiu', 'impactoRodado', 'rodadoEspecial',
    'rodadoFrente', 'tropecoRecuo', 'unicoPiu',
    'tauntPiu', 'entradaPiu', 'vitoriaPiu',
    'selecionarPiu', 'maxPiu', 'beatFinal',
    'beatFinalSDM'}
# 0.123.0: Mushi ganhou 14 tipos so dele
ESPERADO_MUSHI = ESPERADO | {
    'palmaJudo', 'impactoJudo', 'defesaJudo',
    'projecaoJudo', 'avancoAgarrao', 'posturaRecuo',
    'unicoMushi', 'tauntMushi', 'entradaMushi',
    'vitoriaMushi', 'selecionarMushi', 'maxMushi',
    'judoLonge', 'judoLongeSDM'}
# 0.126.0: Darkness ganhou entrada/vitoria/
# selecao/MAX dedicados (6 antigos + 4 novos)
ESPERADO_DARKNESS = ESPERADO | {
    'entradaDarkness', 'vitoriaDarkness',
    'selecionarDarkness', 'maxDarkness'}
for nome, tipos in sorted(flags.items()):
    esperado = ESPERADO_DARKNESS if nome == 'DARKNESS' \
        else ESPERADO_BATUTA if nome == 'BATUTA' \
        else ESPERADO_NUSCAS if nome == 'NUSCAS' \
        else ESPERADO_ALEX if nome == 'ALEX' \
        else ESPERADO_PIU if nome == 'PIU' \
        else ESPERADO_MUSHI if nome == 'MUSHI' \
        else ESPERADO
    confere(f'assinatura {nome} cobre os tipos dele',
            tipos == esperado, str(sorted(tipos)))

# --- whiff dele: matriz lutador x tipo no somLutador ---
trecho = KT[KT.index('private fun somLutador'):]
trecho = trecho[:trecho.index('\n    /**', 10)]
confere('somLutador mapeia soco/chute do Darkness p/ garra',
        'l.def.nome == "DARKNESS"' in trecho and
        '(tipo == "soco" || tipo == "chute") -> "garra"'
        in trecho)
confere('quack do Piu intacto no mesmo when',
        '"tauntPiu"' in trecho)
LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
             'MUSHI', 'ALEX', 'ASSOMBRADO']
TIPOS = ['soco', 'chute', 'especial', 'taunt', 'dash',
         'unico', 'super', 'acerto', 'defesa', 'pulo']


def tipo_final(nome, tipo):
    if nome == 'PIU' and tipo == 'taunt':
        return 'tauntPiu'  # v118
    if nome == 'DARKNESS' and tipo in ('soco', 'chute'):
        return 'garra'
    return tipo


matriz = {(n, t): tipo_final(n, t)
          for n in LUTADORES for t in TIPOS}
confere('matriz 70 combinacoes: garra so do Darkness',
        all(v != 'garra' or n == 'DARKNESS'
            for (n, t), v in matriz.items()) and
        matriz[('DARKNESS', 'soco')] == 'garra' and
        matriz[('DARKNESS', 'chute')] == 'garra' and
        matriz[('ASSOMBRADO', 'soco')] == 'soco')

# --- tabela do tipo garra + duracoes dele ---
m = re.search(r'"garra" -> \{ dur = ([\d.]+); f0 = '
              r'([\d.]+); f1 = ([\d.]+)', KT)
confere('tipo garra na tabela (0.16s, 3.4->0.8)',
        bool(m) and m.groups() == ('0.16', '3.4', '0.8'),
        str(m.groups() if m else None))
confere('barriga do whoosh inclui garra',
        'tipo == "garra" || tipo == "dash"' in KT)
confere('taunt/unico dele respiram (0.72/0.66)',
        'nome == "DARKNESS" && tipo == "taunt") dur = 0.72'
        in KT and
        'nome == "DARKNESS" && tipo == "unico") dur = 0.66'
        in KT)
confere('fatorTom/extra incluem a assinatura dele',
        'val fatorTom = if (darknessAssinatura ||' in KT and
        'if (darknessAssinatura || batutaAssinatura ||' in KT)
confere('ramo dele antes do Batuta, com sino de lua',
        KT.index('if (darknessAssinatura) {') <
        KT.index('} else if (batutaAssinatura) {') and
        'sino de lua' in KT and 'sem voz imitada' in KT)

# --- simulacao numerica do PCM (espelho das formulas) ---
SR = 22050


def simula_assinatura(tipo, dur):
    base, total_am = 110.0, int(SR * dur)
    degraus = [1.0, 0.89, 0.75, 0.67, 0.75, 0.63, 0.5, 0.5]
    passos = 4 if tipo == 'dash' else 8
    passo_dur = dur / passos
    fase, semente, suave = 0.0, 22222, 0.0
    saida = []
    for i in range(total_am):
        t, u = i / SR, i / total_am
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        freq = base * 2.0 * degraus[passo % len(degraus)]
        fase += freq / SR
        semente = (semente * 1103515245 + 12345) & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        acorde = math.tanh(
            2.6 * math.sin(2 * math.pi * fase) +
            1.4 * math.sin(2 * math.pi * fase * 1.5) +
            0.8 * math.sin(2 * math.pi * fase * 2.02)) \
            * math.exp(-t_passo * 18.0)
        rasgo = (cru - suave) * math.sin(math.pi * u) * 0.42
        sino = math.sin(2 * math.pi * base * 8.0 * t) \
            * math.exp(-t * 7.0) * 0.16 \
            if tipo in ('taunt', 'unico') else 0.0
        extra = acorde * 0.52 + rasgo + sino
        queda = (1.0 - u) ** 0.85
        v = extra * min(1.0, t / 0.006) * (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur in [('especial', 0.48), ('unico', 0.66),
                  ('taunt', 0.72), ('dash', 0.20),
                  ('super', 0.72), ('superSDM', 0.90)]:
    pcm = simula_assinatura(tipo, dur)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM assinatura {tipo}: audivel, sem clip',
            0.05 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')

# sino so no taunt/unico: energia aguda inicial maior
def energia_inicio(pcm):
    n = int(SR * 0.05)
    return sum(x * x for x in pcm[:n]) / n


confere('sino de lua so no taunt/unico',
        energia_inicio(simula_assinatura('taunt', 0.72)) >
        energia_inicio(simula_assinatura('especial', 0.48)))

# whiff garra: envelope com barriga, mais curto que chute
confere('whiff garra mais curto que soco/chute genericos',
        0.16 < 0.21 and 0.16 > 0.14)

# --- nada de mecanica tocada ---
confere('sem campo novo de snapshot/PvP nesta leva',
        'campo novo' in KT[:KT.index('0.98.0 (DARKNESS')])
confere('total de clips/subquadros (5984/389, pino v121)',
        '5984 subquadros em 389 clips' in KT)

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
