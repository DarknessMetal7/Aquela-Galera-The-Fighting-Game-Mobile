#!/usr/bin/env python3
"""ALEX 4/6: PELAS COSTAS DELE FURA A GUARDA
DA CPU (0.115.0).

Auditoria: golpes/corpo/sons/CPU ja eram dele
(0.111-0.114), mas o kit dele perdia a funcao
contra CPU. O jogador defensor ja precisa
trocar a direcao da guarda depois do sumico
(paraTras relativo ao oponente AGORA), porem
defendendo/blockstun da CPU sao artificiais,
sem direcao, e o sorteio de troca de guarda
do cruzado so cobre golpe AEREO -- soco/chute
com o +3 armado (unico/recuo curto) e o
contato do CORTE PELAS COSTAS eram defendidos
sempre no Arcade/VS/sobrevivencia/attract.

Agora a CPU troca a guarda a tempo com a mesma
chance do cruzado (25/55/85%, chefao um degrau
acima, nunca sempre). Marcadores exatos:
bonus +3 no rotulo (soco/chute) e
superReposicionou no contato inicial do super.
Assombrado copiando o Alex entra igual
(mecanica do estilo); outros cinco +
Assombrado noutro estilo intactos. Treino nao
sorteia, PvP o amigo troca de verdade,
snapshot/replay sem campo novo, attract
espelha o defensor da demo.

Parse na fonte + prova do bug no backup
anterior + simulacao da decisao/matriz. Sem
Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/MainActivity-antes-v115-'
         'alex-pelas-costas.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- prova do bug no codigo anterior ---
confere('antes: sem pelasCostasAlex (bug real)',
        'pelasCostasAlex' not in ANTES)
confere('antes: cruzado so aereo tipo 1..2',
        'val cruzado = !atacante.noChao() && '
        'tipo in 1..2' in ANTES)
confere('antes: CPU defendendo artificial sem '
        'direcao (segurandoTras = defendendo)',
        'j2.segurandoTras = j2.defendendo' in ANTES)
confere('jogador: paraTras relativo ao oponente '
        'agora (troca de guarda de verdade)',
        'val dirOponente = if (outro.x >= l.x) '
        '1 else -1' in KT and
        'val paraTras = (dirOponente == 1 && esq)' in KT)

# --- bloco novo na fonte ---
ini = KT.index('0.115.0 PELAS COSTAS DO ALEX')
bloco = KT[ini:KT.index('0.35.0 DEFESA PERFEITA', ini)]
for trecho in (
        'atacante.def.nome == "ALEX"',
        'atacante.noChao() && alvo.noChao()',
        'tipo in 1..2 && atacante.ataque == tipo',
        'atacante.golpeDano == 3f',
        '.endsWith("pelas Costas")',
        'tipo == 10 && parteSuper == 0',
        'atacante.superReposicionou',
        'modo != Modo.TREINO',
        'ehCpuDefensora(alvo)',  # 0.127.0 helper
        '0 -> 0.25f; 2 -> 0.85f; else -> 0.55f',
        'min(2, dificuldade + 1)',
        'defendeu = false'):
    confere(f'fonte tem: {trecho}', trecho in bloco)
# mesma chance do cruzado, nem mais nem menos
cruz = KT[KT.index('CPU troca a guarda a tempo'):]
cruz = cruz[:cruz.index('if (cruzado) cruzadoT')]
confere('chance identica a do cruzado (25/55/85)',
        '0 -> 0.25f; 2 -> 0.85f; else -> 0.55f' in cruz)
# marcadores nascem onde devem
confere('bonus +3 e rotulo pelas Costas no atacar',
        'l.golpeDano = 3f // bonus pelas costas' in KT and
        'l.golpeRotulo += " pelas Costas"' in KT)
confere('unico/recuo armam costasT (0,9s/0,6s)',
        'l.costasT = 0.9f' in KT and
        'l.costasT = max(l.costasT, 0.6f)' in KT)
confere('super reposiciona atras (frame 14)',
        'decSuper >= 14f / 60f' in KT and
        'l.superReposicionou = true' in KT)
confere('COMANDOS ensina a troca da CPU',
        'A CPU também precisa trocar e nem sempre '
        'consegue a tempo, igual ao cruzado' in KT)
# sem campo novo de protocolo: snapshot intacto
confere('snapshot sem campo novo (pelasCostas fora '
        'da serializacao)',
        'pelasCostas' not in KT[KT.index(
            'private fun pvpSnapshot'):KT.index(
            'private fun pvpAplicarLutador')])

# --- simulacao da decisao (espelho da fonte) ---
def pelas_costas(nome, tipo, ataque, golpe_dano,
                 rotulo, parte_super, reposicionou,
                 atac_chao=True, alvo_chao=True):
    return (nome == 'ALEX' and atac_chao and
            alvo_chao and
            ((tipo in (1, 2) and ataque == tipo and
              golpe_dano == 3.0 and
              rotulo.endswith('pelas Costas')) or
             (tipo == 10 and parte_super == 0 and
              reposicionou)))


def sorteia(pc, defendeu, treino, alvo, pvp,
            attract):
    return (pc and defendeu and not treino and
            ((alvo == 'j2' and not pvp) or
             (attract and alvo == 'j1')))


# matriz: so Alex (e copia dele, def.nome ALEX)
# com marcador sorteia; resto intacto
casos = []
for nome in ('DARKNESS', 'BATUTA', 'NUSCAS',
             'PIU', 'MUSHI', 'ALEX'):
    for tipo, ataque, dano, rot, parte, repo in (
            (1, 1, 3.0, 'Soco Preciso pelas Costas', 0, False),
            (2, 2, 3.0, 'Chute Baixo Preciso pelas Costas', 0, False),
            (1, 1, 0.0, 'Soco Preciso', 0, False),
            (3, 3, 12.0, 'Avanço Baixo Preciso', 0, False),
            (7, 7, 11.0, 'Avanço Baixo Rápido', 0, False),
            (10, 10, 23.5, 'CORTE PELAS COSTAS', 0, True),
            (10, 10, 23.5, 'CORTE PELAS COSTAS', 0, False),
            (10, 10, 23.5, 'CORTE PELAS COSTAS', 2, True),
            (1, 2, 3.0, 'Soco Preciso pelas Costas', 0, False)):
        esperado = nome == 'ALEX' and (
            (tipo in (1, 2) and ataque == tipo and
             dano == 3.0) or
            (tipo == 10 and parte == 0 and repo))
        casos.append((f'{nome} tipo{tipo} dano{dano} '
                      f'parte{parte} repo{repo}',
                      pelas_costas(nome, tipo, ataque,
                                   dano, rot, parte,
                                   repo) == esperado))
for nome_caso, ok in casos:
    confere(f'matriz marcador {nome_caso}', ok)
confere('matriz marcador: 54 casos, so Alex com '
        'marcador entra',
        len(casos) == 54 and all(ok for _, ok in casos))
# aereo nao entra (cruzado de sempre cobre)
confere('soco aereo pelas costas nao sorteia aqui',
        not pelas_costas('ALEX', 1, 1, 3.0,
                         'Soco Preciso pelas Costas',
                         0, False, atac_chao=False))
# contextos: treino/PvP/jogador nao sorteiam;
# attract j1 sorteia, j2 CPU sorteia
for desc, args, esperado in (
        ('Arcade CPU j2', (True, True, False, 'j2', False, False), True),
        ('sobrevivencia CPU j2', (True, True, False, 'j2', False, False), True),
        ('attract defensor j1', (True, True, False, 'j1', False, True), True),
        ('attract defensor j2', (True, True, False, 'j2', False, True), True),
        ('treino boneco/CPU', (True, True, True, 'j2', False, False), False),
        ('PvP amigo j2', (True, True, False, 'j2', True, False), False),
        ('jogador j1 fora attract', (True, True, False, 'j1', False, False), False),
        ('sem defesa (hitstun)', (True, False, False, 'j2', False, False), False),
        ('sem marcador', (False, True, False, 'j2', False, False), False)):
    confere(f'contexto {desc}', sorteia(*args) == esperado)

# frequencias por dificuldade (nunca sempre/nunca
# nunca), chefao um degrau acima com teto
random.seed(115)
for dif, chefe, esperado in ((0, False, 0.25),
                              (1, False, 0.55),
                              (2, False, 0.85),
                              (0, True, 0.55),
                              (1, True, 0.85),
                              (2, True, 0.85)):
    d = min(2, dif + 1) if chefe else dif
    chance = {0: 0.25, 2: 0.85}.get(d, 0.55)
    n = 20000
    trocou = sum(random.random() < chance
                 for _ in range(n)) / n
    confere(f'dificuldade {dif} chefao={chefe}: '
            f'troca ~{esperado:.0%} (nunca sempre)',
            abs(trocou - esperado) < 0.02,
            f'{trocou:.3f}')

# --- intactos: canonicos e kit dele ---
for trecho in ('vidaMax = 100f, velocidade = 488f',
               'danoSoco = 6f, danoChute = 7f, '
               'danoEspecial = 12f',
               '"ALEX" -> "CORTE PELAS COSTAS"',
               'l.costasT = 0.9f',
               '5984 subquadros em'):
    confere(f'intacto: {trecho}', trecho in KT)
confere('sem fogo/projétil novo no bloco',
        'projetil' not in bloco.lower() or
        'sem campo novo' in bloco)

print(f'\n{total - len(falhas)}/{total} verdes; '
      f'falhas: {falhas}')
raise SystemExit(1 if falhas else 0)
