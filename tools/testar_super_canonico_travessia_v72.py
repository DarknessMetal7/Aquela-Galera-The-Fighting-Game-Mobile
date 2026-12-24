#!/usr/bin/env python3
"""SUPER canonico + auditoria da travessia do Arcade
(Mobile 0.72.0).

(1) SUPER canonico das 3 versoes: nomes do Mobile/R36S
    (GARRAS DO ECLIPSE, ONDA SISMICA GIGANTE, GIRO
    SAMAMBAIA TOTAL, BEAT FINAL DA TURMA, JUDO QUE JOGA
    LONGE, CORTE PELAS COSTAS), dano total limpo medido
    da tabela do README (escala de combo inclusa), SDM
    x1,35 com vida <=25%, custo 70, congelada 30f.
    Dano/frame data daqui SEM mudanca: o teste mede o
    que ja estava no codigo e confere a tabela.
(2) Travessia completa: menu->formato->selecao (sem
    repetir)->escada (Darkness penultimo/ancora,
    Assombrado chefao depois)->cutscene final->ending
    do lider->pontuacoes/recorde, derrota/empate->
    continua na mesma etapa, anti-farm de pontos,
    attract/replay sem vazar estado. Todos os times
    C(7,N) x 1v1/2v2/3v3 x embaralhamentos, eliminacao
    exaustiva e cenarios de fluxo simulados espelhando
    apertar()/atualizarFluxoArcade()/comecarPartida().
(3) Bug 0.72.0: replay do arquivo carregado em segundo
    plano so auto-inicia ainda no MENU (sem attract,
    sem replay ativo) -- sair do menu no meio da
    validacao nao e sequestrado nem vaza attractAtivo.
(4) Animacao: 18 clips/398 subquadros cobrem os
    estados; super reusa clip (sem desenho novo).

Sem Java/Kotlin local: e auditoria/simulacao estatica
espelhando o Kotlin, nao o APK rodando no aparelho.
"""
import itertools
import pathlib
import random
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
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# ---------- versao ----------
confere('versao 0.72.0 code 131',
        'versionCode = 131' in GRADLE
        and 'versionName = "0.72.0"' in GRADLE
        and 'VERSAO_JOGO = "0.72.0"' in KT)
confere('README 0.72.0 no topo com tabela canonica',
        '**0.72.0 (SUPER CANÔNICO' in README
        and '### SUPER canônico' in README)

# ---------- (1) SUPER canonico: nomes ----------
CANON = [
    # lutador, nome, startup, ativo, total, dano/acerto,
    # acertos, total limpo, SDM
    ('DARKNESS', 'GARRAS DO ECLIPSE', 12, 26, 62, 7.2, 4),
    ('BATUTA', 'ONDA SÍSMICA GIGANTE', 20, 1, 58, 24.0, 1),
    ('NUSCAS', 'GIRO SAMAMBAIA TOTAL', 12, 30, 64, 5.6, 5),
    ('PIU', 'BEAT FINAL DA TURMA', 12, 24, 58, 6.8, 4),
    ('MUSHI', 'JUDÔ QUE JOGA LONGE', 11, 5, 52, 25.0, 1),
    ('ALEX', 'CORTE PELAS COSTAS', 16, 6, 56, 23.5, 1),
]
trecho_nome = KT[KT.index('fun nomeSuper'):
                 KT.index('fun superSumido')]
for lut, nome, *_ in CANON:
    confere(f'nome canonico {lut} = {nome}',
            f'"{lut}" -> "{nome}"' in trecho_nome
            and f'**{nome}**' in README)
# nomes antigos do 3DS nao vazaram pro Mobile
for velho in ('Terremoto Death Metal', 'Redemoinho Samambaia',
              'Beat do Pato Supremo', 'Técnica Suprema do Judô',
              'Sumiço Dramático Final'):
    confere(f'nome nao-canonico ausente: {velho}',
            velho not in KT)
confere('COMANDOS ensina os 6 nomes canonicos',
        all(nome in KT[KT.index('Vida baixa (25%'):]
            for _, nome, *_ in CANON))

# ---------- (1) SUPER canonico: dano medido ----------
# escala de combo real do aplicarDano (100/90/80/68/56)
for frag in ('1 -> 0.90f', '2 -> 0.80f', '3 -> 0.68f',
             '4 -> 0.56f'):
    confere(f'escala de combo {frag}', frag in KT)
ESCALA = [1.0, 0.90, 0.80, 0.68, 0.56]
trecho_super = KT[KT.index('fun golpeSuper'):
                  KT.index('fun atacar(')]
print('  tabela canonica medida (total limpo / SDM):')
for lut, nome, st, at, tot, dano, acertos in CANON:
    if lut == 'DARKNESS':
        m = re.search(r'else -> listOf\(([0-9.]+)f, ([0-9.]+)f, '
                      r'([0-9.]+)f, ([0-9.]+)f\)', trecho_super)
    else:
        m = re.search(rf'"{lut}" -> listOf\(([0-9.]+)f, '
                      rf'([0-9.]+)f, ([0-9.]+)f, ([0-9.]+)f\)',
                      trecho_super)
    confere(f'frame data {lut} {st}/{at}/{tot} dano {dano}',
            m is not None and tuple(
                float(m.group(i)) for i in range(1, 5))
            == (st, at, tot, dano),
            f'achado={m.groups() if m else None}')
    total_limpo = dano * sum(ESCALA[:acertos])
    sdm = total_limpo * 1.35
    print(f'    {lut:9s} {nome:24s} {acertos} acerto(s) '
          f'total={total_limpo:.2f} SDM={sdm:.2f} '
          f'alvo3DS={round(total_limpo)} '
          f'alvoR36S={round(total_limpo * 10)}')
    confere(f'total {lut} na faixa canonica 22,06-25,00',
            22.0 <= total_limpo <= 25.0,
            f'total={total_limpo:.2f}')
    confere(f'SDM {lut} na faixa 29,79-33,75',
            29.7 <= sdm <= 33.8, f'sdm={sdm:.2f}')
    # README tabela: total e SDM com 2 casas (virgula)
    confere(f'README tabela {lut} total/SDM',
            f'**{total_limpo:.2f}**'.replace('.', ',') in README
            and f'**{sdm:.2f}**'.replace('.', ',') in README)
confere('acertos maximos 4/1/5/4/1/1 no codigo',
        '"DARKNESS" -> 4; "NUSCAS" -> 5' in trecho_super
        and '"PIU" -> 4; else -> 1' in trecho_super)
confere('custo 70 (sem 70 vira especial normal)',
        'l.energia -= 70f' in trecho_super
        and 'if (l.energia < 70f)' in KT)
confere('congelada 30f + aviso do nome 90f',
        'hitstopT = max(hitstopT, 30f / 60f)' in trecho_super
        and 'superCongelaT = 30f / 60f' in trecho_super
        and 'superAvisoT = 90f / 60f' in trecho_super)
confere('SDM vida <=25% com +35%',
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in trecho_super
        and 'if (l.superSDM) 1.35f else 1f' in trecho_super)
confere('Darkness so garra (sem projetil no super)',
        '"BATUTA" -> 0f // sem hitbox no corpo: a onda'
        in trecho_super
        and 'l.projetilPendente = true' in trecho_super)
confere('Assombrado usa o super do estilo copiado',
        'nomeSuper(l.def)' in trecho_super
        and 'chefeForte) 1.25f else 1f' in KT)

# irmas (leitura, se presentes): R36S ja canonico,
# 3DS divergente documentado -- nao e falha do Mobile
r36s = RAIZ.parent.parent / 'r36s-ports/aquela-galera/README.md'
if r36s.exists():
    txt = r36s.read_text()
    titulo = [n.title().replace('Judô', 'Judô')
              for _, n, *_ in CANON]
    confere('R36S ja usa os 6 nomes canonicos (leitura)',
            all(n in txt for n in
                ('Garras do Eclipse', 'Onda Sísmica Gigante',
                 'Giro Samambaia Total', 'Beat Final da Turma',
                 'Judô Que Joga Longe', 'Corte Pelas Costas')))
else:
    print('INFO R36S nao presente nesta copia; leitura pulada')
ds = RAIZ.parent / '3ds/source/main.c'
if ds.exists():
    txt = ds.read_text()
    divergentes = [v for v in
                   ('Terremoto Death Metal',
                    'Redemoinho Samambaia',
                    'Beat do Pato Supremo',
                    'Técnica Suprema do Judô',
                    'Sumiço Dramático Final') if v in txt]
    print(f'INFO 3DS ainda divergente em {len(divergentes)}/5 '
          f'nomes (alvo documentado no README, sem tocar nele)')
    confere('divergencia do 3DS documentada no README',
            'o 3DS ainda usa Terremoto Death Metal' in README)
else:
    print('INFO 3DS nao presente nesta copia; leitura pulada')

# ---------- (2) escada: espelho de montarEscadaArcade ----------
LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'MUSHI',
             'ALEX', 'ASSOMBRADO']
DARK, ASSOMB = 0, 6
confere('montarEscadaArcade no codigo (pool sem Darkness)',
        'val poolSemDarkness = (1 until ASSOMBRADO_IDX)'
        in KT and '.filter { it !in equipeJogador }.shuffled()'
        in KT
        and 'arcadeOponentes = poolSemDarkness + DARKNESS_IDX'
        in KT
        and 'chefeAtivo = arcadeEtapa >= arcadeTimesCpu.size'
        in KT
        and 'List(formatoN) { ASSOMBRADO_IDX }' in KT)


def montar_escada(equipe, formato, rng):
    pool = [i for i in range(1, ASSOMB) if i not in equipe]
    rng.shuffle(pool)
    oponentes = pool + [DARK]
    if formato == 1:
        times = [[i] for i in oponentes]
    elif formato == 2:
        times = [[pool[0], pool[1]],
                 [pool[2 % len(pool)], pool[3 % len(pool)]],
                 [pool[4 % len(pool)], DARK]]
    elif len(pool) >= 3:
        times = [[pool[0], pool[1], pool[2]],
                 [pool[3 % len(pool)], pool[4 % len(pool)],
                  DARK]]
    else:
        espelho = next(i for i in equipe if 1 <= i < ASSOMB)
        times = [[pool[0], pool[1], espelho],
                 [pool[0], pool[1], DARK]]
    return oponentes, times


rng = random.Random(72)
casos = problemas = 0
for formato in (1, 2, 3):
    for equipe in itertools.combinations(range(7), formato):
        for _ in range(40):
            casos += 1
            op, times = montar_escada(list(equipe), formato, rng)
            pool_esp = sorted(i for i in range(1, ASSOMB)
                              if i not in equipe)
            if sorted(op[:-1]) != pool_esp or op[-1] != DARK:
                problemas += 1
            if ASSOMB in op or op.count(DARK) != 1:
                problemas += 1
            esperado = {1: len(op), 2: 3, 3: 2}[formato]
            if len(times) != esperado:
                problemas += 1
            # Darkness SO na ultima etapa pre-chefao, ancora;
            # chefao = N Assombrados depois dela
            if any(DARK in t for t in times[:-1]):
                problemas += 1
            if times[-1][-1] != DARK or times[-1].count(DARK) != 1:
                problemas += 1
            ordem = times + [[ASSOMB] * formato]
            if ordem[-1] != [ASSOMB] * formato:
                problemas += 1
            excecao = formato == 3 and len(pool_esp) == 2
            for pos, time_cpu in enumerate(times):
                if len(time_cpu) != formato or \
                        len(set(time_cpu)) != formato:
                    problemas += 1
                if ASSOMB in time_cpu:
                    problemas += 1
                for slot, i in enumerate(time_cpu):
                    if i == DARK or i in pool_esp:
                        continue
                    if not (excecao and pos == 0 and slot == 2
                            and i == equipe[0]):
                        problemas += 1
confere(f'escada: {casos} casos (C(7,N) x 40 shuffles)',
        problemas == 0,
        'Darkness penultimo/ancora, chefao depois, '
        'sem repetir no time')
# os 7 lideres em 1v1, etapa a etapa
for lider in range(7):
    op, times = montar_escada([lider], 1, rng)
    n_esp = 5 if lider in (1, 2, 3, 4, 5) else 6
    confere(f'1v1 lider {LUTADORES[lider]}: {n_esp} etapas '
            f'+ chefao',
            len(times) == n_esp and times[-1] == [DARK]
            and ASSOMB not in [t[0] for t in times])

# ---------- (2) eliminacao exaustiva (avancarEquipes) ----------
def etapa_resultado(n, resultados):
    ij = ic = 0
    for r in resultados:
        if r != 'J':
            ij += 1
        if r != 'C':
            ic += 1
        if ij >= n or ic >= n:
            venc = 2 if ij >= n and ic >= n else \
                0 if ic >= n else 1
            return venc, ij + ic - (1 if r == 'E' else 0)
    return -1, ij + ic


for n in (1, 2, 3):
    ruins = longas = 0
    seqs = 0
    for seq in itertools.product('JCE', repeat=2 * n - 1):
        seqs += 1
        venc, _ = etapa_resultado(n, seq)
        if venc == -1:
            ruins += 1
    confere(f'eliminacao {n}v{n}: {seqs} sequencias terminam '
            f'em <= {2 * n - 1} lutas (sem softlock)',
            ruins == 0)
confere('avancarEquipes: empate sai os dois, campeao so '
        'vencendo o chefao fora do attract',
        'if (vencedor !== j1) idxEquipeJogador++' in KT
        and 'if (vencedor !== j2) idxEquipeCpu++' in KT
        and 'campeao = modo == Modo.ARCADE && chefeAtivo &&'
        in KT and 'equipeVencedora == 0 && !attractAtivo' in KT)

# ---------- (2) fluxo completo simulado ----------
class Fluxo:
    """Espelho dos guardas de apertar()/comecarPartida()/
    avancarEquipes()/cutscene/ending/pontuacoes."""
    def __init__(self, equipe, formato):
        self.equipe = list(equipe)
        self.formato = formato
        self.op, self.times = montar_escada(
            self.equipe, formato, rng)
        self.etapa = 0
        self.pontos = 0
        self.snap_etapa = -1
        self.snap = 0
        self.campeao = False
        self.tela = 'SELECAO'
        self.registrado = False
        self.ending_idx = None

    @property
    def chefe(self):
        return self.etapa >= len(self.times)

    def comecar_partida(self):
        # anti-farm 0.45.0: etapa nova guarda snapshot,
        # mesma etapa volta a ele
        if self.etapa != self.snap_etapa:
            self.snap_etapa = self.etapa
            self.snap = self.pontos
        else:
            self.pontos = self.snap
        self.campeao = False
        self.tela = 'LUTA'

    def lutar_etapa(self, resultado, pontos_luta=3000):
        """resultado: 'J' vence, 'C' perde, 'E' empate."""
        self.comecar_partida()
        self.pontos += pontos_luta  # dano/bonus da etapa
        if resultado == 'J':
            restantes = self.formato  # simplificacao do bonus
            self.pontos += 2000 + restantes * 500 + \
                (5000 if self.chefe else 0)
            self.campeao = self.chefe
        self.tela = 'FIM'  # fase 3
        return resultado

    def denovo(self, resultado):
        # fase 3: campeao -> ending; venceu -> proxima
        # etapa; perdeu/empatou -> mesma etapa
        if self.campeao:
            self.ending_idx = self.equipe[0]
            self.tela = 'CUTSCENE'
            return
        if resultado == 'J':
            self.etapa += 1

    def cutscene_e_ending(self):
        assert self.tela == 'CUTSCENE'
        for cena in range(4):  # 5+6+5+4,5 = 20,5s
            pass
        self.tela = 'ENDING'
        self.tela = 'PONTUACOES'  # toque apos 0,8s
        if not self.registrado:
            self.registrado = True  # confirmar 1x
        self.tela = 'MENU'


cenarios = 0
problemas = 0
for formato in (1, 2, 3):
    for equipe in itertools.combinations(range(7), formato):
        # vitoria limpa ate o chefao
        f = Fluxo(equipe, formato)
        guard = 0
        while not f.campeao and guard < 20:
            r = f.lutar_etapa('J')
            f.denovo(r)
            guard += 1
        f.cutscene_e_ending()
        cenarios += 1
        if not (f.campeao and f.ending_idx == equipe[0]
                and f.tela == 'MENU' and f.registrado):
            problemas += 1
        # derrota + empate no meio e no chefao, depois vence
        f = Fluxo(equipe, formato)
        guard = 0
        tentou = set()
        while not f.campeao and guard < 40:
            chave = f.etapa
            if chave not in tentou:
                tentou.add(chave)
                r = f.lutar_etapa('C' if chave % 2 == 0 else 'E')
                antes = f.etapa
                f.denovo(r)
                if f.etapa != antes:  # continua na mesma
                    problemas += 1
            r = f.lutar_etapa('J')
            f.denovo(r)
            guard += 1
        f.cutscene_e_ending()
        cenarios += 1
        if not f.campeao or f.tela != 'MENU':
            problemas += 1
confere(f'travessia completa: {cenarios} cenarios '
        f'(7 lideres/times x 3 formatos, vitoria limpa e '
        f'com derrota/empate em cada etapa)',
        problemas == 0,
        'campeao->cutscene->ending do lider->pontuacoes->menu')

# anti-farm: perder de proposito 50x nao acumula
f = Fluxo([1], 1)
f.lutar_etapa('J'); f.denovo('J')
base = f.pontos
for _ in range(50):
    f.lutar_etapa('C', pontos_luta=9999)
    f.denovo('C')
    f.comecar_partida()  # retry/reiniciar volta ao snapshot
    if f.pontos != base:
        problemas += 1
        break
confere('anti-farm: 50 derrotas/reinicios na mesma etapa '
        'voltam ao snapshot (sem farm)', f.pontos == base,
        f'pontos={f.pontos} base={base}')
confere('anti-farm no codigo (snapshot por etapa)',
        'if (arcadeEtapa != pontuacaoEtapa)' in KT
        and 'pontuacaoInicioEtapa = pontuacaoArcade' in KT
        and 'else pontuacaoArcade = pontuacaoInicioEtapa' in KT)
# pontos so no Arcade de verdade (attract/PvP/treino fora)
confere('pontos guardados por ARCADE && !attractAtivo',
        KT.count('modo == Modo.ARCADE && !attractAtivo') >= 6,
        f"ocorrencias={KT.count('modo == Modo.ARCADE && !attractAtivo')}")

# ---------- (2) guardas de fluxo no codigo ----------
guardas = [
    ('denovo so na fase 3', 'if (fase != 3) return' in KT),
    ('campeao ve FINAL antes de avancar',
     KT.index('if (campeao) {') < KT.index('val avancou')),
    ('trocar/menu do campeao vai pro ending',
     KT.count('if (campeao) { iniciarEnding(); return }') == 2),
    ('pausa fechada na tela de fim',
     '"pausa" -> if (fase != 3)' in KT),
    ('selecao nao repete no time',
     'indice in timeEmMontagem()' in KT
     and 'if (cursor in time)' in KT),
    ('aleatorio fora do time em montagem',
     '.filter { it !in timeEmMontagem() }.random()' in KT),
    ('splash 2,4s -> intro 10,6s -> titulo',
     'tempoTela >= 2.4f' in KT and 'tempoTela >= 10.6f' in KT),
    ('titulo ocioso 12s -> attract; menu 45s -> titulo',
     'tempoSemToque >= 12f' in KT
     and 'tempoSemToque >= 45f' in KT),
    ('attract corta 28s/3,2s, 2 demos -> pontuacoes',
     'attractT >= 28f || attractFimT >= 3.2f' in KT
     and 'attractDemos >= 2' in KT),
    ('pontuacoes automatica 9s -> titulo (loop fecha)',
     'pontuacoesAutomatica &&' in KT
     and 'tempoTela >= 9f' in KT),
    ('cutscene 4 cenas 5+6+5+4,5=20,5s',
     'listOf(5f, 6f, 5f, 4.5f)' in KT),
    ('cutscene avanca/pula pro ending, idempotente',
     'if (cutsceneCena < 3)' in KT
     and 'if (tela != Tela.CUTSCENE_FINAL) return' in KT),
    ('ending do lider do time (qualquer formato)',
     'endingIdx = equipeJogador.firstOrNull() ?: selJogador'
     in KT),
    ('recorde confirma 1x (toque duplo nao duplica)',
     'if (!entradaRecordePendente) return' in KT),
    ('qualifica so com pontos > 0 e acima do 10o',
     'pontos > 0 && (recordes.size < 10 ||' in KT),
    ('sair do Arcade com recorde pede iniciais',
     KT.count('pontuacaoQualifica(') >= 4),
]
for nome, cond in guardas:
    confere(f'guarda: {nome}', cond)

# attract/replay devolvem o estado do jogador
for campo in ('modo = salvoModo', 'selJogador = salvoSelJogador',
              'chefeAtivo = salvoChefe',
              'dificuldade = salvoDificuldade',
              'formatoN = salvoFormatoN',
              'pontuacaoArcade = salvoPontuacao',
              'campeao = salvoCampeao',
              'selFase = salvoSelFase'):
    confere(f'sairAttract devolve {campo}', campo in KT)
for campo in ('modo = replaySalvoModo',
              'formatoN = replaySalvoFormato',
              'chefeAtivo = replaySalvoChefe',
              'campeao = replaySalvoCampeao',
              'pontuacaoArcade = replaySalvoPontos',
              'equipeVencedora = replaySalvoEquipeVenc',
              'fase = replaySalvoFase'):
    confere(f'sairReplay devolve {campo}', campo in KT)
confere('replay nao grava treino/attract',
        'replayGravando = gravarReplay && !attractAtivo &&'
        in KT and 'modo != Modo.TREINO' in KT)
confere('attract nao pontua nem vira campeao',
        'equipeVencedora == 0 && !attractAtivo' in KT)

# ---------- (3) bug do replay aguardando ----------
trecho = KT[KT.index('replayAguardandoArquivo &&'):
            KT.index('replayAguardandoArquivo &&') + 700]
confere('replay do arquivo so auto-inicia no MENU, '
        'sem attract e sem replay ativo',
        'tela == Tela.MENU && !attractAtivo &&' in trecho
        and '!replayAtivo' in trecho
        and 'iniciarReplay(origemMenu = true)' in trecho)
# simulacao do vazamento antigo vs guarda nova
def auto_inicia(tela, attract, replay_ativo, guarda_nova):
    if not guarda_nova:
        return True  # comportamento antigo: sempre
    return tela == 'MENU' and not attract and not replay_ativo


casos_replay = [('MENU', False, False, True),
                ('SELECAO', False, False, False),
                ('LUTA', False, False, False),
                ('ATTRACT', True, False, False),
                ('MENU', True, False, False),
                ('MENU', False, True, False)]
confere('guarda nova: so MENU limpo auto-inicia (6 casos)',
        all(auto_inicia(t, a, r, True) == esp
            for t, a, r, esp in casos_replay))

# ---------- (4) animacao: clips cobrem os estados ----------
regiao = KT[KT.index('val CLIP_IDLE'):KT.index('val CLIPS_ANIM')]
n_sub = regiao.count('QuadroAnim(')
confere('398 subquadros nos clips', n_sub == 398,
        f'contados={n_sub}')
clips = re.findall(r'val (CLIP_\w+) = ClipAnim', KT)
confere('18 clips', len(clips) == 18, f'{clips}')
trecho_quadro = KT[KT.index('fun quadroAtualFrac'):
                   KT.index('fun quadroAtual(')]
for clip in clips:
    confere(f'{clip} alcancavel em quadroAtualFrac',
            clip in trecho_quadro)
confere('super (ataque 10) reusa clip especial/soco',
        'l.ataque in 1..8 || l.ataque == 10' in trecho_quadro
        and 'l.def.nome == "BATUTA" ||' in trecho_quadro
        and 'else -> CLIP_ESPECIAL' in trecho_quadro)
confere('sem clip novo pro super (recombinacao)',
        'CLIP_SUPER' not in KT)
confere('uma skin por personagem (7 listas de 1)',
        len(re.findall(r'skins = listOf\("[^"]+"\)', KT)) == 7)
confere('Darkness so garra no botao de especial',
        'botaoEspecial = "GARRAS"' in KT)

print()
if falhas:
    print(f'FALHAS ({len(falhas)}/{total}): {falhas}')
    raise SystemExit(1)
print(f'TUDO OK: {total} checagens '
      f'(super canonico + travessia + replay + animacao)')
