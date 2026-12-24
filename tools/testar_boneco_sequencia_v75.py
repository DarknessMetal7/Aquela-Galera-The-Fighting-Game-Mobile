#!/usr/bin/env python3
"""BONECO QUE GRAVA E REPRODUZ SEQUENCIA
(Mobile 0.75.0, so Mobile).

Simulacao espelhada: codificacao do quadro
(dirs relativas ao virado + mascara de botoes),
gravacao com teto 900/15s, reproducao em loop
com respiro 0,6s, cruzamento de lado (frente/
tras acompanham o virado), validacao da
sequencia salva e asserts na fonte. Frame data/
dano/caixas/PvP/replay/Desafios intactos.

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
confere('versao 0.75.0 code 134',
        'versionCode = 134' in GRADLE
        and 'versionName = "0.75.0"' in GRADLE
        and 'VERSAO_JOGO = "0.75.0"' in KT)
confere('README 0.75.0 no topo',
        '**0.75.0 (BONECO QUE GRAVA' in README)

# ---------- simulacao: codificacao ----------
NOMES = ['soco', 'chute', 'especial', 'taunt',
         'empurrao', 'max']


def gravar_quadro(dirs_abs, acoes, virado):
    frente = 'dir' if virado == 1 else 'esq'
    tras = 'esq' if virado == 1 else 'dir'
    q = 0
    if frente in dirs_abs:
        q |= 1
    if tras in dirs_abs:
        q |= 2
    if 'cima' in dirs_abs:
        q |= 4
    if 'baixo' in dirs_abs:
        q |= 8
    for nome in acoes:
        q |= 1 << (4 + NOMES.index(nome))
    return q


def reproduzir_quadro(q, virado):
    dirs = set()
    if q & 1:
        dirs.add('dir' if virado == 1 else 'esq')
    if q & 2:
        dirs.add('esq' if virado == 1 else 'dir')
    if q & 4:
        dirs.add('cima')
    if q & 8:
        dirs.add('baixo')
    acoes = [n for i, n in enumerate(NOMES)
             if q & (1 << (4 + i))]
    return dirs, acoes


# boneco a direita virado pra esquerda (-1):
# frente = esq, tras (defesa) = dir
q = gravar_quadro({'esq', 'baixo'}, ['soco'], -1)
confere('baixo+frente+soco codifica relativo',
        q == 1 | 8 | (1 << 4), str(q))
d, a = reproduzir_quadro(q, -1)
confere('reproduz igual no mesmo lado',
        d == {'esq', 'baixo'} and a == ['soco'])
# cruzou de lado: frente vira dir, comando acompanha
d2, a2 = reproduzir_quadro(q, 1)
confere('cruzado: frente acompanha o virado',
        d2 == {'dir', 'baixo'} and a2 == ['soco'])
q_def = gravar_quadro({'dir', 'baixo'}, [], -1)
confere('defesa baixa relativa (tras+baixo)',
        reproduzir_quadro(q_def, -1)[0]
        == {'dir', 'baixo'}
        and reproduzir_quadro(q_def, 1)[0]
        == {'esq', 'baixo'})
# soco+chute no mesmo quadro (Empurrao CD)
q_cd = gravar_quadro(set(), ['soco', 'chute'], -1)
confere('soco+chute mesmo quadro (CD)',
        reproduzir_quadro(q_cd, -1)[1]
        == ['soco', 'chute'])
confere('quadro maximo dentro de 0..1023',
        gravar_quadro({'esq', 'dir', 'cima', 'baixo'},
                      NOMES, 1) == 1023)
confere('quadro vazio e zero',
        gravar_quadro(set(), [], -1) == 0
        and reproduzir_quadro(0, -1) == (set(), []))

# ---------- simulacao: gravar/reproduzir ----------
seq = []
for i in range(950):  # teto para em 900 e reproduz
    seq.append(gravar_quadro({'esq'}, [], -1))
    if len(seq) >= 900:
        break
confere('teto 900 quadros = 15s a 60Hz',
        len(seq) == 900 and len(seq) / 60 == 15.0)

# loop com respiro de 0,6s (36 quadros parados)
seq = [gravar_quadro({'esq'}, ['soco'], -1)] * 60
pos, respiro, tocados, voltas = 0, 0, 0, 0
for _ in range(60 + 36 + 60 + 36 + 10):
    if respiro > 0:
        respiro -= 1
        continue
    if pos >= len(seq):
        pos, respiro = 0, 36
        voltas += 1
        continue
    pos += 1
    tocados += 1
# gap real: tick que detecta o fim + 36 de respiro
confere('loop: 2 voltas + respiro ~0,6s entre elas',
        voltas == 2 and tocados == 128,
        f'voltas={voltas} tocados={tocados}')

# sequencia vazia: reproduz parado, nao quebra
confere('sem sequencia nao reproduz nada',
        reproduzir_quadro(0, -1) == (set(), []))

# ---------- simulacao: salvar/carregar ----------
def validar(texto):
    if texto is None:
        return []
    partes = [p.strip() for p in texto.split(',')]
    try:
        vals = [int(p) for p in partes if p != '']
    except ValueError:
        return []
    if len(vals) > 900 or any(
            v < 0 or v > 1023 for v in vals):
        return []
    return vals


confere('sequencia salva valida volta igual',
        validar('17,0,1023,9') == [17, 0, 1023, 9])
confere('valor fora da faixa descarta tudo',
        validar('17,1024') == []
        and validar('-1') == [])
confere('texto estranho descarta tudo',
        validar('abc,1') == [] and validar(None) == [])
confere('mais de 900 descarta tudo',
        validar(','.join(['0'] * 901)) == [])
# reabrir nunca retoma gravando
def ao_reabrir(boneco, tem_seq):
    if boneco == 7:
        return 8 if tem_seq else 0
    return boneco


confere('reabrir: gravando vira reproduz/parado',
        ao_reabrir(7, True) == 8
        and ao_reabrir(7, False) == 0
        and ao_reabrir(1, True) == 1)

# ---------- asserts na fonte ----------
for trecho, nome in [
    ('7 -> "Grava sequência"', 'boneco 7 grava'),
    ('8 -> "Reproduz sequência"', 'boneco 8 reproduz'),
    ('.coerceIn(0, 8)', 'boneco salvo 0..8'),
    ('(bonecoTreino + 1) % 9', 'ciclo 0..8 nas opcoes'),
    ('sequenciaTreino.size >= 900', 'teto 900 na fonte'),
    ('sequenciaTreinoRespiroT = 0.6f', 'respiro 0,6s'),
    ('"op_sequencia_treino"', 'sequencia salva no aparelho'),
    ('seqSalva.size <= 900', 'carga valida teto'),
    ('it in 0..1023', 'carga valida faixa'),
    ('if (bonecoTreino == 7) bonecoTreino =',
     'nunca retoma gravando'),
    ('private fun executarAcaoBoneco',
     'acao do boneco mesmo caminho'),
    ('tentarCancelaDefesa(j2, j1)',
     'boneco cancela defesa'),
    ('tentarRecAerea(j2, j1)', 'boneco recupera no ar'),
    ('tentarRolamento(j2, j1)', 'boneco rola'),
    ('armaReversal(j2)', 'boneco arma reversal'),
    ('bufferBonecoT = 8f / 60f', 'buffer 8f do boneco'),
    ('entradaBoneco = EstadoEntrada()',
     'dash/corrida/pulo do boneco'),
    ('"PARAR E REPRODUZIR"', 'pausa para e reproduz'),
    ('"GRAVAR NOVA SEQUÊNCIA"', 'pausa grava nova'),
    ('"GRAVAR SEQUÊNCIA"', 'pausa grava'),
    ('● GRAVANDO', 'HUD gravando'),
    ('▶ REPRODUZINDO', 'HUD reproduzindo'),
    ('sem sequência gravada', 'HUD sem sequencia'),
    ('BONECO QUE GRAVA (0.75.0)', 'comandos ensinam'),
    ('j2.energia = 100f', 'energia cheia do boneco'),
    ('sequenciaAcoesPendentes', 'botao vai pro boneco'),
]:
    confere(nome, trecho in KT)
confere('sem ciclo antigo % 7 do boneco',
        '(bonecoTreino + 1) % 7' not in KT)
confere('desafios nao gravam/reproduzem',
        KT.count('!desafiosAtivo') >= 5
        and 'gravandoSequenciaTreino(): Boolean =\n'
            '        modo == Modo.TREINO && !desafiosAtivo'
            in KT)
confere('valores antigos do boneco mantidos',
        '1 -> "Defende tudo"' in KT
        and '2 -> "CPU"' in KT
        and '6 -> "Pula"' in KT)
confere('pausa treino 7 itens cabe no painel',
        'itens.size > 6 -> 50f' in KT)

# ---------- preservacao ----------
sprites = list((RAIZ / 'app/src/main/assets/sprites')
               .glob('*/skin1/*.png'))
confere('180 sprites skin1 (uma skin)',
        len(sprites) == 180, str(len(sprites)))
confere('sem skin2 nos assets',
        not list((RAIZ / 'app/src/main/assets/sprites')
                 .glob('*/skin2/*.png')))
for n in (341, 342, 343):
    confere(f'render-espelho {n} existe',
            any((RAIZ / 'renders').glob(f'{n}-*.png')))

print(f'\n{total - len(falhas)}/{total} verdes')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
