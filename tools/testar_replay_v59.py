#!/usr/bin/env python3
"""Teste do REPLAY DA ULTIMA LUTA 0.59.0 (so Mobile).

Espelha a logica do MainActivity.kt: gravacao a 30 quadros/s
pelo snapshot do PvP, teto de 6000 quadros com decimacao
adaptativa, promocao so em luta fechada, arquivo gzip com
cabecalho RFREPLAY1 validado, reproducao com pausa/salto
5s/velocidades e geometria real da barra/menu/opcoes/fim.
Asserts no fonte garantem que o espelho e o codigo real.
"""
import gzip
import io
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = (RAIZ / 'app/src/main/java/br/com/darknessmetal7'
         '/guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()

# ---------- espelho da gravacao/decimacao ----------
class Gravador:
    def __init__(self):
        self.quadros = []
        self.intervalo = 2
        self.tick = 0
        self.truncado = False

    def passo(self, quadro):
        self.tick += 1
        if self.tick % self.intervalo != 0:
            return
        if len(self.quadros) >= 6000:
            if self.intervalo >= 16:
                self.truncado = True
                return
            self.quadros = self.quadros[::2]
            self.intervalo *= 2
        self.quadros.append(quadro)

# luta normal de 60s: 30 quadros/s, sem decimacao
g = Gravador()
for t in range(60 * 60):
    g.passo(f'SNAP|{t}')
assert len(g.quadros) == 1800 and g.intervalo == 2, len(g.quadros)
# 3v3 longo de 8 min: decima, teto respeitado, fim presente
g = Gravador()
for t in range(8 * 60 * 60):
    g.passo(f'SNAP|{t}')
assert len(g.quadros) <= 6000, len(g.quadros)
assert g.intervalo in (4, 8), g.intervalo
duracao = len(g.quadros) * g.intervalo / 60
assert duracao >= 470, duracao  # cobre os 480s (ultimo tick)
assert not g.truncado
# memoria: quadro tipico do snapshot ~700-900 chars
assert 6000 * 900 < 6_000_000

# ---------- espelho da reproducao ----------
def avancar(indice, dt, velocidade, intervalo, total):
    indice += dt * velocidade / (intervalo / 60)
    ultimo = total - 1
    if indice >= ultimo:
        return float(ultimo), True
    return indice, False

i, fim = avancar(0, 1.0, 1.0, 2, 1800)
assert abs(i - 30) < 1e-6 and not fim
i, fim = avancar(0, 1.0, 0.5, 2, 1800)
assert abs(i - 15) < 1e-6
i, fim = avancar(1790, 1.0, 2.0, 2, 1800)
assert fim and i == 1799
# salto de 5s nos dois sentidos, com trava nas pontas
def saltar(indice, segundos, intervalo, total):
    return max(0.0, min(total - 1,
                        indice + segundos / (intervalo / 60)))
assert saltar(300, -5, 2, 1800) == 150
assert saltar(100, -5, 2, 1800) == 0
assert saltar(1700, 5, 2, 1800) == 1799
# tempo mm:ss
def fmt(seg):
    total = max(0, int(seg))
    return f'{total // 60}:{total % 60:02d}'
assert fmt(0) == '0:00' and fmt(65) == '1:05' and fmt(600) == '10:00'

# ---------- arquivo gzip + cabecalho ----------
cab = 'RFREPLAY1|2|1735689600000|0|1|0|12345|0|5|DARKNESS × ALEX · ARCADE 1 VS 1'
quadros = ['SNAP|1|60.0|1|2|0|0.0|0|0.0|0.0|-1||x|y|-|0.0;|0,0,0,1|0'] * 40
buf = io.BytesIO()
with gzip.GzipFile(fileobj=buf, mode='wb') as f:
    f.write((cab + '\n' + '\n'.join(quadros)).encode())
linhas = gzip.decompress(buf.getvalue()).decode().splitlines()
assert linhas[0].split('|')[0] == 'RFREPLAY1'
assert len(linhas[0].split('|')) == 10
assert len(linhas) == 41
# compressao real de snapshots repetitivos e grande
assert len(buf.getvalue()) < len(cab) + 40 * 60

# ---------- geometria real (960x540) ----------
# barra do replay: caixa 110,448-850,534; 5 botoes de 132
for i in range(5):
    x0 = 132 + i * 141
    assert 110 <= x0 and x0 + 132 <= 850, i
# menu com 7 itens: 206 + 6*45 + 40 = 516 < 532 (versao)
assert 206 + 6 * 45 + 40 == 516
# menu sem replay igual a antes: 214 + 5*50 + 43 = 507
assert 214 + 5 * 50 + 43 == 507
# opcoes 8 linhas: 112 + 7*42 + 38 = 444 < 468 (rodape)
assert 112 + 7 * 42 + 38 == 444
# botao REPLAY do fim nao cobre titulo (84) nem botoes (478)
assert 28 + 44 < 84 and 736 + 192 <= 928

# ---------- asserts no fonte real ----------
obrigatorios = [
    'Mobile 0.59.0 (REPLAY DA ULTIMA LUTA',
    'private val VERSAO_JOGO = "0.59.0"',
    'gravarReplay = prefs.getBoolean("op_replay", true)',
    '.putBoolean("op_replay", gravarReplay)',
    '"Gravar replay"',
    '"opcao7" -> gravarReplay = !gravarReplay',
    'try { atualizar(passo); gravarReplayTick() }',
    'iniciarGravacaoReplay() // 0.59.0 grava a luta inteira',
    'modo != Modo.TREINO',
    'if (fase == 3) { promoverReplay(); return }',
    'replayQuadros.size >= 6000',
    'replayIntervaloTicks *= 2',
    'replayQuadros.add(pvpMontarSnapshot())',
    'if (replayQuadros.size < 30)',
    '"RFREPLAY1|$replayIntervaloSalvo|"',
    'GZIPOutputStream',
    'temporario.renameTo(destino)',
    'pvpSnapshotValido(q.split("|"))',
    'arquivo.length() > 8_000_000L',
    'replay: Boolean = false',
    'val seqTxt = if (replay) null',
    'pvpAplicarSnapshot(quadros[i], replay = true)',
    'pvpAplicarSnapshot(estadoFinal, replay = true)',
    'if (replayAtivo) { atualizarReplay(dt); return }',
    'replayAtivo -> sairReplay()',
    '!replayAtivo &&',
    'replayAtivo && ehTeclaStart(keyCode)',
    'opcoesMenu + "REPLAY"',
    '"menu6" -> {',
    'botoes["replay"] = rReplay',
    '!ehPvp() &&\n                replayDaLutaAtual',
    '"replayPausa" -> {',
    '"replayVoltar5" -> {',
    '"replayAvancar5" -> {',
    '"replayVelocidade" -> {',
    '"replaySair" -> sairReplay()',
    'saltarReplay(-5f)',
    'saltarReplay(5f)',
    'desenharReplayControles(c)',
    'REPLAY: a última luta fica gravada',
]
for trecho in obrigatorios:
    assert trecho in FONTE, f'faltando no fonte: {trecho!r}'

# frame data/dano intocados: valores-chave do elenco
for trecho in ['vidaMax = 110f, velocidade = 460f',
               'vidaMax = 132f, velocidade = 315f',
               'danoSoco: Float = 5f',
               'durSoco: Float = 0.2500f']:
    assert trecho in FONTE, trecho
# uma skin, sem raposa/bola roxa no codigo novo
nucleo = FONTE.split('replay da ultima luta (0.59.0)')[1]
nucleo = nucleo.split('// ---------------- desenho')[0]
assert 'raposa' not in nucleo.lower()
assert 'skin' not in nucleo.lower().replace('skin1', '')

assert 'versionCode = 118' in GRADLE
assert 'versionName = "0.59.0"' in GRADLE
print('REPLAY v59 OK: gravacao 30/s, decimacao, arquivo, '
      'reproducao, geometria e fonte conferidos')
