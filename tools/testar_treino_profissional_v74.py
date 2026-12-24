#!/usr/bin/env python3
"""TREINO PROFISSIONAL + DEFESA POR ALTURA
(Mobile 0.74.0, paridade 3DS 0.65.0).

Simulacao espelhada da regra altura x postura
(0 medio, 1 baixo, 2 alto, 3 agarrao) + boneco
(Parado/Defende tudo/CPU/Defende baixo/Defende
em pe/Agachado/Pula), historico de comandos,
dano do combo com a escala de sempre e asserts
na fonte. Frame data/dano/caixas/PvP/snapshot/
replay/Desafios intactos.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# ---------- versao ----------
confere('versao 0.74.0 code 133',
        'versionCode = 133' in GRADLE
        and 'versionName = "0.74.0"' in GRADLE
        and 'VERSAO_JOGO = "0.74.0"' in KT)
confere('README 0.74.0 no topo',
        '**0.74.0 (TREINO PROFISSIONAL' in README)

# ---------- simulacao: altura x postura ----------
# altura: 0 medio, 1 baixo, 2 alto, 3 agarrao
def defende(altura, agachado):
    return altura != 3 and (
        altura == 0 or (altura == 1) == agachado)

confere('medio defende em pe e agachado',
        defende(0, False) and defende(0, True))
confere('baixo so agachado',
        defende(1, True) and not defende(1, False))
confere('alto so em pe',
        defende(2, False) and not defende(2, True))
confere('agarrao fura os dois',
        not defende(3, False) and not defende(3, True))

# Defende tudo: postura acompanha a altura
for altura in range(4):
    postura = altura == 1
    confere(f'defende-tudo altura {altura}',
            defende(altura, postura) == (altura != 3))
# mixup baixo->alto->baixo em blockstun
postura = False
seq = []
for altura in [1, 2, 1, 0, 2, 1]:
    if altura == 1:
        postura = True
    elif altura == 2:
        postura = False
    seq.append(defende(altura, postura))
confere('mixup defendido pelo Defende tudo',
        seq == [True] * 6)
# Defende baixo perde pro alto; em pe perde pro baixo
confere('defende-baixo matriz',
        [defende(a, True) for a in range(4)]
        == [True, True, False, False])
confere('defende-em-pe matriz',
        [defende(a, False) for a in range(4)]
        == [True, False, True, False])
# CPU mantem a postura da decisao no blockstun:
# defendeu baixo, alto seguinte entra (mixup vale)
confere('mixup entra na CPU (postura travada)',
        defende(1, True) and not defende(2, True))

# ---------- simulacao: altura por golpe ----------
def altura(tipo, baixo=False, aereo=False,
           agarrao=False, nome=''):
    if agarrao:
        return 3
    if baixo:
        return 1
    if tipo == 2:
        return 2
    if tipo == 1 and aereo:
        return 2
    if tipo == 7 and nome == 'NUSCAS':
        return 2
    return 0

casos = [
    ('soco em pe medio', altura(1), 0),
    ('garra em pe medio', altura(1, nome='DARKNESS'), 0),
    ('baixo+soco baixo', altura(1, baixo=True), 1),
    ('rasteira baixo', altura(2, baixo=True), 1),
    ('chute em pe alto', altura(2), 2),
    ('soco aereo alto', altura(1, aereo=True), 2),
    ('chute aereo alto', altura(2, aereo=True), 2),
    ('empurrao CD alto', altura(2), 2),
    ('especial medio', altura(3), 0),
    ('forte medio', altura(5), 0),
    ('avanco baixo Alex', altura(3, baixo=True,
                                 nome='ALEX'), 1),
    ('frente Nuscas alto', altura(7, nome='NUSCAS'), 2),
    ('frente outros medio', altura(7, nome='PIU'), 0),
    ('tras medio', altura(8), 0),
    ('super medio', altura(10), 0),
    ('agarrao fura', altura(3, agarrao=True), 3),
    ('super Mushi agarrao', altura(10, agarrao=True), 3),
]
for nome, obtido, esperado in casos:
    confere(nome, obtido == esperado)

# ---------- simulacao: historico ----------
def seta(frente, tras, cima, baixo):
    if baixo and frente:
        return '↘'
    if baixo and tras:
        return '↙'
    if baixo:
        return '↓'
    if cima and frente:
        return '↗'
    if cima and tras:
        return '↖'
    if cima:
        return '↑'
    if frente:
        return '→'
    if tras:
        return '←'
    return '·'

confere('setas do historico',
        [seta(1, 0, 0, 0), seta(1, 0, 0, 1),
         seta(0, 1, 0, 0), seta(0, 0, 1, 0),
         seta(0, 1, 0, 1), seta(0, 0, 0, 0)]
        == ['→', '↘', '←', '↑', '↙', '·'])
hist = []
for i in range(12):
    hist.append(f'entrada{i}')
    while len(hist) > 8:
        hist.pop(0)
confere('historico guarda so 8',
        hist == [f'entrada{i}' for i in range(4, 12)])

# ---------- simulacao: dano do combo ----------
# escala de sempre 100/90/80/68/56/45%
def dano_combo(danos):
    escala = [1.0, 0.90, 0.80, 0.68, 0.56]
    return sum(d * (escala[i] if i < len(escala)
                    else 0.45)
               for i, d in enumerate(danos))

confere('combo 3 acertos soma escalado',
        abs(dano_combo([6, 7, 9])
            - (6 + 6.3 + 7.2)) < 1e-9)
confere('combo longo piso 45%',
        abs(dano_combo([10] * 8)
            - (10 + 9 + 8 + 6.8 + 5.6
               + 4.5 * 3)) < 1e-9)
# guarda do boneco drena ate 1 sem quebrar
guarda = 100.0
for _ in range(30):
    guarda = max(1.0, guarda - 22.0)
confere('guarda do boneco piso 1', guarda == 1.0)

# ---------- asserts na fonte ----------
for nome in ['Defende tudo', 'Defende baixo',
             'Defende em pé', 'Agachado', 'Pula',
             'Parado', 'CPU']:
    confere(f'boneco {nome}', f'"{nome}"' in KT)
confere('valores antigos 0/1/2 mantidos',
        'bonecoTreino in listOf(1, 3, 4)' in KT
        and '(bonecoTreino + 1) % 7' in KT
        and '.coerceIn(0, 6)' in KT)
confere('alturaGolpe na fonte',
        'private fun alturaGolpe' in KT
        and 'posturaCerta' in KT)
confere('defesa usa postura no aplicarDano',
        '(altura == 1) == alvo.agachado' in KT)
confere('CPU postura pela altura',
        KT.count('alturaGolpe(j1, j1.ataque) == 1')
        >= 2)
confere('CPU nao troca postura no blockstun',
        'if (j2.blockstun <= 0f) j2.agachado = false'
        in KT)
confere('boneco pula com hop',
        'bonecoTreino == 6' in KT
        and 'iniciarPulo(j2' in KT)
confere('guarda do boneco nao quebra',
        'alvo.guarda = max(1f, alvo.guarda - dreno)'
        in KT)
confere('pagina TREINO nas OPCOES',
        'TREINO · página 4 de 5' in KT  # 0.79.0 pagina 5
        and '"treino5"' in KT
        and 'paginaOpcoes < 4' in KT)
confere('energia cheia do treino',
        'treinoEnergiaCheia' in KT
        and '"op_treino_energia"' in KT)
confere('vida cheia so livre',
        'treinoVidaCheia &&' in KT
        and 'comboT <= 0f' in KT)
confere('historico 8 + GARRA',
        'historicoComandos.size > 8' in KT
        and '"GARRA" else "SOCO"' in KT)
confere('dano combo + recorde HUD',
        'treinoComboRecorde' in KT
        and '"dano "' in KT)
confere('resetar posicao pausa + opcoes',
        '"resetarTreino" to "RESETAR POSIÇÃO"' in KT
        and 'private fun resetarPosicaoTreino' in KT)
confere('desafios boneco parado intacto',
        'desafiosAtivo || bonecoTreino != 2' in KT
        and 'desafiosAtivo -> false' in KT)
confere('comandos ensinam altura e treino',
        'DEFESA POR ALTURA' in KT
        and 'TREINO PROFISSIONAL (OPÇÕES > TREINO)'
        in KT)
confere('PvP protocolo intacto (ACT 11)',
        '"ACT 11"' in KT)
confere('sem raposa/bola roxa nova',
        'raposa' not in KT.split('0.74.0 (TREINO')[1]
        .split('Mobile 0.73.0')[0].replace(
            'sem raposa/bola roxa', ''))
for n in (338, 339, 340):
    confere(f'render {n} existe',
            any((RAIZ / 'renders').glob(f'{n}-*.png')))

print(f'\n{total - len(falhas)}/{total} OK')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
