#!/usr/bin/env python3
"""Auditoria do CONTROLE FISICO Mobile 0.58.0 (gamepad
Bluetooth/USB + teclado, acessibilidade sem arte nova):
direcional D-pad/analogico (zona morta 0,35, hat, 8 vias)
+ WASD/setas; luta X/J/Espaco=SOCO/GARRA, Y/K=CHUTE,
B/R1/R2/L=ESPECIAL, A/L1/L2/U/SELECT=TAUNT, START/Enter/
P/Esc=pausa; menus com foco visivel por navegacao
espacial sobre os botoes reais (custo distancia + 2,5x
desvio, volta circular), A/X/Enter confirma, B/Y/Esc
volta; tudo pelo mesmo apertar()/apertados do toque
(buffer, CD, mash, PvP iguais); fontes de direcao
unificadas (dedo/tecla/analogico nao se apagam);
repeticao nao vira mash; sair limpa o segurado.
Espelha em Python a navegacao com a geometria real de
menu/opcoes/selecao e a zona morta do analogico, alem
dos asserts no fonte/manifesto/versao."""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
K = (RAIZ / 'app/src/main/java/br/com/darknessmetal7'
     '/guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
MANIFEST = (RAIZ / 'app/src/main/AndroidManifest.xml').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def ok(cond, nome):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


# --- espelho da navegacao espacial (mesma conta do Kotlin) ---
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
    # volta circular pela borda oposta, mais alinhado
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


# menu principal real: RectF(48, 214+i*50, 528, +43), 6 itens
menu = {f'menu{i}': (48, 214 + i * 50, 528, 257 + i * 50)
        for i in range(6)}
ok(navegar(menu, 'menu0', 'baixo') == 'menu1',
   'menu: baixo desce um item')
ok(navegar(menu, 'menu5', 'baixo') == 'menu0',
   'menu: baixo no ultimo volta circular pro primeiro')
ok(navegar(menu, 'menu0', 'cima') == 'menu5',
   'menu: cima no primeiro volta circular pro ultimo')
caminho, atual = [], 'menu0'
for _ in range(6):
    atual = navegar(menu, atual, 'baixo')
    caminho.append(atual)
ok(caminho == ['menu1', 'menu2', 'menu3', 'menu4', 'menu5',
               'menu0'], 'menu: 6 descidas visitam tudo e voltam')

# opcoes reais: RectF(170, 118+i*48, 790, +42) + voltar 480,510
opcoes = {f'opcao{i}': (170, 118 + i * 48, 790, 160 + i * 48)
          for i in range(7)}
opcoes['voltar'] = (375, 487, 585, 533)
ok(navegar(opcoes, 'opcao0', 'baixo') == 'opcao1',
   'opcoes: baixo desce uma linha')
ok(navegar(opcoes, 'opcao6', 'baixo') == 'voltar',
   'opcoes: da ultima linha cai no VOLTAR')
ok(navegar(opcoes, 'voltar', 'cima') == 'opcao6',
   'opcoes: cima do VOLTAR volta pra ultima linha')
ok(navegar(opcoes, 'voltar', 'baixo') == 'opcao0',
   'opcoes: baixo no VOLTAR volta circular pro topo')

# selecao real: 6 lutadores na 1a linha (celula 38x64,
# passo 40, x0=361, y=150), aleatorio centro, lutar embaixo
sel = {f'lutador{i}': (361 + i * 40, 150, 399 + i * 40, 214)
       for i in range(6)}
sel['aleatorio'] = (441, 216, 519, 346)
sel['lutar'] = (350, 468, 610, 520)
ok(navegar(sel, 'lutador0', 'dir') == 'lutador1',
   'selecao: direita anda um lutador')
ok(navegar(sel, 'lutador5', 'dir') == 'lutador0',
   'selecao: direita no ultimo volta circular')
ok(navegar(sel, 'lutador2', 'baixo') == 'aleatorio',
   'selecao: baixo do meio cai no ? aleatorio')
ok(navegar(sel, 'aleatorio', 'baixo') == 'lutar',
   'selecao: baixo do ? cai no LUTAR')
ok(navegar(sel, 'lutar', 'cima') == 'aleatorio',
   'selecao: cima do LUTAR volta pro ?')
# todo botao alcancavel a partir de qualquer um (grafo conexo)
alcancados, fila = {'lutador0'}, ['lutador0']
while fila:
    a = fila.pop()
    for d in ('esq', 'dir', 'cima', 'baixo'):
        b = navegar(sel, a, d)
        if b not in alcancados:
            alcancados.add(b)
            fila.append(b)
ok(alcancados == set(sel),
   'selecao: todos os botoes alcancaveis pelo direcional')

# pausa real: itens RectF(320, 140+i*62, 640, +54), 5 itens
pausa = {nome: (320, 140 + i * 62, 640, 194 + i * 62)
         for i, nome in enumerate(
             ['continuar', 'comandos', 'reiniciar',
              'opcoesPausa', 'sair'])}
ok(navegar(pausa, 'continuar', 'baixo') == 'comandos'
   and navegar(pausa, 'sair', 'baixo') == 'continuar',
   'pausa: desce item a item e volta circular')

# --- espelho da zona morta do analogico (0,35, 8 vias) ---
def dirs_analogico(x, y, hat_x=0.0, hat_y=0.0):
    ax = hat_x if abs(hat_x) > 0.5 else x
    ay = hat_y if abs(hat_y) > 0.5 else y
    dirs = set()
    if ax < -0.35:
        dirs.add('esq')
    elif ax > 0.35:
        dirs.add('dir')
    if ay < -0.35:
        dirs.add('cima')
    elif ay > 0.35:
        dirs.add('baixo')
    return dirs


ok(dirs_analogico(0.2, -0.1) == set(),
   'analogico: dentro da zona morta nao anda sozinho')
ok(dirs_analogico(0.36, 0) == {'dir'}
   and dirs_analogico(-0.9, 0) == {'esq'},
   'analogico: passou de 0,35 vira direcao')
ok(dirs_analogico(0.8, 0.8) == {'dir', 'baixo'},
   'analogico: diagonal de 8 vias (defesa baixa/pulo diag)')
ok(dirs_analogico(0, 0, hat_x=-1, hat_y=1) == {'esq', 'baixo'},
   'hat do D-pad tambem vira direcao')
ok(dirs_analogico(0.9, 0, hat_x=-1) == {'esq'},
   'hat manda sobre o analogico quando apertado')

# --- asserts no fonte ---
ok('override fun dispatchKeyEvent' in K
   and 'jogo.teclaFisica(event.keyCode' in K,
   'Activity despacha tecla pro jogo e consome a conhecida')
ok('override fun onGenericMotionEvent' in K
   and 'SOURCE_JOYSTICK' in K and 'AXIS_HAT_X' in K
   and 'AXIS_RZ' in K,
   'analogico esquerdo/direito + hat lidos na Activity')
for trecho, nome in [
        ('KEYCODE_DPAD_LEFT, KeyEvent.KEYCODE_A -> "esq"',
         'D-pad/WASD esquerda'),
        ('KEYCODE_BUTTON_X, KeyEvent.KEYCODE_J', 'X/J soco'),
        ('KEYCODE_SPACE -> "soco"', 'Espaco soco na luta'),
        ('KEYCODE_BUTTON_Y, KeyEvent.KEYCODE_K -> "chute"',
         'Y/K chute'),
        ('KEYCODE_BUTTON_R1', 'B/R1/R2/L especial'),
        ('KEYCODE_BUTTON_SELECT -> "taunt"',
         'A/L1/L2/U/SELECT taunt'),
        ('ZONA_MORTA_ANALOGICO = 0.35f', 'zona morta 0,35'),
        ('private fun recalcularDirecoes()',
         'fontes de direcao unificadas'),
        ('apertados.addAll(dirsTeclas)', 'tecla entra em apertados'),
        ('apertados.addAll(dirsAnalogico)',
         'analogico entra em apertados'),
        ('nome !in acoesFisicasSeguradas()',
         'soltar dedo nao solta botao fisico segurado'),
        ('if (repeticoes > 0)', 'repeticao nao vira mash'),
        ('limparEntradaFisica()', 'sair limpa o segurado'),
        ('private fun navegarFoco(dir: String)',
         'navegacao espacial do foco'),
        ('2.5f * abs(dy)', 'custo distancia + 2,5x desvio'),
        ('private fun desenharFocoFisico(c: Canvas)',
         'anel do foco desenhado'),
        ('controleFisicoUsado = false // dedo manda',
         'toque esconde o anel'),
        ('apertar("attractToque")', 'controle acorda o attract'),
        ('CONTROLE FÍSICO (gamepad/teclado)',
         'COMANDOS ensina controle fisico pt-BR'),
        ('controle físico: direcional + A confirma, B volta',
         'rodape das OPCOES ensina em pt-BR'),
        ('"lutador$selJogador"', 'foco inicial da selecao'),
        ('(context as? MainActivity)?.finish()',
         'B no titulo fecha igual voltar Android')]:
    ok(trecho in K, nome)
ok('android.hardware.gamepad' in MANIFEST
   and MANIFEST.count('android:required="false"') >= 3,
   'manifesto declara gamepad opcional')
ok('versionCode = 117' in GRADLE
   and 'versionName = "0.58.0"' in GRADLE, 'gradle 0.58.0/code117')
ok('private val VERSAO_JOGO = "0.58.0"' in K,
   'VERSAO_JOGO 0.58.0 fonte unica')
ok('0.58.0 (CONTROLE FÍSICO' in README, 'README 0.58.0 no topo')
ok('290' in README and '292' in README,
   'README cita renders 290-292')

print(f'\n{total - len(falhas)}/{total} checagens OK')
raise SystemExit(1 if falhas else 0)
