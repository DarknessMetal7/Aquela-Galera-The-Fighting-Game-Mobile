#!/usr/bin/env python3
"""Auditoria dos CONTROLES CONFIGURAVEIS Mobile 0.70.0
(fisico + toque, paridade de espirito com o 3DS 0.52.0):
OPCOES em 3 paginas (GERAL/CONTROLES/TOQUE); 6 acoes
(Soco/Garra, Chute, Especial, Provocacao, Empurrao CD,
Modo MAX) em permutacao de X/Y/B/A/R1/L1 (padrao nessa
ordem, R1=Empurrao e L1=MAX novos), girar troca com
quem tinha o botao (nunca duplica); aliases espelham o
slot (J/Espaco=X, K=Y, L=B, U/SELECT=A, R2=R1, L2=L1);
analogico Desligado/Normal 0,35/Sensivel 0,22/Duro
0,50 com hat sempre; toque em permutacao das 4
posicoes aprovadas + tamanho 0,88/1,00/1,12; menus
seguem A/B fisicos; PvP manda ACT 10/9 de sempre;
mapa salvo validado como permutacao. Espelha em
Python a permutacao (todas as giradas), os aliases, a
zona morta, a geometria do toque e a navegacao de
foco das paginas, alem dos asserts no fonte."""
import itertools
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
K = (RAIZ / 'app/src/main/java/br/com/darknessmetal7'
     '/guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def ok(cond, nome):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


# --- espelho do girarMapa (troca com quem tinha) ---
def girar(mapa, acao):
    mapa = list(mapa)
    atual = mapa[acao]
    proximo = (atual + 1) % len(mapa)
    outra = mapa.index(proximo)
    mapa[acao] = proximo
    mapa[outra] = atual
    return mapa


# toda permutacao inicial x toda acao: continua
# permutacao, so 2 posicoes mudam, girar len vezes volta
for n in (6, 4):
    todas_ok = True
    for perm in itertools.permutations(range(n)):
        for acao in range(n):
            novo = girar(perm, acao)
            if sorted(novo) != list(range(n)):
                todas_ok = False
            if sum(1 for a, b in zip(perm, novo)
                   if a != b) != 2:
                todas_ok = False
            # girar n vezes devolve a ACAO ao slot
            # inicial (as outras giram entre si)
            volta = perm
            for _ in range(n):
                volta = girar(volta, acao)
            if volta[acao] != perm[acao]:
                todas_ok = False
    ok(todas_ok,
       f'permutacao de {n}: toda girada troca 2, '
       'nunca duplica e a acao volta ao slot')

padrao = [0, 1, 2, 3, 4, 5]  # X Y B A R1 L1
ok(girar(padrao, 0) == [1, 0, 2, 3, 4, 5],
   'girar Soco: X->Y e Chute herda o X (troca)')
ok(girar(padrao, 5) == [5, 1, 2, 3, 4, 0],
   'girar Modo MAX: L1->X (volta circular) e Soco herda L1')

# --- espelho dos aliases por slot ---
SLOTS = {'X': 0, 'J': 0, 'ESPACO': 0, 'Y': 1, 'K': 1,
         'B': 2, 'L': 2, 'A': 3, 'U': 3, 'SELECT': 3,
         'R1': 4, 'R2': 4, 'L1': 5, 'L2': 5}
ACOES = ['soco', 'chute', 'especial', 'taunt',
         'empurrao', 'max']


def acao_da_tecla(tecla, mapa):
    return ACOES[mapa.index(SLOTS[tecla])]


ok([acao_da_tecla(t, padrao) for t in
    ('X', 'Y', 'B', 'A', 'R1', 'L1')] == ACOES,
   'padrao X/Y/B/A/R1/L1 = soco/chute/especial/taunt/'
   'empurrao/max')
ok(acao_da_tecla('J', padrao) == 'soco'
   and acao_da_tecla('ESPACO', padrao) == 'soco'
   and acao_da_tecla('K', padrao) == 'chute'
   and acao_da_tecla('L', padrao) == 'especial'
   and acao_da_tecla('U', padrao) == 'taunt'
   and acao_da_tecla('SELECT', padrao) == 'taunt'
   and acao_da_tecla('R2', padrao) == 'empurrao'
   and acao_da_tecla('L2', padrao) == 'max',
   'aliases padrao espelham o slot (R2=Empurrao, L2=MAX)')
# remapeou Soco pro R1 (girando 4x): J/Espaco vao junto
mapa = padrao
for _ in range(4):
    mapa = girar(mapa, 0)
ok(mapa[0] == 4 and acao_da_tecla('R1', mapa) == 'soco'
   and acao_da_tecla('R2', mapa) == 'soco'
   and acao_da_tecla('X', mapa) != 'soco'
   and acao_da_tecla('J', mapa)
   == acao_da_tecla('X', mapa)
   == acao_da_tecla('ESPACO', mapa),
   'remapear vale pros aliases: Soco no R1/R2 e '
   'X/J/Espaco juntos na acao que herdou o slot')

# --- espelho da validacao do mapa salvo ---
def permutacao_valida(texto, n):
    if texto is None:
        return None
    try:
        partes = [int(p) for p in texto.split(',')]
    except ValueError:
        return None
    if (len(partes) != n
            or any(p not in range(n) for p in partes)
            or len(set(partes)) != n):
        return None
    return partes


ok(permutacao_valida('5,4,3,2,1,0', 6) == [5, 4, 3, 2, 1, 0],
   'mapa salvo valido volta como ficou')
for ruim in ('0,0,2,3,4,5', '0,1,2,3,4,6', '0,1,2,3,4',
             '0,1,2,3,4,5,0', 'a,b,c', '', None,
             '0,1,2,3,4,-1'):
    ok(permutacao_valida(ruim, 6) is None,
       f'mapa salvo invalido cai no padrao: {ruim!r}')
ok(permutacao_valida('3,2,1,0', 4) == [3, 2, 1, 0]
   and permutacao_valida('0,1,2,4', 4) is None,
   'mapa de toque valida com n=4')

# --- espelho da zona morta configuravel ---
def dirs_analogico(x, y, opcao, hat_x=0.0, hat_y=0.0):
    zona = {2: 0.22, 3: 0.50}.get(opcao, 0.35)
    ax = hat_x if abs(hat_x) > 0.5 else (0.0 if opcao == 0
                                          else x)
    ay = hat_y if abs(hat_y) > 0.5 else (0.0 if opcao == 0
                                          else y)
    dirs = set()
    if ax < -zona:
        dirs.add('esq')
    elif ax > zona:
        dirs.add('dir')
    if ay < -zona:
        dirs.add('cima')
    elif ay > zona:
        dirs.add('baixo')
    return dirs


ok(dirs_analogico(0.30, 0, 1) == set()
   and dirs_analogico(0.36, 0, 1) == {'dir'},
   'analogico Normal: zona morta 0,35 (a de sempre)')
ok(dirs_analogico(0.23, 0, 2) == {'dir'}
   and dirs_analogico(0.21, 0, 2) == set(),
   'analogico Sensivel: zona morta 0,22')
ok(dirs_analogico(0.49, 0, 3) == set()
   and dirs_analogico(0.51, 0, 3) == {'dir'},
   'analogico Duro: zona morta 0,50')
ok(dirs_analogico(1.0, 1.0, 0) == set()
   and dirs_analogico(0, 0, 0, hat_x=-1) == {'esq'},
   'analogico Desligado ignora o stick, hat continua')
ok(dirs_analogico(0.8, 0.8, 2) == {'dir', 'baixo'},
   'diagonal de 8 vias continua no Sensivel')

# --- geometria do toque (posicoes aprovadas) ---
POSICOES = [(690, 424, 40), (795, 424, 40),
            (900, 424, 40), (480, 472, 34)]
for escala, nome in ((0.88, 'Pequeno'), (1.0, 'Normal'),
                     (1.12, 'Grande')):
    dentro = all(0 <= cx - r * escala
                 and cx + r * escala <= 960
                 and cy + r * escala <= 540
                 for cx, cy, r in POSICOES)
    ok(dentro, f'toque {nome}: botoes dentro da tela '
               '960x540 em qualquer posicao')
    # fileira: circulos visuais nao se sobrepoem
    sem_sobrepor = all(
        POSICOES[i + 1][0] - POSICOES[i][0]
        >= (POSICOES[i][2] + POSICOES[i + 1][2]) * escala
        for i in range(2))
    ok(sem_sobrepor,
       f'toque {nome}: circulos da fileira nao sobrepoem')

# --- navegacao de foco das paginas de OPCOES ---
def centro(r):
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)


def navegar(cands, atual, dir_):
    cx, cy = centro(cands[atual])

    def custo(o):
        dx, dy = centro(o)[0] - cx, centro(o)[1] - cy
        if dir_ == 'dir':
            return dx + 2.5 * abs(dy) if dx > 4 else None
        if dir_ == 'esq':
            return -dx + 2.5 * abs(dy) if dx < -4 else None
        if dir_ == 'baixo':
            return dy + 2.5 * abs(dx) if dy > 4 else None
        return -dy + 2.5 * abs(dx) if dy < -4 else None

    opcoes = [(custo(r), nome) for nome, r in cands.items()
              if nome != atual and custo(r) is not None]
    if opcoes:
        return min(opcoes)[1]
    def borda(item):
        nome, r = item
        ox, oy = centro(r)
        if dir_ == 'baixo':
            return oy + 2.5 * abs(ox - cx)
        if dir_ == 'cima':
            return -oy + 2.5 * abs(ox - cx)
        if dir_ == 'dir':
            return ox + 2.5 * abs(oy - cy)
        return -ox + 2.5 * abs(oy - cy)
    return min((i for i in cands.items() if i[0] != atual),
               key=borda)[0]


for prefixo, qtd in (('opcao', 8), ('controle', 8),
                     ('toque', 6)):
    cands = {f'{prefixo}{i}': (170, 108 + i * 40, 790,
                                144 + i * 40)
             for i in range(qtd)}
    cands['opcoesAnterior'] = (170, 432, 360, 466)
    cands['opcoesProxima'] = (600, 432, 790, 466)
    cands['voltar'] = (375, 489, 585, 535)
    alcancados, fila = {f'{prefixo}0'}, [f'{prefixo}0']
    while fila:
        a = fila.pop()
        for d in ('esq', 'dir', 'cima', 'baixo'):
            b = navegar(cands, a, d)
            if b not in alcancados:
                alcancados.add(b)
                fila.append(b)
    ok(alcancados == set(cands),
       f'pagina {prefixo}: tudo alcancavel pelo '
       'direcional (linhas, ANTERIOR/PRÓXIMA, VOLTAR)')
    ok(navegar(cands, f'{prefixo}0', 'baixo')
       == f'{prefixo}1',
       f'pagina {prefixo}: baixo desce uma linha')

# --- asserts no fonte ---
for trecho, nome in [
        ('private val mapaFisico = intArrayOf(0, 1, 2, 3, 4, 5)',
         'mapa fisico padrao X/Y/B/A/R1/L1'),
        ('private val mapaToque = intArrayOf(0, 1, 2, 3)',
         'mapa de toque padrao'),
        ('private fun girarMapa(mapa: IntArray, acao: Int)',
         'girar troca com quem tinha (permutacao)'),
        ('private fun slotDaTecla(keyCode: Int): Int?',
         'tecla vira slot antes da acao'),
        ('KeyEvent.KEYCODE_BUTTON_R2 -> 4',
         'R2 espelha o slot do R1'),
        ('KeyEvent.KEYCODE_BUTTON_L2 -> 5',
         'L2 espelha o slot do L1'),
        ('val acao = mapaFisico.indexOf(slot)',
         'acao resolvida pelo mapa remapeavel'),
        ('"empurrao", "max" -> {',
         'atalhos entram no apertar da luta'),
        ('"ACT 10" else "ACT 9"',
         'PvP convidado manda ACT 10/9 de sempre'),
        ('tentarConverterEmpurraoCD(',
         'atalho do Empurrao converte no startup'),
        ('bufferTipo = 12', 'buffer de 8f do Empurrao'),
        ('if (nome == "max") { atacar(j1, 9); return }',
         'buffer do MAX ativa sem agachar'),
        ('fun permutacaoValida(texto: String?,',
         'mapa salvo validado como permutacao'),
        ('"op_mapa_fisico"', 'mapa fisico salvo no aparelho'),
        ('"op_mapa_toque"', 'mapa de toque salvo'),
        ('"op_analogico"', 'analogico salvo'),
        ('"op_tamanho_toque"', 'tamanho do toque salvo'),
        ('2 -> 0.22f; 3 -> 0.50f; else -> 0.35f',
         'zonas mortas 0,22/0,50/0,35'),
        ('else if (analogicoOpcao == 0) 0f else x',
         'analogico desligado ignora o stick'),
        ('val posicoes = arrayOf(',
         'posicoes aprovadas do toque mantidas'),
        ('0 -> 0.88f; 2 -> 1.12f; else -> 1f',
         'tamanhos de toque 0,88/1,00/1,12'),
        ('botaoRedondo(c, acoesControle[acao],',
         'rotulo/cor seguem a acao na posicao girada'),
        ('"controle$i", nomesAcoesControle[i],',
         'pagina CONTROLES lista as 6 acoes'),
        ('"toque$i", nomesAcoesControle[i],',
         'pagina TOQUE lista as 4 acoes'),
        ('botoes["opcoesProxima"]', 'botao PROXIMA pagina'),
        ('botoes["opcoesAnterior"]', 'botao ANTERIOR pagina'),
        ('paginaOpcoes = 0', 'OPCOES abre na pagina 1'),
        ('nomesBotoesFisicos[mapaFisico[0]]',
         'COMANDOS mostra o botao atual do Soco'),
        ('nomesBotoesFisicos[mapaFisico[5]]',
         'COMANDOS mostra o botao atual do MAX'),
        ('menus seguem A confirma · B volta, mesmo remapeando tudo',
         'rodape avisa menus fisicos sem tranca'),
        ('Empurrão CD e Modo MAX no toque: SOCO+CHUTE · BAIXO+TAUNT',
         'rodape do toque ensina os combos'),
        # menus fisicos intactos (sem tranca)
        ('keyCode == KeyEvent.KEYCODE_BUTTON_A ||',
         'A fisico confirma nos menus'),
        ('keyCode == KeyEvent.KEYCODE_BUTTON_B ||',
         'B fisico volta nos menus'),
        # intocaveis
        ('if (defLocal.nome == "DARKNESS") "GARRA"',
         'Darkness continua GARRA, nunca SOCO'),
        ('398', '398 subquadros citados (sem arte nova)')]:
    ok(trecho in K, nome)
ok('ZONA_MORTA_ANALOGICO' not in K,
   'zona morta fixa antiga removida')
ok('versionCode = 129' in GRADLE
   and 'versionName = "0.70.0"' in GRADLE,
   'gradle 0.70.0/code129')
ok('private val VERSAO_JOGO = "0.70.0"' in K,
   'VERSAO_JOGO 0.70.0 fonte unica')
ok('0.70.0 (CONTROLES CONFIGURÁVEIS' in README,
   'README 0.70.0 no topo')
ok('326' in README and '328' in README,
   'README cita renders 326-328')

print(f'\n{total - len(falhas)}/{total} checagens OK')
raise SystemExit(1 if falhas else 0)
