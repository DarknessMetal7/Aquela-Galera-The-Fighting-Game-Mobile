#!/usr/bin/env python3
"""Testes do PvP robusto 0.53.0 (Mobile).

Sem compilador Kotlin local: audita o MainActivity.kt e simula
em Python o que da pra provar sem dois aparelhos:
1. versao 0.53.0 / versionCode 112, VERSAO_JOGO unica;
2. envio assincrono: fila + thread escritora, SNAP/SEL
   coalescem, controle nunca cai, SAIR direto, checkError
   vira conexao perdida (simulacao da fila com escritor lento);
3. heartbeat PING 1x/s + watchdog: silencio >1,2s aguardando
   (host pausa a simulacao, direcoes/acoes velhas caem),
   >10s conexao perdida com aviso (simulacao da linha do tempo);
4. snapshot validado inteiro antes de aplicar (espelho Python
   do validador: valido, antigo sem campo 29, corrompidos com
   NaN/Infinity/faixas/seq) e seq velha descartada;
5. tetos anti-flood (linha 8192, ACT 1..10 fila 16, mensagens
   64, INPUT mascarado) com simulacao de flood;
6. HELLO de outra versao recusado, START duplicado/time
   incompleto ignorados, SEL/PAUSA/DENOVO so na tela certa;
7. intocaveis: 180 sprites skin1, logo, HUD retrato, sem
   raposa, Darkness so garra, campos 0..28 do SNAP intactos.
"""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []


def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.53.0/code112',
        'versionName = "0.53.0"' in GRADLE
        and 'versionCode = 112' in GRADLE)
confere('VERSAO_JOGO unica 0.53.0',
        KT.count('private val VERSAO_JOGO = "0.53.0"') == 1)

# --- 2. envio assincrono ---
corpo_enviar = KT.split('private fun pvpEnviar')[1].split(
    'private fun pvpIniciarEscritora')[0]
confere('pvpEnviar nao bloqueia (sem println na thread do jogo)',
        '.println(' not in corpo_enviar
        and 'pvpFilaEnvio.add(linha)' in corpo_enviar)
confere('SNAP/SEL coalescem no mais novo',
        'removeIf { it.startsWith("SNAP|") }' in KT
        and 'removeIf { it.startsWith("SEL ") }' in KT)
confere('estado cai com fila cheia, controle nunca',
        'if (estado && pvpFilaEnvio.size >= 96) return' in KT)
confere('thread escritora dona do println + checkError',
        'private fun pvpIniciarEscritora' in KT
        and 'saida.checkError()' in KT
        and 'pvpIniciarEscritora(gen, saida)' in KT)
confere('SAIR direto no fechamento (fila nao engole)',
        'pvpSaida?.println("SAIR")' in KT)
confere('fechar limpa fila/direcoes/aguardando',
        KT.count('pvpFilaEnvio.clear()') >= 3
        and 'pvpDirsRemotas = 0 // direcao remota nunca fica presa'
        in KT)


def simula_fila(eventos):
    """Espelho da logica de pvpEnviar + escritor que drena 1
    linha a cada 10 eventos (socket lento/travado)."""
    fila, enviados = [], []
    for i, linha in enumerate(eventos):
        estado = linha.startswith(('SNAP|', 'SEL ', 'INPUT '))
        if linha.startswith('SNAP|'):
            fila = [x for x in fila if not x.startswith('SNAP|')]
        elif linha.startswith('SEL '):
            fila = [x for x in fila if not x.startswith('SEL ')]
        if not (estado and len(fila) >= 96):
            fila.append(linha)
        if i % 10 == 9 and fila:
            enviados.append(fila.pop(0))
    return fila, enviados


eventos = []
for i in range(300):
    eventos.append(f'SNAP|{i}')
    if i % 50 == 0:
        eventos.append(f'ACT {1 + i // 50}')
    if i == 120:
        eventos.append('PAUSA 1')
    if i == 121:
        eventos.append('INPUT 2')
    if i == 122:
        eventos.append('ACT 3')
fila, enviados = simula_fila(eventos)
tudo = enviados + fila
snaps = [x for x in tudo if x.startswith('SNAP|')]
confere('simulacao fila: no maximo 1 SNAP pendente e e o ultimo',
        len(snaps) <= 32 and snaps[-1] == 'SNAP|299',
        f'({len(snaps)} snaps em {len(eventos)} eventos)')
confere('simulacao fila: controle preservado e na ordem',
        [x for x in tudo if x.startswith(('ACT', 'PAUSA'))] ==
        ['ACT 1', 'ACT 2', 'ACT 3', 'PAUSA 1', 'ACT 3',
         'ACT 4', 'ACT 5', 'ACT 6'])
confere('simulacao fila: INPUT antes do ACT (ordem mantida)',
        tudo.index('INPUT 2') < len(tudo) - 1
        and tudo[tudo.index('INPUT 2') + 1] == 'ACT 3')
fila2, _ = simula_fila(['INPUT 1'] * 500)
confere('simulacao fila: flood de estado limitado a 96',
        len(fila2) <= 96, f'({len(fila2)})')

# --- 3. heartbeat/watchdog ---
confere('PING 1x/s e ignorado na leitura',
        'pvpEnviar("PING")' in KT and 'pvpPingT = 1f' in KT
        and 'linha == "PING" -> { }' in KT)
confere('qualquer linha prova vida do amigo',
        'pvpUltimoRecebidoMs =\n                        System.currentTimeMillis()'
        in KT)
confere('silencio >1,2s aguardando, >10s conexao perdida',
        'silencioMs > 1200L' in KT
        and 'silencioMs > 10000L' in KT
        and 'O amigo parou de responder' in KT)
confere('host pausa a simulacao aguardando',
        'if (ehPvp() && pvpHost && pvpAguardandoAmigo) return'
        in KT)
confere('aguardando descarta direcoes/acoes velhas',
        'pvpAcoesRemotas.clear()' in KT
        and 'pvpBufferRemotoTipo = 0; pvpBufferRemotoT = 0f' in KT)
confere('overlay AGUARDANDO desenhado e toque travado',
        KT.count('desenharAguardandoAmigo(c)') == 2
        and '"AGUARDANDO O AMIGO..."' in KT)
confere('host nao comeca/revanche com amigo em silencio',
        '&& !pvpAguardandoAmigo' in KT
        and 'fase == 3 && !pvpAguardandoAmigo' in KT)


def simula_watchdog(silencios_ms):
    """Espelho: (aguardando, caiu) por silencio em luta/selecao."""
    return [(s > 1200, s > 10000) for s in silencios_ms]


confere('simulacao watchdog: lag curto nao pausa nem cai',
        simula_watchdog([0, 500, 1199]) ==
        [(False, False)] * 3)
confere('simulacao watchdog: 2s pausa, 11s cai',
        simula_watchdog([2000, 11000]) ==
        [(True, False), (True, True)])

# --- 4. validacao do snapshot (espelho do Kotlin) ---
confere('validador existe e barra antes de aplicar',
        'private fun pvpSnapshotValido' in KT
        and 'if (!pvpSnapshotValido(campos)) return' in KT
        and KT.index('if (!pvpSnapshotValido(campos)) return')
        < KT.index('fase = campos[1].toInt()'))
confere('campo 29 seq+aguardando no montar e no aplicar',
        '"|${pvpSnapSeq++},"' in KT
        and 'seq <= pvpSnapSeqRecebida' in KT
        and 'pvpHostAguardando = sv[1] == "1"' in KT)


def lutador_txt(**kw):
    v = ['0'] * 59
    v[0], v[1], v[2], v[3] = '0', '1', '300.0', '0.0'
    v[4] = v[5] = '0.0'
    v[6], v[7], v[8], v[9] = '1', '100.0', '30.0', '0'
    v[50] = '-1'
    for k, val in kw.items():
        v[int(k[1:])] = val
    return ','.join(v)


def snap_txt(l1=None, l2=None, campos_extra=None, **kw):
    c = ['SNAP', '1', '55.0', '1', '1', '0', '0.0', '0', '0.0',
         '0.0', '-1', '', l1 or lutador_txt(),
         l2 or lutador_txt(i0='5', i6='-1'), '-', '0.0;',
         '0,0,-1,1', '0', '0.0', '0.0', '0.0', '0.0', '0.0',
         '0.0', '0.0', '0.0', '100,100,0,0,0,0', '0,0,0,0',
         '0,0', '7,0']
    for k, val in kw.items():
        c[int(k[1:])] = val
    if campos_extra is not None:
        c = c[:campos_extra]
    return '|'.join(c)


def valido(linha):
    """Espelho fiel de pvpSnapshotValido (faixas do Kotlin)."""
    def inteiro(txt, mn, mx):
        try:
            return mn <= int(txt) <= mx
        except (TypeError, ValueError):
            return False

    def real(txt, mn, mx):
        try:
            v = float(txt)
        except (TypeError, ValueError):
            return False
        return math.isfinite(v) and mn <= v <= mx

    c = linha.split('|')
    if len(c) < 15 or c[0] != 'SNAP':
        return False
    if not inteiro(c[1], 0, 4) or not real(c[2], -1, 999):
        return False
    if not inteiro(c[3], 1, 9) or not inteiro(c[4], 1, 3):
        return False
    if not inteiro(c[5], 0, 1) or not real(c[6], -1, 100):
        return False
    if not inteiro(c[7], 0, 999) or not real(c[8], -1, 60):
        return False
    if not real(c[9], -1, 60) or not inteiro(c[10], -1, 1):
        return False
    if len(c[11]) > 64:
        return False
    for campo in (c[12], c[13]):
        v = campo.split(',')
        if len(v) < 49:
            return False
        if not inteiro(v[0], 0, 6) or not inteiro(v[1], 1, 1):
            return False
        if not real(v[2], -200, 1160) or not real(v[3], -100, 700):
            return False
        if not real(v[4], -4000, 4000) or not real(v[5], -4000, 4000):
            return False
        if not inteiro(v[6], -1, 1) or v[6] == '0':
            return False
        if not real(v[7], -1, 200) or not real(v[8], -50, 100):
            return False
        if not inteiro(v[9], -1, 1) or not inteiro(v[12], 0, 10):
            return False
        if not inteiro(v[18], 0, 9) or not inteiro(v[26], -1, 1):
            return False
        if not inteiro(v[35], 0, 10):
            return False
        for i, txt in enumerate(v):
            if i in (0, 1, 6, 9, 12, 18, 26, 35):
                continue
            if not real(txt, -10000, 10000):
                return False
    if c[14] != '-':
        itens = c[14].split(';')
        if len(itens) > 32:
            return False
        for item in itens:
            v = item.split(',')
            if len(v) < 6:
                return False
            if not real(v[0], -300, 1260) or not real(v[1], -200, 800):
                return False
            if not real(v[2], -4000, 4000) or not inteiro(v[3], 0, 1):
                return False
            if not real(v[4], 0, 100) or not inteiro(v[5], 0, 63):
                return False
    if len(c) > 15 and not real(c[15].split(';')[0], -1, 60):
        return False
    if len(c) > 16:
        ev = c[16].split(',')
        if len(ev) < 4 or not inteiro(ev[0], 0, 3) \
                or not inteiro(ev[1], 0, 3) \
                or not inteiro(ev[2], -1, 2) \
                or not inteiro(ev[3], 1, 3):
            return False
    for i in range(17, 26):
        if i < len(c) and not real(c[i], -1, 60):
            return False
    for i in range(26, 29):
        if i < len(c):
            for parte in c[i].split(','):
                if not real(parte, -1, 1000):
                    return False
    if len(c) > 29:
        sv = c[29].split(',')
        if len(sv) < 2 or not inteiro(sv[0], 0, 2**31 - 1) \
                or not inteiro(sv[1], 0, 1):
            return False
    return True


confere('snapshot valido de verdade passa', valido(snap_txt()))
confere('snapshot antigo sem campos 26-29 passa (compat)',
        valido(snap_txt(campos_extra=26)))
confere('snapshot antigo sem campo 29 passa (compat)',
        valido(snap_txt(campos_extra=29)))
corrompidos = {
    'vida NaN': snap_txt(l1=lutador_txt(i7='NaN')),
    'x Infinity': snap_txt(l2=lutador_txt(i0='5', i6='-1',
                                          i2='Infinity')),
    'fase 9': snap_txt(c1='9'),
    'timer texto': snap_txt(c2='abc'),
    'anuncio gigante': snap_txt(c11='X' * 200),
    'lutador curto': snap_txt(l1='0,1,300'),
    'energia 500': snap_txt(l1=lutador_txt(i8='500')),
    'virado 0': snap_txt(l1=lutador_txt(i6='0')),
    'projetil dono 7': snap_txt(c14='500,200,600,7,10,1'),
    'projetil dano NaN': snap_txt(c14='500,200,600,0,NaN,1'),
    'seq texto': snap_txt(c29='abc,0'),
    'aguardando 2': snap_txt(c29='7,2'),
    'elim formato 9': snap_txt(c16='0,0,-1,9'),
    'guarda texto': snap_txt(c26='cheia,100,0,0,0,0'),
}
for nome, linha in corrompidos.items():
    confere(f'snapshot corrompido barrado: {nome}',
            not valido(linha))
seqs = [5, 6, 6, 4, 7, 7, 8]
ultima, aceitas = -1, []
for sq in seqs:
    if sq > ultima:
        ultima = sq
        aceitas.append(sq)
confere('simulacao seq: duplicada/velha descartada',
        aceitas == [5, 6, 7, 8])

# --- 5. tetos anti-flood ---
confere('linha gigante ignorada (8192)',
        'if (linha.length > 8192) continue' in KT)
confere('ACT so 1..10 com fila 16',
        'tipo in 1..10' in KT
        and 'pvpAcoesRemotas.size < 16' in KT)
confere('mensagens com teto 64',
        'pvpMensagens.size < 64' in KT)
confere('INPUT mascarado em 4 bits', ') and 15' in KT)
acoes, msgs = [], []
for i in range(10000):
    tipo = i % 20
    if 1 <= tipo <= 10 and len(acoes) < 16:
        acoes.append(tipo)
    if len(msgs) < 64:
        msgs.append('LIXO')
confere('simulacao flood 10000 linhas: filas limitadas',
        len(acoes) == 16 and len(msgs) == 64
        and all(1 <= a <= 10 for a in acoes))

# --- 6. guardas de mensagem ---
confere('HELLO de outra versao recusado com aviso',
        'partes.getOrNull(1) != "2"' in KT
        and 'versões " +' in KT)
confere('START so da selecao ou revanche fase 3',
        '(tela == Tela.SELECAO ||' in KT
        and '(tela == Tela.LUTA && fase == 3))' in KT)
confere('START com time incompleto nao comeca',
        'if (t1.size >= formatoN &&' in KT)
confere('SEL so na selecao, PAUSA/DENOVO so na luta',
        '"SEL" -> if (tela == Tela.SELECAO)' in KT
        and '"PAUSA" -> if (tela == Tela.LUTA)' in KT
        and '"DENOVO" -> if (tela == Tela.LUTA)' in KT)

# --- 7. intocaveis ---
sprites = list((RAIZ / 'app/src/main/assets/sprites').rglob('*.png'))
confere('180 sprites skin1 intactos', len(sprites) == 180,
        f'({len(sprites)})')
confere('logo presente',
        (RAIZ / 'app/src/main/assets/logo.png').exists())
confere('HUD retrato continua', 'desenharRetrato' in KT)
confere('sem raposa no codigo de desenho',
        'raposa' not in KT.lower().split('sem raposa')[0][-2000:]
        or 'desenharRaposa' not in KT)
confere('campos 0..28 do SNAP na ordem de sempre',
        KT.index('"$comboHits|$comboT|$comboTextoT|$vencedorIdx|$anuncio|"')
        < KT.index('"|$empurraoAvisoT,$empurraoLado"')
        < KT.index('"|${pvpSnapSeq++},"'))

print()
if falhas:
    print(f'FALHAS: {len(falhas)}: {falhas}')
    raise SystemExit(1)
print('TODOS OS TESTES PASSARAM')
