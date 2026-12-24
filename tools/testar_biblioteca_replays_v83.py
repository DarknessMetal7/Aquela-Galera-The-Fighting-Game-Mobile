#!/usr/bin/env python3
"""BIBLIOTECA DE REPLAYS (Mobile 0.83.0).

Era a lacuna: so a ultima luta ficava guardada e cada
luta nova apagava a anterior. Agora um arquivo por
luta em filesDir/replays/ (ate 12 / 64MB, fixado com
estrela nao sai sozinho, recem-salvo nunca e o
apagado), MENU > REPLAYS lista/assiste/fixa/apaga com
confirmacao, e o ultimo-replay.gz antigo migra.

Espelho executavel da varredura/poda/paginacao com
arquivos gzip de verdade + asserts na fonte +
intocaveis. Sem Java/Kotlin local: nao e o APK.
"""
import gzip
import pathlib
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.83.0 code 142',
        'versionCode = 142' in GRADLE and
        'versionName = "0.83.0"' in GRADLE and
        'VERSAO_JOGO = "0.83.0"' in KT)

MAX_N = 12
MAX_BYTES = 64_000_000
POR_PAGINA = 5


# ---------- espelho da varredura/poda ----------
def ler_resumo(arq):
    """Igual lerResumoReplay: cabecalho + contagem."""
    try:
        if not arq.exists() or not (1 <= arq.stat().st_size
                                    <= 8_000_000):
            return None
        with gzip.open(arq, 'rt', encoding='utf-8') as r:
            primeira = r.readline(8193)
            if not primeira or len(primeira) > 8192:
                return None
            cab = primeira.rstrip('\n').split('|')
            if len(cab) < 10 or cab[0] != 'RFREPLAY1':
                return None
            quadros = 0
            total_chars = len(primeira)
            for linha in r:
                if len(linha) > 8192:
                    return None
                total_chars += len(linha)
                quadros += 1
                if quadros > 12000 or total_chars > 12_000_000:
                    return None
            if quadros < 30:
                return None
            intervalo = max(1, min(16, int(cab[1])
                                   if cab[1].isdigit() else 2))
            return {
                'nome': arq.name,
                'rotulo': (cab[9][:80] or 'Luta guardada'),
                'epoch': int(cab[2]) if cab[2].isdigit() else 0,
                'duracao': quadros * intervalo / 60.0,
                'bytes': arq.stat().st_size,
                'favorito': pathlib.Path(
                    str(arq) + '.fav').exists(),
            }
    except Exception:
        return None


def escanear(pasta, legado, protegido=''):
    """Igual escanearBibliotecaReplays (migra, remove
    corrompido, ordena, poda)."""
    pasta.mkdir(parents=True, exist_ok=True)
    if legado.exists():
        destino = pasta / f'replay-{int(legado.stat().st_mtime * 1000)}-legado.gz'
        n = 0
        while destino.exists() and n < 50:
            n += 1
            destino = pasta / f'replay-{int(legado.stat().st_mtime * 1000)}-legado{n}.gz'
        legado.rename(destino)
    removidos = 0
    lista = []
    for arq in pasta.glob('replay-*.gz'):
        item = ler_resumo(arq)
        if item is None:
            arq.unlink(missing_ok=True)
            pathlib.Path(str(arq) + '.fav').unlink(
                missing_ok=True)
            removidos += 1
        else:
            lista.append(item)
    lista.sort(key=lambda i: (i['epoch'], i['nome']),
               reverse=True)
    while len(lista) > MAX_N or \
            sum(i['bytes'] for i in lista) > MAX_BYTES:
        vitima = next((i for i in reversed(lista)
                       if not i['favorito']
                       and i['nome'] != protegido), None)
        if vitima is None:
            break
        (pasta / vitima['nome']).unlink(missing_ok=True)
        lista.remove(vitima)
    return lista, removidos


def gravar(pasta, nome, epoch, quadros=90, intervalo=2,
           rotulo='DARKNESS × ALEX · VS CPU 1 VS 1',
           campo11=True, favorito=False):
    cab = (f'RFREPLAY1|{intervalo}|{epoch}|1|1|0|0|0|1|'
           f'{rotulo}|1' + (f'|{quadros}' if campo11 else ''))
    with gzip.open(pasta / nome, 'wt',
                   encoding='utf-8') as w:
        w.write(cab + '\n')
        for i in range(quadros):
            w.write(f'snapshot-{i}\n')
    if favorito:
        pathlib.Path(str(pasta / nome) + '.fav').touch()


with tempfile.TemporaryDirectory() as td:
    base = pathlib.Path(td)
    pasta = base / 'replays'
    pasta.mkdir()
    legado = base / 'ultimo-replay.gz'

    # migracao do arquivo antigo
    gravar(base, 'ultimo-replay.gz', 1000, campo11=False)
    lista, rem = escanear(pasta, legado)
    confere('legado migra pra biblioteca',
            len(lista) == 1 and not legado.exists() and
            lista[0]['nome'].endswith('-legado.gz'))
    confere('cabecalho antigo sem campo 11 le igual',
            lista[0]['duracao'] == 90 * 2 / 60.0,
            f"{lista[0]['duracao']}s")
    lista2, _ = escanear(pasta, legado)
    confere('migracao nao duplica na 2a leitura',
            len(lista2) == 1)

    # enche ate 13: sai a mais antiga nao fixada
    for i in range(12):
        gravar(pasta, f'replay-{2000 + i}-x.gz', 2000 + i)
    lista, _ = escanear(pasta, legado,
                        protegido='replay-2011-x.gz')
    nomes = [i['nome'] for i in lista]
    confere('teto de 12 guardados', len(lista) == 12)
    confere('mais antiga sai, recem-salva fica',
            'replay-2011-x.gz' in nomes and
            not any(n.endswith('-legado.gz') for n in nomes))
    confere('ordem da mais nova pra mais antiga',
            lista[0]['epoch'] == 2011 and
            lista[-1]['epoch'] == 2000)

    # fixada nao sai sozinha
    pathlib.Path(str(pasta / 'replay-2000-x.gz')
                 + '.fav').touch()
    gravar(pasta, 'replay-3000-x.gz', 3000)
    lista, _ = escanear(pasta, legado,
                        protegido='replay-3000-x.gz')
    nomes = [i['nome'] for i in lista]
    confere('fixada sobrevive, proxima antiga sai',
            'replay-2000-x.gz' in nomes and
            'replay-2001-x.gz' not in nomes and
            len(lista) == 12)

    # todas fixadas + nova: passa do teto, nada some
    for item in lista:
        pathlib.Path(str(pasta / item['nome'])
                     + '.fav').touch()
    gravar(pasta, 'replay-4000-x.gz', 4000)
    lista, _ = escanear(pasta, legado,
                        protegido='replay-4000-x.gz')
    confere('todas fixadas: biblioteca passa do teto',
            len(lista) == 13 and
            'replay-4000-x.gz' in
            [i['nome'] for i in lista])

    # corrompido/curto sai da lista de verdade
    (pasta / 'replay-5000-x.gz').write_bytes(b'nao e gzip')
    gravar(pasta, 'replay-5001-x.gz', 5001, quadros=10)
    lista, rem = escanear(pasta, legado)
    confere('corrompido e curto removidos com contagem',
            rem == 2 and
            not (pasta / 'replay-5000-x.gz').exists() and
            not (pasta / 'replay-5001-x.gz').exists())

# teto de bytes (espelho puro da poda)
def podar(lista, protegido=''):
    lista = sorted(lista, key=lambda i: i['epoch'],
                   reverse=True)
    while len(lista) > MAX_N or \
            sum(i['bytes'] for i in lista) > MAX_BYTES:
        vitima = next((i for i in reversed(lista)
                       if not i['favorito']
                       and i['nome'] != protegido), None)
        if vitima is None:
            break
        lista.remove(vitima)
    return lista


grandes = [{'nome': f'r{i}', 'epoch': i,
            'bytes': 10_000_000, 'favorito': False}
           for i in range(8)]
podada = podar(grandes, protegido='r7')
confere('teto 64MB poda as mais antigas',
        len(podada) == 6 and podada[0]['nome'] == 'r7' and
        podada[-1]['nome'] == 'r2')
so_protegida = [{'nome': 'nova', 'epoch': 9,
                 'bytes': 70_000_000, 'favorito': False}]
confere('recem-salva nunca e a apagada',
        len(podar(so_protegida, protegido='nova')) == 1)

# paginacao 5/pagina + clamp (igual ao desenho)
def paginas(n):
    return max(1, (n + POR_PAGINA - 1) // POR_PAGINA)


confere('paginacao 0/5/12/13',
        [paginas(n) for n in (0, 5, 12, 13)] == [1, 1, 3, 3])
confere('ultima pagina de 12 tem 2 itens',
        12 - 2 * POR_PAGINA == 2)

# ordem dos prefixos no apertar: Sim/Nao ANTES de Apagar
ordem = ['replayApagarSim', 'replayApagarNao',
         'replayFixar', 'replayApagar', 'replayItem']
def rota(nome):
    return next(p for p in ordem if nome.startswith(p))
confere('confirmacao nao cai no apagar simples',
        rota('replayApagarSim3') == 'replayApagarSim' and
        rota('replayApagar3') == 'replayApagar' and
        rota('replayItem0') == 'replayItem')

# ---------- asserts na fonte ----------
for nome, trecho in [
        ('tela nova no enum', 'REPLAYS } // 0.83.0'),
        ('menu REPLAYS', 'opcoesMenu + "REPLAYS"'),
        ('descricao do menu', '"suas lutas guardadas"'),
        ('pasta da biblioteca', 'File(context.filesDir, "replays")'),
        ('tetos 12/64MB/5',
         'MAX_REPLAYS_BIBLIOTECA = 12'),
        ('teto bytes', 'MAX_BYTES_BIBLIOTECA = 64_000_000L'),
        ('arquivo novo por luta', '"replay-$epoch-"'),
        ('tmp unico atomico', 'nome + ".tmp"'),
        ('campo aditivo 11', 'quadros.size // 0.83.0 campo aditivo 11'),
        ('migracao legado', '"-legado.gz")'),
        ('poda protege fixado/recem',
         'it.nomeArquivo != protegido'),
        ('corrompido sai com aviso',
         'replay corrompido saiu da lista'),
        ('assistir valida quadro',
         'pvpSnapshotValido('),
        ('sair volta pra biblioteca',
         'tela = Tela.REPLAYS'),
        ('confirmar apagar na linha',
         '"Apagar esse replay pra "'),
        ('voltar cancela confirmacao',
         'replayConfirmarApagar\n                    != null'),
        ('apagar limpa memoria',
         'replayQuadrosSalvos = emptyList()'),
        ('estrela marcador .fav', '".fav")'),
        ('TalkBack biblioteca',
         '"Biblioteca de replays, "'),
        ('foco inicial item 0', '"replayItem0"'),
        ('COMANDOS ensina', 'REPLAYS: cada luta fechada'),
        ('desenho da tela',
         'Tela.REPLAYS -> desenharBibliotecaReplays(canvas)'),
        ('sem attract na biblioteca',
         'Tela.MENU, Tela.FORMATO -> {'),
]:
    confere(nome, trecho in KT)

# ---------- intocaveis ----------
sprites = list((RAIZ / 'app/src/main/assets/sprites')
               .glob('*/skin1/*.png'))
confere('180 sprites aprovados, 1 skin',
        len(sprites) == 180, str(len(sprites)))
confere('logo presente',
        (RAIZ / 'app/src/main/assets/logo.png').exists())
confere('Darkness penultimo + Assombrado chefao',
        'PENULTIMA' in KT and 'ASSOMBRADO' in KT)
confere('sem raposa no elenco/assets',
        '"RAPOSA"' not in KT and
        not (RAIZ / 'app/src/main/assets/sprites/'
             'raposa').exists())
confere('esquiva 0.82.0 intacta',
        'tentarConverterEvasao' in KT)

print(f'\n{total - len(falhas)}/{total} passaram')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
