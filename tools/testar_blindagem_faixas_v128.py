#!/usr/bin/env python3
"""BLINDAGEM DAS FAIXAS QUE FICARAM PRA TRAS
(0.128.0). Auditoria pos-6/6: campos/bits novos
entraram e as validacoes antigas nao
acompanharam. (1) Esquiva do boneco gravado e
o bit 10 da sequencia (0.82.0, quadro ate
2047), mas o save so aceitava 0..1023:
sequencia com ESQUIVA sumia inteira ao reabrir
o app; boneco Reproduz sem sequencia tambem
voltava mentindo. (2) Campos 33/34/35 do
snapshot (primeiro golpe, sequencia do super,
esquiva) fora do validador inteiro: NaN neles
passava e envenenava timer/desenho do
convidado/replay. (3) Cabecalho de replay:
time sem teto, pontos sem faixa, rotulo sem
corte na carga. (4) COMANDOS: cache das
paginas nunca invalidava (remapear controle
mostrava botao velho) e cabecalhos de secao
por indice fixo 25/35 deslocados pelas linhas
novas. Parse na fonte + prova no backup +
simulacao. Sem Java/Kotlin local: nao e o APK.
"""
import math
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v128-blindagem-'
         'faixas.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- bug 1: sequencia com esquiva sumia no save ---
NOMES = ['soco', 'chute', 'especial', 'taunt',
         'empurrao', 'max', 'evasao']
confere('nomes da sequencia na fonte, evasao por ultimo',
        '"empurrao", "max",\n            "evasao")' in KT)
quadro_max = 0b1111 | sum(1 << (4 + i)
                           for i in range(len(NOMES)))
confere('quadro maximo da sequencia e 2047',
        quadro_max == 2047, str(quadro_max))
confere('esquiva sozinha ja e 1024 (bit 10)',
        (1 << (4 + NOMES.index('evasao'))) == 1024)
confere('bug1 backup: save so aceitava 0..1023',
        'it in 0..1023 })' in ANTES)
confere('bug1 corrigido: save aceita 0..2047',
        'it in 0..2047 })' in KT and
        'it in 0..1023' not in KT)


def validar_seq(texto, teto):
    vals = [int(x) if x.strip().lstrip('-').isdigit()
            else None for x in texto.split(',')]
    if len(vals) > 900 or any(
            v is None or not 0 <= v <= teto
            for v in vals):
        return []
    return vals


seq_esquiva = '0,17,1024,1033,2047,0,512'
confere('simulacao: regra velha descartava tudo',
        validar_seq(seq_esquiva, 1023) == [])
confere('simulacao: regra nova guarda a sequencia',
        validar_seq(seq_esquiva, 2047) ==
        [0, 17, 1024, 1033, 2047, 0, 512])
confere('simulacao: sequencia antiga segue valida',
        validar_seq('17,0,1023,9', 2047) ==
        [17, 0, 1023, 9])
confere('simulacao: lixo segue descartado',
        validar_seq('0,2048,0', 2047) == [] and
        validar_seq('0,-1,0', 2047) == [])
confere('bug1b backup: Reproduz vazio nao voltava',
        'if (bonecoTreino == 7) bonecoTreino =' in ANTES
        and '(bonecoTreino == 8 &&' not in ANTES)
confere('bug1b corrigido: Reproduz sem seq = Parado',
        '(bonecoTreino == 8 &&' in KT and
        'sequenciaTreino.isEmpty()))' in KT)

# --- bug 2: campos 33/34/35 fora do validador ---
confere('bug2 backup: validador parava no campo 32',
        'for (i in 31..32)' in ANTES and
        'for (i in 33..35)' not in ANTES)
confere('bug2 corrigido: campos 33..35 validados',
        'for (i in 33..35)' in KT and
        'real(parte, -1f, 1000f)' in KT)


def real_ok(txt):
    try:
        v = float(txt)
    except ValueError:
        return False
    return math.isfinite(v) and -1 <= v <= 1000


confere('simulacao: NaN/Infinity barrados',
        not real_ok('NaN') and
        not real_ok('Infinity') and
        not real_ok('-Infinity'))
confere('simulacao: valores legitimos passam',
        all(real_ok(x) for x in
            ['0', '1.1', '0', '1', '5', '0.45',
             '0.45', '1', '0', '-1', '0.9', '0']))
confere('snapshot segue sem campo novo (35 ultimo)',
        'campo 35' in KT and 'campo 36' not in KT)

# --- bug 3: cabecalho de replay sem tetos ---
confere('bug3 backup: time do replay sem teto',
        '.take(replayFormatoSalvo)' not in ANTES and
        'replayPontosSalvos = cab[6]' in ANTES and
        'replayRotuloSalvo = cab[9]\n' in ANTES)
confere('bug3 corrigido: time no formato, pontos na faixa',
        '.take(replayFormatoSalvo)' in KT and
        '.coerceIn(0, 99_999_999)' in KT)
confere('bug3 corrigido: rotulo cortado igual ao resumo',
        'normalizarNomeSombra(cab[9].take(80))' in KT)


def time_replay(csv, formato):
    vals = []
    for x in csv.split(','):
        try:
            vals.append(max(0, min(6, int(x))))
        except ValueError:
            pass
    return vals[:formato] or [0]


confere('simulacao: time corrompido gigante corta no formato',
        time_replay(','.join(['1'] * 4000), 3) ==
        [1, 1, 1] and
        time_replay('0,2', 2) == [0, 2] and
        time_replay('lixo', 1) == [0])

# --- bug 4: comandos cache + cabecalho por indice ---
confere('bug4 backup: cache nunca invalidava',
        'paginasComandosCache?.let { return it }'
        in ANTES and
        'paginasComandosCacheLinhas' not in ANTES)
confere('bug4 corrigido: cache pela lista de linhas',
        'if (paginasComandosCacheLinhas == linhas)'
        in KT and
        'paginasComandosCacheLinhas = linhas' in KT)
confere('bug4 backup: cabecalho por indice 25/35',
        'val cabecalho = i == 25 || i == 35' in ANTES)
confere('bug4 corrigido: cabecalho pelo texto',
        'linhaTxt.startsWith("FRENTE+ESPECIAL")'
        in KT and
        'linhaTxt.startsWith("CIMA + ESPECIAL")'
        in KT)
# linhas reais dos COMANDOS: indices velhos caiam
# no MODO MAX (25) e no PIU (35), nao nas secoes
trecho = KT.split('private fun desenharComandos', 1)[1]
trecho = trecho.split('val linhas = listOf(', 1)[1]
trecho = trecho.split('val paginas =', 1)[0]
# linhas de verdade: comecam a linha (aspas apos
# indentacao), fora as concatenacoes do meio
linhas = re.findall(r'^\s+"([^"]{12,})"', trecho, re.M)
confere('linhas dos comandos lidas da fonte',
        len(linhas) >= 55, f'{len(linhas)} linhas')
confere('indice velho 25 era MODO MAX, 35 era PIU',
        linhas[25].startswith('MODO MAX') and
        linhas[35].startswith('PIU'),
        linhas[25][:24] + ' / ' + linhas[35][:24])
cab = [i for i, l in enumerate(linhas)
       if l.startswith('FRENTE+ESPECIAL') or
       l.startswith('CIMA + ESPECIAL')]
confere('secoes reais sao FRENTE e CIMA + ESPECIAL',
        len(cab) == 2 and cab != [25, 35], str(cab))
lut = [l for l in linhas if any(
    l.startswith(p) for p in
    ('DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
     'MUSHI', 'ALEX'))]
confere('linhas dos seis lutadores em roxo',
        len(lut) >= 10, f'{len(lut)} linhas')

# --- intocaveis ---
confere('super canonico 70 intacto',
        'energia >= 70f' in KT)
confere('5984 subquadros/389 clips citados',
        '5984 subquadros em 389 clips' in KT)
confere('Darkness so garra / sem raposa no novo',
        'bola roxa' in KT)
for nome in ('497', '498', '499'):
    confere(f'render-espelho {nome} guardado existe',
            any((RAIZ / 'renders').glob(f'{nome}-*.png')))

print(f'\n{total - len(falhas)}/{total} verdes')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
