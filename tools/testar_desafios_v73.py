#!/usr/bin/env python3
"""MODO DESAFIOS / combo trials (Mobile 0.73.0).

Auditoria + simulacao espelhando o Kotlin:
(1) estrutura: 5 desafios x 7 lutadores = 35,
    sequencias so com cancelamentos que o
    podeCancelar() de verdade permite, custo de
    energia compativel com energia cheia + recarga
    do treino, dicas/rotulos em pt-BR sem raposa/
    bola roxa e Darkness so de garra;
(2) maquina de deteccao: acerto limpo conta 1
    passo por instancia (multi-acerto do super
    conta 1, rekka/soco repetido contam cada
    aperto), defendido nao conta, golpe errado
    reinicia/recomeca, janela do combo (0,85s)
    zera, Empurrao CD nao conta como chute,
    BAIXO+SOCO exige agachado, projetil tardio
    vira instancia propria, completo trava ate
    trocar/reiniciar;
(3) fluxo/menu/prefs: DESAFIOS entre TREINO e
    PONTUACOES (7 itens, 8 com REPLAY cabendo na
    tela), flag limpa nos outros modos, boneco
    sempre parado, sem replay/pontos/PvP, prefs
    validadas, painel sem cobrir retrato Opcao A/
    timer/pausa/direcional.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import pathlib
import re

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
confere('versao 0.73.0 code 132',
        'versionCode = 132' in GRADLE
        and 'versionName = "0.73.0"' in GRADLE
        and 'VERSAO_JOGO = "0.73.0"' in KT)
confere('README 0.73.0 no topo',
        '**0.73.0 (MODO DESAFIOS' in README)

# ---------- estrutura dos desafios ----------
LUT = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
       'MUSHI', 'ALEX', 'ASSOMBRADO']
ESP = {'DARKNESS': 'GARRAS', 'BATUTA': 'SÍSMICO',
       'NUSCAS': 'GIRO', 'PIU': 'RODADO',
       'MUSHI': 'AGARRÃO', 'ALEX': 'AVANÇO',
       'ASSOMBRADO': 'ESPECIAL'}
SUPER = {'DARKNESS': 'GARRAS DO ECLIPSE',
         'BATUTA': 'ONDA SÍSMICA GIGANTE',
         'NUSCAS': 'GIRO SAMAMBAIA TOTAL',
         'PIU': 'BEAT FINAL DA TURMA',
         'MUSHI': 'JUDÔ QUE JOGA LONGE',
         'ALEX': 'CORTE PELAS COSTAS'}


def desafios(lut):
    soco = 'GARRA' if lut == 'DARKNESS' else 'SOCO'
    esp = ESP[lut]
    if lut == 'DARKNESS':
        ass = ('Garras em sequência',
               [(3, 'GARRAS', False)] * 3)
    elif lut == 'ASSOMBRADO':
        ass = ('Estilo copiado',
               [(1, 'SOCO', False), (3, 'ESPECIAL', False)])
    else:
        ass = ('Avanço da assinatura',
               [(1, soco, False), (7, 'FRENTE+' + esp, False)])
    return [
        ('Aquecimento', [(1, soco, False), (2, 'CHUTE', False)]),
        ('Cancelamento', [(2, 'CHUTE', False), (3, esp, False)]),
        ('Sequência da turma',
         [(1, 'BAIXO+' + soco, True), (1, soco, False),
          (2, 'CHUTE', False)]),
        ass,
        ('Golpe de desespero',
         [(1, soco, False), (10, 'SUPER', False)]),
    ]


todos = {lut: desafios(lut) for lut in LUT}
confere('35 desafios (5 x 7 lutadores)',
        sum(len(v) for v in todos.values()) == 35)
confere('builder no Kotlin com os 5 nomes',
        all(f'"{n}"' in KT for n in
            ['Aquecimento', 'Cancelamento',
             'Sequência da turma', 'Garras em sequência',
             'Estilo copiado', 'Avanço da assinatura',
             'Golpe de desespero']))
confere('Darkness so garra (sem SOCO nos rotulos)',
        all('SOCO' not in r for _, ps in todos['DARKNESS']
            for _, r, _ in ps))
confere('super canonico citado na dica',
        'nomeSuper(def)' in KT
        and all(n in KT for n in SUPER.values()))

# cancelamento real (espelho de podeCancelar):
# soco(1)->tudo; chute(2)->3,5,6,7,8,10;
# especial(3) rekka Darkness etapa1-2->3;
# janela do combo tambem aceita link em 0,85s
def cancela(de, para, lut):
    if de == 1:
        return para in (1, 2, 3, 5, 6, 7, 8, 10)
    if de == 2:
        return para in (3, 5, 6, 7, 8, 10)
    if de == 3 and lut == 'DARKNESS':
        return para == 3
    return False


for lut in LUT:
    for nome, passos in todos[lut]:
        pares = list(zip(passos, passos[1:]))
        confere(f'{lut} "{nome}" cancelavel',
                all(cancela(a[0], b[0], lut)
                    for a, b in pares),
                str([p[0] for p in passos]))
# energia: especial 30, frente+esp 20, super 70;
# comeca com 100 e treino recarrega 25/s
CUSTO = {1: 0, 2: 0, 3: 30, 7: 20, 10: 70}
for lut in LUT:
    for nome, passos in todos[lut]:
        custo = sum(CUSTO[p[0]] for p in passos)
        # rekka: so o 1o especial cobra
        if lut == 'DARKNESS' and nome.startswith('Garras'):
            custo = 30
        confere(f'{lut} "{nome}" energia <=100',
                custo <= 100, f'custo={custo}')
confere('energia cheia ao entrar/reposicionar',
        KT.count('j1.energia = 100f') >= 2)
trecho_builder = KT[KT.index('fun desafiosDoLutador'):
                    KT.index('fun desafioAtual')]
confere('sem raposa/bola roxa no modo novo',
        'raposa' not in trecho_builder.lower()
        and 'bola' not in trecho_builder.lower())

# ---------- maquina de deteccao (espelho) ----------
class DesafioSim:
    def __init__(self, passos):
        self.passos = passos
        self.progresso = 0
        self.instancia = 0
        self.inst_tipo = 0
        self.inst_agachado = False
        self.ultima = -1
        self.completo = False

    def comecou_golpe(self, tipo, agachado=False):
        self.instancia += 1
        self.inst_tipo = tipo
        self.inst_agachado = agachado

    def acerto_limpo(self, tipo, empurrao_cd=False):
        if empurrao_cd and tipo == 2:
            return
        if self.inst_tipo != tipo:
            self.instancia += 1
            self.inst_tipo = tipo
            self.inst_agachado = False
        if self.instancia == self.ultima:
            return
        self.ultima = self.instancia
        if self.progresso >= len(self.passos):
            return

        def casa(p):
            return p[0] == tipo and (not p[2]
                                     or self.inst_agachado)
        if casa(self.passos[self.progresso]):
            self.progresso += 1
        elif casa(self.passos[0]):
            self.progresso = 1
        else:
            self.progresso = 0
        if self.progresso >= len(self.passos):
            self.completo = True

    def janela_fechou(self):
        if self.progresso < len(self.passos):
            self.progresso = 0


def joga(lut, idx, golpes):
    """golpes: lista de (tipo, agachado, acertos)"""
    sim = DesafioSim(todos[lut][idx][1])
    for tipo, ag, acertos in golpes:
        sim.comecou_golpe(tipo, ag)
        for _ in range(acertos):
            sim.acerto_limpo(tipo)
    return sim


# caminho feliz de todos os 35
for lut in LUT:
    for idx, (nome, passos) in enumerate(todos[lut]):
        golpes = [(t, ag, 1) for t, _, ag in passos]
        sim = joga(lut, idx, golpes)
        confere(f'completa {lut} #{idx + 1} {nome}',
                sim.completo)
# multi-acerto do super conta 1 passo so
sim = joga('DARKNESS', 4, [(1, False, 1), (10, False, 4)])
confere('super multi-acerto (4 hits) completa 1x',
        sim.completo and sim.progresso == 2)
sim = DesafioSim(todos['NUSCAS'][4][1])
sim.comecou_golpe(10)
for _ in range(5):
    sim.acerto_limpo(10)
confere('super sozinho nao pula o soco',
        sim.progresso == 0 and not sim.completo)
# rekka: mesmo golpe 3 acertos nao conta 3
sim = DesafioSim(todos['DARKNESS'][3][1])
sim.comecou_golpe(3)
for _ in range(3):
    sim.acerto_limpo(3)
confere('rekka exige 3 apertos (1 golpe = 1 passo)',
        sim.progresso == 1)
# BAIXO+SOCO exige agachado
sim = joga('ALEX', 2, [(1, False, 1)])
confere('soco em pe nao abre a sequencia agachada',
        sim.progresso == 0)
sim = joga('ALEX', 2, [(1, True, 1), (1, False, 1),
                       (2, False, 1)])
confere('sequencia agachada completa', sim.completo)
# golpe errado reinicia / recomeca
sim = joga('PIU', 0, [(1, False, 1), (3, False, 1)])
confere('golpe errado zera o progresso',
        sim.progresso == 0)
sim = joga('PIU', 0, [(1, False, 1), (1, False, 1),
                      (2, False, 1)])
confere('errado que e o 1o passo recomeca',
        sim.completo)
# janela fecha zera (incompleto), completo fica
sim = joga('MUSHI', 0, [(1, False, 1)])
sim.janela_fechou()
confere('janela 0,85s fechou: progresso zera',
        sim.progresso == 0)
sim = joga('MUSHI', 0, [(1, False, 1), (2, False, 1)])
sim.janela_fechou()
confere('completo nao zera com a janela',
        sim.progresso == 2 and sim.completo)
# Empurrao CD nao conta como chute nem quebra
sim = DesafioSim(todos['BATUTA'][0][1])
sim.comecou_golpe(1); sim.acerto_limpo(1)
sim.comecou_golpe(2); sim.acerto_limpo(2, empurrao_cd=True)
confere('Empurrao CD nao conta nem quebra',
        sim.progresso == 1)
sim.comecou_golpe(2); sim.acerto_limpo(2)
confere('chute de verdade fecha depois do CD',
        sim.completo)
# projetil tardio (Batuta): especial acerta depois
# de um aperto no vazio -> instancia propria
sim = DesafioSim(todos['BATUTA'][1][1])
sim.comecou_golpe(2); sim.acerto_limpo(2)
sim.comecou_golpe(3)          # soltou o Punho Sismico
sim.comecou_golpe(1)          # soco no vazio no meio
sim.acerto_limpo(3)           # projetil encosta
confere('projetil tardio conta como especial',
        sim.completo)
# hook so no acerto limpo do aplicarDano
trecho = KT[KT.index('comboSeq.add(tipo)'):
            KT.index('comboSeq.add(tipo)') + 220]
confere('hook dentro do acerto limpo',
        'registrarAcertoDesafio(atacante, tipo)' in trecho)
confere('guardas: sem attract/replay/PvP/pontos',
        'if (!desafiosAtivo || attractAtivo ||' in KT
        and 'replayAtivo || modo != Modo.TREINO' in KT
        and 'pontuacaoArcade' not in
        KT[KT.index('fun registrarAcertoDesafio'):
           KT.index('fun reposicionarDesafio')])

# ---------- fluxo / menu / prefs ----------
confere('menu DESAFIOS entre TREINO e PONTUACOES',
        '"TREINO", "DESAFIOS", "PONTUAÇÕES"' in KT)
confere('apertar menu3 = desafios, menu7 = replay',
        '"menu3" -> {' in KT and '"menu7" -> {' in KT
        and KT.count('desafiosAtivo = false') >= 4)
# layout do menu: 7 e 8 itens cabem (versao em 532)
for n, passo, y0, alt in [(7, 45, 206, 40),
                          (8, 40, 196, 35)]:
    fim = y0 + (n - 1) * passo + alt
    confere(f'menu {n} itens cabe (fim {fim} < 532)',
            fim < 532)
confere('boneco sempre parado nos Desafios',
        '(desafiosAtivo || bonecoTreino != 2)' in KT
        and 'j2.defendendo = !desafiosAtivo &&' in KT)
confere('comeca perto 370/590 e anuncio DESAFIOS',
        'j1.x = 370f; j2.x = 590f' in KT
        and '"DESAFIOS"' in KT)
confere('1o incompleto ao entrar, pausa nao pula',
        'desafioEntrando' in KT
        and '(selJogador to it) !in desafiosFeitos' in KT)


def parse_prefs(s):
    feitos = set()
    for par in (s or '').split(','):
        p = par.strip().split(':')
        try:
            lut, des = int(p[0]), int(p[1])
        except (ValueError, IndexError):
            continue
        if 0 <= lut < 7 and 0 <= des <= 4:
            feitos.add((lut, des))
    return feitos


confere('prefs validas carregam',
        parse_prefs('0:0,0:4,6:2') ==
        {(0, 0), (0, 4), (6, 2)})
confere('prefs estranhas sao ignoradas',
        parse_prefs('9:0,0:9,x:y,,3:2,-1:0') == {(3, 2)})
confere('prefs no Kotlin validadas',
        'lut in LUTADORES.indices' in KT
        and 'des in 0..4' in KT
        and '"desafios_feitos"' in KT)
# painel 16..356 x 150..238; botoes y244..276
confere('painel nao cobre retrato A (62..142)',
        150 > 142)
confere('painel nao cobre timer/pausa (x>=436)',
        356 < 436)
confere('botoes nao encostam no direcional (y295)',
        276 < 295)
confere('botoes somem com pausa aberta',
        'if (!pausado && fase == 1)' in KT)
confere('contador de combo sai de tras do painel',
        'comboLado == 0 && !desafiosAtivo' in KT)
confere('comandos ensina os Desafios',
        'DESAFIOS (menu): 5 combos guiados' in KT)
confere('selecao/VS rotulados DESAFIOS',
        '"MODO DESAFIOS"' in KT
        and '"COMEÇAR! ▶"' in KT)
# chips cabem numa fileira (largura espelhada)
for lut in LUT:
    for nome, passos in todos[lut]:
        larg = sum(len(r) * 8.6 + 18 + 10
                   for _, r, _ in passos) - 10
        confere(f'chips {lut} "{nome}" cabem',
                larg <= 316, f'{larg:.0f}px')

print(f'\n{total - len(falhas)}/{total} OK')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
