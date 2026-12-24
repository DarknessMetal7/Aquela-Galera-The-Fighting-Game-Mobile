#!/usr/bin/env python3
"""BLINDAGEM ANTI-CRASH/SAVE/PvP/REPLAY (Mobile 0.81.0).

Auditoria da maior lacuna dificil restante: os caminhos
que podiam FECHAR o app ou estourar memoria mesmo com o
jogo "pronto" -- contador de erros que nunca zerava,
onDraw/toque/controle fora da rede de seguranca, linha
PvP gigante lida inteira antes do teto, replay
descompactado inteiro antes da conferencia, uma chave
de opcoes com tipo estranho derrubando todas as outras
e recordes sem saneamento.

Espelhos executaveis dos algoritmos novos + asserts na
fonte + intocaveis. Sem Java/Kotlin local: nao e o APK.
"""
import gzip
import io
import pathlib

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


confere('versao 0.81.0 code 140',
        'versionCode = 140' in GRADLE and
        'versionName = "0.81.0"' in GRADLE and
        'VERSAO_JOGO = "0.81.0"' in KT)

# ---------- espelho: linha limitada (PvP/replay) ----------
class Fluxo:
    """Leitor char a char com pico de memoria guardada."""
    def __init__(self, texto):
        self.texto = texto
        self.i = 0

    def read(self):
        if self.i >= len(self.texto):
            return -1
        c = self.texto[self.i]
        self.i += 1
        return ord(c)


def ler_linha_limitada(fluxo, teto):
    """Espelho fiel de lerLinhaLimitada do Kotlin."""
    sb = []
    pico = 0
    descartando = False
    while True:
        c = fluxo.read()
        if c < 0:
            if not sb and not descartando:
                return None, pico
            return ''.join(sb), pico
        if c == ord('\n'):
            if descartando:
                return '', pico
            txt = ''.join(sb)
            return (txt[:-1] if txt.endswith('\r')
                    else txt), pico
        if not descartando:
            if len(sb) >= teto:
                descartando = True
                sb = []
            else:
                sb.append(chr(c))
                pico = max(pico, len(sb))


f = Fluxo('PING\nSNAP|abc\r\nINPUT 5')
linhas = []
while True:
    linha, _ = ler_linha_limitada(f, 8192)
    if linha is None:
        break
    linhas.append(linha)
confere('linhas normais + CRLF + ultima sem quebra',
        linhas == ['PING', 'SNAP|abc', 'INPUT 5'],
        str(linhas))

# flood: 5 milhoes de chars sem quebra, depois PING
f = Fluxo('X' * 5_000_000 + '\nPING\n')
linha, pico = ler_linha_limitada(f, 8192)
linha2, _ = ler_linha_limitada(f, 8192)
confere('linha gigante descartada sem guardar',
        linha == '' and pico <= 8192, f'pico={pico}')
confere('depois do flood a proxima linha vem limpa',
        linha2 == 'PING')

# fronteira exata do teto
f = Fluxo('A' * 8192 + '\n' + 'B' * 8193 + '\n')
a, _ = ler_linha_limitada(f, 8192)
b, _ = ler_linha_limitada(f, 8192)
confere('8192 passa, 8193 descarta',
        len(a) == 8192 and b == '')
f = Fluxo('')
confere('fluxo vazio = fim (null)',
        ler_linha_limitada(f, 8192)[0] is None)
f = Fluxo('Y' * 99999)  # gigante sem quebra ate o EOF
linha, pico = ler_linha_limitada(f, 8192)
confere('gigante ate o EOF nao guarda nem trava',
        linha == '' and pico <= 8192 and
        ler_linha_limitada(f, 8192)[0] is None)

# ---------- espelho: replay em fluxo com tetos ----------
def carregar_replay_espelho(dados_gz):
    """Mesmos tetos do Kotlin: linha 8192, 12000 quadros,
    12M chars, cabecalho RFREPLAY1, minimo 30 quadros.
    Devolve (ok, quadros_lidos_antes_de_parar)."""
    bruto = gzip.GzipFile(fileobj=io.BytesIO(dados_gz))
    fluxo = Fluxo(bruto.read().decode('utf-8',
                                      errors='replace'))
    # nota: o espelho le o texto ja decodificado so pra
    # simular a logica; o teto que importa aqui e o de
    # quadros/chars durante a leitura linha a linha
    primeira, _ = ler_linha_limitada(fluxo, 8192)
    if not primeira:
        return False, 0
    cab = primeira.split('|')
    if len(cab) < 10 or cab[0] != 'RFREPLAY1':
        return False, 0
    quadros = 0
    total_chars = len(primeira)
    while True:
        linha, _ = ler_linha_limitada(fluxo, 8192)
        if linha is None:
            break
        if linha == '':
            return False, quadros
        total_chars += len(linha)
        if quadros >= 12000 or total_chars > 12_000_000:
            return False, quadros
        if not linha.startswith('SNAP|'):
            return False, quadros
        quadros += 1
    return quadros >= 30, quadros


def gz(texto):
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode='wb') as g:
        g.write(texto.encode())
    return buf.getvalue()


cab = 'RFREPLAY1|2|0|1|1|0|0|0|1|teste|1\n'
ok, n = carregar_replay_espelho(
    gz(cab + 'SNAP|x\n' * 40))
confere('replay valido carrega', ok and n == 40)
ok, n = carregar_replay_espelho(
    gz(cab + 'SNAP|x\n' * 10))
confere('replay curto demais recusado', not ok)
# bomba: arquivo pequeno, descompactado gigante
bomba = gz(cab + 'SNAP|' + 'A' * 1000 + '\n' * 1 +
           ('SNAP|' + 'A' * 500 + '\n') * 30000)
ok, n = carregar_replay_espelho(bomba)
confere('bomba de descompactacao para no teto',
        not ok and n <= 12000,
        f'gz={len(bomba)}B parou em {n} quadros')
ok, n = carregar_replay_espelho(
    gz('RFREPLAY9|2|0|1|1|0|0|0|1|x|1\n' +
       'SNAP|x\n' * 40))
confere('cabecalho desconhecido recusado', not ok)
ok, n = carregar_replay_espelho(
    gz(cab + 'SNAP|x\n' * 35 + 'LIXO\n'))
confere('quadro invalido no meio recusa tudo',
        not ok)

# ---------- espelho: opcoes isoladas por chave ----------
class PrefsFalsas:
    def __init__(self, dados):
        self.dados = dados

    def get_int(self, chave, padrao):
        v = self.dados.get(chave, padrao)
        if not isinstance(v, int) or isinstance(v, bool):
            raise TypeError('ClassCast')
        return v

    def get_bool(self, chave, padrao):
        v = self.dados.get(chave, padrao)
        if not isinstance(v, bool):
            raise TypeError('ClassCast')
        return v


def carregar_espelho(prefs):
    def ler_int(c, p):
        try:
            return prefs.get_int(c, p)
        except Exception:
            return p

    def ler_bool(c, p):
        try:
            return prefs.get_bool(c, p)
        except Exception:
            return p
    return {
        'tempo': ler_int('op_tempo', 60),
        'dificuldade': ler_int('op_dificuldade', 1),
        'som': ler_bool('op_som', True),
        'cenario': ler_int('op_cenario', 0),
        'flash': ler_int('op_acess_flash', 0),
    }


# op_tempo corrompido (texto) nao derruba o resto
r = carregar_espelho(PrefsFalsas({
    'op_tempo': 'sessenta', 'op_dificuldade': 2,
    'op_som': False, 'op_cenario': 4,
    'op_acess_flash': 2}))
confere('uma chave ruim cai sozinha no padrao',
        r == {'tempo': 60, 'dificuldade': 2,
              'som': False, 'cenario': 4, 'flash': 2},
        str(r))
r = carregar_espelho(PrefsFalsas({'op_som': 1}))
confere('bool com tipo errado cai no padrao',
        r['som'] is True)

# ---------- espelho: recordes saneados ----------
def sanear_recordes(salvo):
    if not salvo or len(salvo) > 4096:
        return []
    saida = []
    for parte in salvo.split(';'):
        campos = parte.split('|')
        if len(campos) == 3:
            try:
                pontos = max(0, min(99_999_999,
                                    int(campos[1])))
            except ValueError:
                continue
            iniciais = ''.join(
                c for c in campos[0]
                if c.isalnum())[:3]
            lutador = campos[2].replace(
                '|', '/').replace(';', '/')[:16]
            if iniciais:
                saida.append((iniciais, pontos,
                              lutador or '-'))
    return saida


r = sanear_recordes(
    'DAR|30000|DARKNESS;XX|Y|999999999999|'
    'NOME|COM|SEPARADOR;PIU|-500|PIU;'
    '|123|SEM INICIAIS;MUS|abc|MUSHI')
confere('recordes: valido fica, estranho sanea',
        r[0] == ('DAR', 30000, 'DARKNESS') and
        ('PIU', 0, 'PIU') in r and
        all(len(x[0]) <= 3 and '|' not in x[2] and
            ';' not in x[2] for x in r), str(r))
confere('recordes: texto gigante ignorado',
        sanear_recordes('A|1|B;' * 2000) == [])
# ida e volta: gravar saneado e reler nao corrompe
gravado = ';'.join(f'{a}|{p}|{l}' for a, p, l in r)
confere('recordes: regravacao estavel',
        sanear_recordes(gravado) == r)

# ---------- espelho: contador de erros consecutivos ----------
class RedeSeguranca:
    def __init__(self):
        self.seguidos = [0, 0, 0]
        self.voltou_titulo = 0

    def erro(self, fonte):
        self.seguidos[fonte] += 1
        if self.seguidos[fonte] >= 30:
            self.seguidos[fonte] = 0
            self.voltou_titulo += 1

    def sucesso(self, fonte):
        self.seguidos[fonte] = 0


rede = RedeSeguranca()
# 200 erros esporadicos recuperados: nunca volta
for _ in range(200):
    rede.erro(0)
    rede.sucesso(0)
    rede.erro(1)
    rede.sucesso(1)
confere('erro esporadico recuperado nao expulsa',
        rede.voltou_titulo == 0)
# 30 seguidos na mesma fonte: volta uma vez
for _ in range(30):
    rede.erro(1)
confere('30 seguidos voltam pro titulo',
        rede.voltou_titulo == 1)
# fontes independentes: sucesso do desenho nao mascara
# atualizar quebrado, e vice-versa
rede = RedeSeguranca()
for _ in range(29):
    rede.erro(0)
    rede.sucesso(1)
confere('fontes independentes (29 nao volta)',
        rede.voltou_titulo == 0)
rede.erro(0)
confere('30o seguido da fonte volta',
        rede.voltou_titulo == 1)

# ---------- espelho: fila de envio PvP ----------
def enviar_espelho(fila, linha):
    estado = linha.startswith(('SNAP|', 'SEL ',
                                'INPUT '))
    if linha.startswith('SNAP|'):
        fila[:] = [x for x in fila
                   if not x.startswith('SNAP|')]
    elif linha.startswith('SEL '):
        fila[:] = [x for x in fila
                   if not x.startswith('SEL ')]
    if estado and len(fila) >= 96:
        return
    controle = linha.startswith(
        ('HELLO', 'START ', 'PAUSA', 'DENOVO'))
    if not controle and len(fila) >= 512:
        return
    if linha == 'PING' and len(fila) >= 96:
        return
    fila.append(linha)


fila = []
for i in range(5000):  # amigo travado, ACT sem parar
    enviar_espelho(fila, 'ACT 1')
confere('fila PvP tem teto total', len(fila) == 512,
        str(len(fila)))
enviar_espelho(fila, 'PAUSA 1')
confere('controle nunca cai mesmo com fila cheia',
        fila[-1] == 'PAUSA 1')
fila = ['ACT 1'] * 200
enviar_espelho(fila, 'PING')
confere('PING nao acumula em fila cheia',
        'PING' not in fila)

# ---------- asserts na fonte ----------
confere('sem readLine/readLines sem teto',
        '.readLine()' not in KT and
        '.readLines()' not in KT and
        'lerLinhaLimitada(entrada,' in KT and
        'lerLinhaLimitada(r,' in KT)
confere('contador antigo que nunca zerava sumiu',
        'errosQuadro' not in KT and
        'errosAtualizarSeguidos = 0' in KT and
        'errosDesenharSeguidos = 0' in KT and
        'errosEntradaSeguidos = 0' in KT)
confere('volta ao titulo fora do desenho',
        'voltarTituloPendente' in KT)
confere('toque/controle/eixo/voltar protegidos',
        'onTouchEventJogo(event)' in KT and
        'teclaFisicaJogo(keyCode' in KT and
        'eixoAnalogicoJogo(x, y, hatX, hatY)' in KT and
        'voltarAndroidJogo()' in KT)
confere('opcoes isoladas por chave',
        'fun lerInt(chave: String' in KT and
        'fun lerBool(chave: String' in KT and
        'fun lerTexto(chave: String)' in KT and
        'prefs.getInt("op_' not in KT)
confere('replay: volatile + trava + copia',
        '@Volatile private var replayQuadrosSalvos' in KT
        and 'synchronized(travaSalvarReplay)' in KT and
        'ArrayList(replayQuadrosSalvos)' in KT)
confere('tremor sem NaN',
        'tremorDur.coerceAtLeast(0.01f)' in KT and
        '!amplitude.isFinite()' in KT)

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

print(f'\n{total - len(falhas)}/{total} passaram')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
