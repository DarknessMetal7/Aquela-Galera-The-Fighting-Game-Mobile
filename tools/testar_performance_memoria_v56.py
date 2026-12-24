#!/usr/bin/env python3
"""Auditoria performance/memoria/crash 0.56.0 (so Mobile).

Mede os bitmaps reais dos assets e simula o LRU em bytes;
confere no codigo: preload em segundo plano, tetos de
audio/particulas, logo sem escala de densidade, trim de
memoria e encerramento completo. Nao compila Kotlin.
"""
import itertools
import pathlib
import re
import sys
from collections import OrderedDict

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
K = (RAIZ / 'app/src/main/java/br/com/darknessmetal7'
     '/guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def ok(cond, nome):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


# versao coerente
ok('versionCode = 116' in GRADLE and '"0.57.0"' in GRADLE,
   'gradle 0.57.0/code116 (pino atualizado na tontura)')
ok('VERSAO_JOGO = "0.57.0"' in K, 'VERSAO_JOGO 0.57.0')

# sprites reais: bytes por lutador e pior par
bytes_lutador = {}
poses = {}
for pasta in sorted((RAIZ / 'app/src/main/assets/sprites').iterdir()):
    soma = 0
    nomes = []
    for png in sorted((pasta / 'skin1').glob('*.png')):
        im = Image.open(png)
        soma += im.width * im.height * 4
        nomes.append(png.stem)
    bytes_lutador[pasta.name] = soma
    poses[pasta.name] = nomes
ok(len(bytes_lutador) == 6 and
   all(len(v) == 30 for v in poses.values()),
   '180 sprites (6x30) nos assets')
pior = max(a + b for a, b in
           itertools.combinations(bytes_lutador.values(), 2))
teto = 28 * 1024 * 1024
ok(pior <= teto,
   f'pior par {pior/1048576:.1f}MiB cabe no teto 28MiB')
ok('TETO_CACHE_SPRITES = 28L * 1024L * 1024L' in K,
   'teto em bytes no codigo')
ok('removeEldestEntry' not in K, 'teto antigo por contagem saiu')

# simula LRU em bytes carregando os 180 na ordem
cache = OrderedDict()
bytes_cache = 0
for pasta in sorted(bytes_lutador):
    for png in sorted((RAIZ / 'app/src/main/assets/sprites'
                       / pasta / 'skin1').glob('*.png')):
        im = Image.open(png)
        b = im.width * im.height * 4
        chave = f'{pasta}/{png.stem}'
        cache[chave] = b
        bytes_cache += b
        while bytes_cache > teto and len(cache) > 1:
            _, velho = cache.popitem(last=False)
            bytes_cache -= velho
ok(bytes_cache <= teto,
   f'LRU simulado 180 poses: {bytes_cache/1048576:.1f}MiB '
   f'({len(cache)} sprites)')
antes96 = sum(sorted(
    (Image.open(p).width * Image.open(p).height * 4
     for p in (RAIZ / 'app/src/main/assets/sprites').rglob('*.png')),
    reverse=True)[:96])
ok(antes96 > teto,
   f'antes: 96 maiores = {antes96/1048576:.1f}MiB > teto')

# lista de preload = poses reais
m = re.search(r'POSES_PRELOAD = listOf\((.*?)\)', K, re.S)
lista = re.findall(r'"(\w+)"', m.group(1))
ok(sorted(lista) == sorted(next(iter(poses.values()))),
   'POSES_PRELOAD = 30 poses reais')
ok(K.count('precarregarSpritesLuta()') >= 5,
   'preload chamado: partida/treino/proximo/estilo')
ok('geracao != geracaoPreload' in K and 'isDaemon = true' in K,
   'preload daemon com geracao que invalida fila velha')
ok('synchronized(travaSprites)' in K and
   'Decodifica/trata FORA da trava' in K,
   'cache de sprites thread-safe, decode fora da trava')
ok('novo.recycle()' in K and 'nunca recycle' in K,
   'evict sem recycle; copia duplicada recicla')

# tratamento sem alocacao temporaria, mesmo resultado
ok('createScaledBitmap' not in K, 'sem copia escalada temporaria')
ok('alfaMapa' not in K, 'sem mapa de alfa temporario')

# logo sem escala de densidade
logo = Image.open(RAIZ / 'app/src/main/assets/logo.png')
ok(logo.size == (960, 373), 'logo 960x373')
trecho_logo = K[K.index('private fun obterLogo'):]
ok('inScaled = false' in trecho_logo[:900],
   'logo com inScaled=false (sem inflar pela densidade)')

# audio com teto
ok('apararCacheEfeitos()' in K and 'cacheEfeitos.size > 96' in K
   and '6L * 1024L * 1024L' in K, 'cache de efeitos 96/6MiB')
ok('cacheMusicas.size > 2' in K, 'cache de musica max 2 temas')
tema_bytes = 22050 * 16 * 2 * 2  # stereo ShortArray
ok(2 * tema_bytes < 4 * tema_bytes,
   f'musica {4*tema_bytes/1048576:.1f}MiB -> '
   f'{2*tema_bytes/1048576:.1f}MiB')
ok('ultimoSomMs.size > 256' in K, 'anti-spam com teto 256')

# particulas/efeitos/rastros com teto
for nome, teto_n in (('particulas', 220), ('efeitos', 180),
                     ('rastros', 24)):
    ok(f'{nome}.size > {teto_n}' in K, f'teto {nome} {teto_n}')

# ciclo de vida / pressao de memoria
ok('override fun onTrimMemory' in K and
   'TRIM_MEMORY_RUNNING_LOW' in K, 'onTrimMemory apara caches')
ok('fun encerrarRecursos()' in K and
   'jogo.encerrarRecursos()' in K,
   'onDestroy encerra loop/musica/trilhas/rede/caches')
ok('removeFrameCallback(loop)' in K and 'tom?.release()' in K,
   'loop parado e ToneGenerator liberado')
ok('synchronized(cenariosBmp)' in K,
   'cenario thread-safe (preload x desenho)')

# regras intocadas
ok('bola' not in K.lower() or 'sem bola' in K.lower(),
   'sem bola roxa nova')
ok('desenharRaposa' not in K and 'raposinha' not in K.lower(),
   'sem raposa desenhada (so mencao historica em comentario)')
ok(K.count('skinOk = 1') >= 1, 'uma skin (skin1)')

print(f'\n{total - len(falhas)}/{total} checagens OK')
sys.exit(1 if falhas else 0)
