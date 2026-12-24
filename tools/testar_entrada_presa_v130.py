#!/usr/bin/env python3
"""ENTRADA PRESA AO SAIR DO APP (0.130.0).
Auditoria pos-6/6: o pausarLoop so limpava o
controle FISICO (0.58.0). O TOQUE ficava: sair
segurando direcao/botao (home, ligacao,
notificacao) sem ACTION_CANCEL garantido
voltava andando/defendendo/agachado com o
botao aceso, e soltar o dedo depois nao
limpava -- o ponteiro velho seguia em
ponteiros e o containsValue barrava a
remocao. Buffer de 8f, janela do dash (toque
duplo) e leitor do SUPER tambem atravessavam
a saida (apertou, saiu por minutos, voltou e
continuou = golpe/dash/super velho). E limpar
o fisico removia de apertados a acao que o
DEDO ainda segurava. Parse na fonte + prova
no backup + simulacao. Sem Java/Kotlin local:
nao e o APK.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v130-entrada-'
         'presa.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- bug 1: toque nao limpava ao sair ---
pausa_antes = corpo(ANTES, 'fun pausarLoop()',
                    'fun retomarLoop()')
pausa_agora = corpo(KT, 'fun pausarLoop()',
                    'fun retomarLoop()')
confere('bug1 backup: pausarLoop so limpava o fisico',
        'limparEntradaFisica()' in pausa_antes and
        'ponteiros' not in pausa_antes and
        'limparEntradaAoSair' not in ANTES)
confere('bug1 corrigido: pausarLoop limpa tudo',
        'limparEntradaAoSair()' in pausa_agora)
sair = corpo(KT, 'private fun limparEntradaAoSair()',
             'fun teclaFisica(')
for trecho in ['ponteiros.clear()',
               'direcoesPorPonteiro.clear()',
               'limparEntradaFisica()',
               'apertados.clear()',
               'recalcularDirecoes()']:
    confere(f'sair limpa {trecho}', trecho in sair)
confere('soltar dedo barrava no containsValue (bug)',
        '!ponteiros.containsValue(nome)' in KT)


def simula_toque(limpa_ao_sair):
    # dedo 7 segurando tras (defesa) + soco; sai do
    # app sem ACTION_CANCEL; volta e solta o dedo
    # (soltar chega como ponteiro novo 9, o velho
    # nunca soltou)
    ponteiros = {7: 'soco'}
    apertados = {'esq', 'soco'}
    if limpa_ao_sair:
        ponteiros.clear()
        apertados.clear()
    volta_defendendo = 'esq' in apertados
    # aperta e solta soco de novo (ponteiro 9)
    ponteiros[9] = 'soco'
    apertados.add('soco')
    del ponteiros[9]
    if 'soco' not in ponteiros.values():
        apertados.discard('soco')
    return volta_defendendo, 'soco' in apertados


confere('simulacao velha: volta defendendo, soco preso',
        simula_toque(False) == (True, True))
confere('simulacao nova: volta neutro, soco solta',
        simula_toque(True) == (False, False))

# --- bug 2: buffer/dash/super atravessavam a saida ---
for trecho in ['bufferNome = null; bufferTipo = 0',
               'bufferT = 0f',
               'entradaLocal.reiniciar()',
               'meu.superPasso = 0',
               'meu.superJanelaT = 0f',
               'meu.superProntoT = 0f',
               'ehConvidadoPvp()) j2 else j1',
               'this::j1.isInitialized']:
    confere(f'sair zera {trecho}', trecho in sair)
confere('buffer era 8f e so caia na luta (bug)',
        'bufferT = 8f / 60f' in ANTES and
        'if (bufferT > 0f) bufferT -= dt' in ANTES)
confere('dash era 0,32s e so caia na entrada (bug)',
        'estado.ultimoToqueT = 0.32f' in ANTES and
        'if (estado.ultimoToqueT > 0f) '
        'estado.ultimoToqueT -= dt' in ANTES)
confere('super era janela 48f no leitor (bug)',
        'l.superJanelaT > 48f / 60f' in ANTES)
confere('CD/esquiva ja expiravam (relogio de parede)',
        'ultimoBotaoCdMs' in KT and
        'ultimoBotaoEvasaoMs' in KT)
confere('pausa dentro do jogo nao passa aqui',
        'apertar("pausa")' in KT and
        sair.count('pausado') == 0)

# --- bug 3: limpar fisico apagava a acao do dedo ---
fisico_antes = corpo(ANTES,
                     'private fun limparEntradaFisica()',
                     'fun teclaFisica(')
fisico_agora = corpo(KT,
                     'private fun limparEntradaFisica()',
                     'private fun limparEntradaAoSair()')
confere('bug3 backup: removia tudo sem conferir dedo',
        'apertados.removeAll(acoes)' in fisico_antes)
confere('bug3 corrigido: preserva acao do dedo',
        '!ponteiros.containsValue(it)' in fisico_agora)
confere('soltar tecla ja conferia ponteiros',
        '!ponteiros.containsValue(acao)' in KT)
confere('soltar dedo ja conferia o fisico',
        'nome !in acoesFisicasSeguradas()' in KT)
confere('cancel do toque ja preservava o fisico',
        'apertados.addAll(acoesFisicasSeguradas())'
        in KT)


def simula_limpar_fisico(confere_dedo):
    apertados = {'soco'}       # dedo segurando soco
    ponteiros = {7: 'soco'}
    acoes_fisicas = {'soco'}    # tecla tambem soco
    remover = [a for a in acoes_fisicas
               if not confere_dedo or
               a not in ponteiros.values()]
    apertados.difference_update(remover)
    return 'soco' in apertados


confere('simulacao velha: dedo perdia o soco',
        simula_limpar_fisico(False) is False)
confere('simulacao nova: dedo mantem o soco',
        simula_limpar_fisico(True) is True)

# --- intactos ---
confere('5984 subquadros/389 clips citados',
        '5984' in KT and '389 clips' in KT)
confere('snapshot segue sem campo novo (35 ultimo)',
        'campo 35' in KT and 'campo 36' not in KT)
confere('fila PvP segue com teto (16/64)',
        'pvpAcoesRemotas.size < 16' in KT and
        'pvpMensagens.size < 64' in KT)
trecho_novo = sair + fisico_agora
confere('sem raposa/bola roxa no trecho novo',
        'raposa' not in trecho_novo.lower() and
        'bola' not in trecho_novo.lower())

print()
if falhas:
    print(f'FALHOU {len(falhas)}/{total}:', falhas)
    raise SystemExit(1)
print(f'TUDO OK {total}/{total}')
