#!/usr/bin/env python3
"""TOQUE_SO_BOTOES_2027_01_01: toque so em botao visivel.

Mobile: nenhum retangulo de toque de tela inteira fora da
excecao aprovada splash/intro desenhada (pularIntro); sem
fallback de borda; pausa/replay/fim/VS so respondem aos
botoes do estado; direcional flutuante so ancora dentro
da area do controle; editor so pega o controle tocado.
3DS: KEY_TOUCH nao avanca titulo/historia/creditos/cards/
attract/placar (so luta, nos botoes desenhados da tela de
baixo, e a intro pulavel aprovada).
R36S: clique/toque nao confirma menu/opcoes; so pula intro.
"""
import os, re, sys
W = os.path.expanduser('~/workspace')
M = open(f'{W}/jogo-luta-3ds/mobile/app/src/main/java/br/com/'
         'darknessmetal7/guigofighters/MainActivity.kt',
         encoding='utf-8').read()
D = open(f'{W}/jogo-luta-3ds/3ds/source/main.c',
         encoding='utf-8').read()
R = open(f'{W}/r36s-ports/aquela-galera/src/main.c',
         encoding='utf-8').read()
falhas = []
def chk(nome, cond, extra=''):
    print(('OK  ' if cond else 'FALHA ') + nome +
          ((' ' + extra) if extra and not cond else ''))
    if not cond:
        falhas.append(nome)

# --- Mobile: tela inteira so pularIntro (excecao aprovada)
cheias = re.findall(r'botoes\["(\w+)"\] =\s*\n?\s*RectF\(0f, 0f, VW, VH\)', M)
chk('mobile tela-cheia so pularIntro x2',
    cheias == ['pularIntro', 'pularIntro'], str(cheias))
chk('mobile sem fallback de borda',
    'Toque na borda estendida' not in M and
    'SEM fallback' in M)
for chave, ret in [
        ('pontuacoesToque', 'RectF(330f, 478f, 630f, 526f)'),
        ('cutsceneAvancar', 'RectF(14f, 14f, 194f, 58f)'),
        ('endingContinuar', 'RectF(352f, 502f, 608f, 536f)'),
        ('historiaComecar', 'RectF(352f, 502f, 608f, 536f)'),
        ('attractToque', 'RectF(290f, 476f, 670f, 524f)'),
        ('apresentacaoPular', 'RectF(390f, 486f, 570f, 526f)'),
        ('vsPular', 'RectF(806f, 14f, 946f, 58f)')]:
    chk(f'mobile {chave} no painel visivel',
        f'botoes["{chave}"]' in M and ret in M)
chk('mobile pontuacoes nao cobre iniciais',
    'pontuacoesAutomatica &&\n                !entradaRecordePendente' in M)
chk('mobile trava por estado (pausa/replay/fim/VS)',
    'val permitidos: Set<String>?' in M and
    'permitidos == null &&\n                        tela == Tela.LUTA' in M)
chk('mobile pausa sem som fora do painel',
    'nome fora\n                    // do painel da pausa' in M)
chk('mobile flutuante so area do controle',
    'abs(x - cx) > 150f * esc' in M and
    'naMetade' not in M)
chk('mobile editor so controle tocado',
    'so seleciona\n                // o controle TOCADO' in M and
    'if (melhor < 0)' in M)
chk('mobile layout livre preservado',
    'toqueEditorLayout' in M and 'salvarOpcoes()' in M and
    'posicoesBotoesToque()' in M)

# geometria simulada do flutuante (preset padrao)
cx, cy, esc = 205.0, 368.0, 1.22
def ancora(x, y):
    return abs(x - cx) <= 150 * esc and abs(y - cy) <= 140 * esc
chk('flutuante: meio da tela nao ancora', not ancora(480, 270))
chk('flutuante: topo esquerdo nao ancora', not ancora(100, 80))
chk('flutuante: perto da cruz ancora', ancora(320, 470))
chk('flutuante: canto da area ancora', ancora(30, 500))
chk('flutuante: botoes de acao nao ancoram', not ancora(820, 440))

# --- 3DS
chk('3ds KEY_TOUCH so luta/intro',
    D.count('KEY_TOUCH') == 3, str(D.count('KEY_TOUCH')))
chk('3ds titulo fisico', 'if(down&(KEY_A|KEY_START)){' in D)
chk('3ds attract/placar sem toque solto',
    D.count('down&~KEY_TOUCH') == 2)
chk('3ds dicas sem toque solto',
    'TOQUE OU APERTE START",480,445' not in D and
    'A ou toque abre' not in D)

# --- R36S
seg = R[R.index('TOQUE_SO_BOTOES_2027_01_01'):]
seg = seg[:seg.index('SDLK_q')]
chk('r36s clique so pula intro',
    'tela==TELA_INTRO' in seg and 'TELA_MENU' not in seg
    and 'TELA_OPCOES' not in seg)

print('FALHAS:', falhas if falhas else 'nenhuma')
sys.exit(1 if falhas else 0)
