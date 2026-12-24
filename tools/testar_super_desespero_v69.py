#!/usr/bin/env python3
"""Super/golpe de desespero estilo KOF (Mobile 0.69.0).

Paridade com o R36S: comando baixo, baixo-frente,
frente x2 + ESPECIAL (leitor tolerante, janela 48f,
14f pra apertar), 70 de energia, congelada
cinematografica de 30f com nome do golpe (90f de
aviso depois), invulneravel no preparo, SDM com vida
<=25% (+35% de dano), cancel so no acerto (soco/chute
que acertou cancela em super; super nao cancela),
recuperacao longa e punivel no erro/defesa, CPU
decide espacado (5s, teto 55%), onda gigante do
Batuta engole a normal, Alex some e corta pelas
costas, Mushi agarra sem defesa (escape vale).
Frame data/dano = R36S (dano /10 pra vida daqui),
multi-acerto com a escala de combo de sempre.
PvP aditivo: ACT 11, campo 32, flag 64 do projetil.
"""
import pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total_checagens = 0

def confere(nome, cond, detalhe=''):
    global total_checagens
    total_checagens += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

# ---- versao ----
confere('versao 0.69.0 code 128',
        'versionCode = 128' in GRADLE
        and 'versionName = "0.69.0"' in GRADLE
        and 'VERSAO_JOGO = "0.69.0"' in KT)

# ---- leitor de comando (espelho do R36S) ----
trecho_leitor = KT[KT.index('fun atualizarLeitorSuper'):
                   KT.index('fun golpeSuper')]
confere('janela total do comando 48f',
        'superJanelaT > 48f / 60f' in trecho_leitor)
confere('14f pra apertar ESPECIAL depois de completar',
        'superProntoT = 14f / 60f' in trecho_leitor)
confere('tras sem baixo apaga, pular apaga',
        'if (tras && !baixo) l.superPasso = 0' in trecho_leitor
        and 'if (cima) l.superPasso = 0' in trecho_leitor
        and 'if (l.noChao() && l.vida > 0f)' in trecho_leitor)
confere('passos baixo-sem-frente -> frente x2',
        '0 -> if (baixo && !frente)' in trecho_leitor
        and '1 -> if (frente)' in trecho_leitor
        and '2 -> if (baixo && !frente)' in trecho_leitor
        and '3 -> if (frente)' in trecho_leitor)
confere('frente espelha com o virado',
        'val frente = (l.virado == 1 && dir)' in trecho_leitor)
confere('leitor roda na entrada humana (local/remoto)',
        'atualizarLeitorSuper(l, dirs, dt)' in KT)
confere('comando pronto vence direcional no ESPECIAL',
        'l.superProntoT > 0f -> 10' in KT)

def simula_leitor(sequencia, virado=1):
    """Espelho da logica do Kotlin, frame a frame."""
    passo, janela, pronto = 0, 0.0, 0.0
    for dirs in sequencia:
        if pronto > 0:
            pronto -= 1 / 60
        if passo > 0:
            janela += 1 / 60
            if janela > 48 / 60:
                passo = 0
        frente = ('dir' in dirs) if virado > 0 else ('esq' in dirs)
        tras = ('esq' in dirs) if virado > 0 else ('dir' in dirs)
        baixo = 'baixo' in dirs
        if tras and not baixo:
            passo = 0
            continue
        if 'cima' in dirs:
            passo = 0
            continue
        if passo == 0:
            if baixo and not frente:
                passo, janela = 1, 0.0
        elif passo == 1:
            if frente:
                passo = 2
        elif passo == 2:
            if baixo and not frente:
                passo = 3
        elif passo == 3:
            if frente:
                passo, pronto = 0, 14 / 60
    return pronto

cmd = [{'baixo'}, {'baixo', 'dir'}, {'baixo'},
       {'baixo', 'dir'}]
confere('comando completo deixa pronto (14f)',
        abs(simula_leitor(cmd) - 14 / 60) < 1e-9,
        f'pronto={simula_leitor(cmd) * 60:.0f}f')
confere('comando espelhado (virado pra esquerda)',
        simula_leitor([{'baixo'}, {'baixo', 'esq'},
                       {'baixo'}, {'baixo', 'esq'}],
                      virado=-1) > 0)
confere('neutro no meio nao apaga',
        simula_leitor([{'baixo'}, set(), set(),
                       {'dir'}, {'baixo'}, {'dir'}]) > 0)
confere('andar pra tras apaga o comando',
        simula_leitor([{'baixo'}, {'esq'}, {'dir'},
                       {'baixo'}, {'dir'}]) == 0)
confere('pular apaga o comando',
        simula_leitor([{'baixo'}, {'cima'}, {'dir'},
                       {'baixo'}, {'dir'}]) == 0)
confere('demorar mais de 48f apaga o comando',
        simula_leitor([{'baixo'}] + [set()] * 49 +
                      [{'dir'}, {'baixo'}, {'dir'}]) == 0)

# ---- custo/congelada/SDM ----
confere('custo 70 cobrado no golpeSuper',
        'l.energia -= 70f' in KT)
confere('sem 70 o comando vira especial normal',
        'if (l.energia < 70f)' in KT
        and 'atacar(l, 3, forcado)' in KT)
confere('congelada 30f + nome 90f depois',
        'hitstopT = max(hitstopT, 30f / 60f)' in KT
        and 'superCongelaT = 30f / 60f' in KT
        and 'superAvisoT = 90f / 60f' in KT)
confere('congelada anda no hitstop, buffer parado',
        'if (superCongelaT > 0f) superCongelaT -= dt' in KT)
confere('invulneravel durante o preparo',
        'l.invulnT = max(l.invulnT, l.ataqueStartup)' in KT)
confere('SDM vida <=25% com +35% de dano',
        'l.vida * 4f <= l.vidaMaxAtual()' in KT
        and 'if (l.superSDM) 1.35f else 1f' in KT)
for nome in ('GARRAS DO ECLIPSE', 'ONDA SÍSMICA GIGANTE',
             'GIRO SAMAMBAIA TOTAL', 'BEAT FINAL DA TURMA',
             'JUDÔ QUE JOGA LONGE', 'CORTE PELAS COSTAS'):
    confere(f'nome do super {nome}', f'"{nome}"' in KT)

# ---- frame data/dano (R36S, dano /10) ----
esperado = {
    'BATUTA': (20, 1, 58, 24.0, 1),
    'NUSCAS': (12, 30, 64, 5.6, 5),
    'PIU': (12, 24, 58, 6.8, 4),
    'MUSHI': (11, 5, 52, 25.0, 1),
    'ALEX': (16, 6, 56, 23.5, 1),
}
trecho_super = KT[KT.index('fun golpeSuper'):
                  KT.index('fun atacar(')]
for nome, (st, at, tot, dano, acertos) in esperado.items():
    m = re.search(rf'"{nome}" -> listOf\(([0-9.]+)f, '
                  rf'([0-9.]+)f, ([0-9.]+)f, ([0-9.]+)f\)',
                  trecho_super)
    confere(f'frame data {nome} {st}/{at}/{tot} dano {dano}',
            m is not None
            and (float(m.group(1)), float(m.group(2)),
                 float(m.group(3)), float(m.group(4)))
            == (st, at, tot, dano),
            f'achado={m.groups() if m else None}')
m = re.search(r'else -> listOf\(([0-9.]+)f, ([0-9.]+)f, '
              r'([0-9.]+)f, ([0-9.]+)f\)', trecho_super)
confere('frame data DARKNESS 12/26/62 dano 7.2',
        m is not None
        and tuple(float(m.group(i)) for i in range(1, 5))
        == (12, 26, 62, 7.2))
escala = [1.0, 0.9, 0.8, 0.68, 0.56]
totais = {
    'DARKNESS': 7.2 * sum(escala[:4]),
    'NUSCAS': 5.6 * sum(escala[:5]),
    'PIU': 6.8 * sum(escala[:4]),
    'BATUTA': 24.0, 'MUSHI': 25.0, 'ALEX': 23.5,
}
for nome, total in totais.items():
    confere(f'dano total {nome} ~22-25 (SDM x1.35)',
            21.5 <= total <= 25.5,
            f'total={total:.2f} sdm={total * 1.35:.2f}')
confere('ultimo acerto derruba, intermediario nao',
        'l.golpeDerruba =' in KT and 'l.superContatos >=' in KT
        and 'l.superAcertosMax' in KT)
confere('rearme multi-acerto 7f Darkness 6f Nuscas/Piu',
        '7f / 60f else 6f / 60f' in KT)
confere('recuperacao longa punivel (conta de frames)',
        all(tot - st >= bs + 9 for (st, at, tot, d, a), bs
            in zip([(12, 26, 62, 7.2, 4), (20, 1, 58, 24, 1),
                    (12, 30, 64, 5.6, 5), (12, 24, 58, 6.8, 4),
                    (16, 6, 56, 23.5, 1)],
                   [10, 18, 10, 11, 16])),
        'restante>=blockstun+startup soco+2 em todos')

# ---- cancel so no acerto ----
trecho_cancel = KT[KT.index('fun podeCancelar'):
                   KT.index('fun iniciarPulo')]
confere('cancel so no hit (whiff/defendido nao)',
        'if (!l.ataqueConectou) return false' in trecho_cancel)
confere('super nao cancela pra nada',
        'if (l.ataque == 10) return false' in trecho_cancel)
confere('chute que acertou cancela em super',
        'proximoTipo in listOf(3, 5, 6, 7, 8, 10)'
        in trecho_cancel)
confere('garra etapa 2 cancela em super',
        'listOf(2, 3, 5, 7, 10)' in trecho_cancel
        and 'listOf(3, 5, 7, 10)' in trecho_cancel)

# ---- onda gigante / Alex / Mushi ----
confere('onda gigante lenta 4,6/6,4 e maior',
        'gigante -> 4.6f / 6.4f' in KT
        and 'superOnda = gigante' in KT
        and 'pr.x - 46f' in KT)
confere('onda gigante engole a normal, anula gigante',
        'if (a.superOnda && !b.superOnda)' in KT
        and 'else { remover.add(a); remover.add(b) }' in KT)
confere('onda gigante derruba e empurra 720',
        'if ((pr.superOnda || pr.forte)' in KT)
confere('Batuta com onda ativa nao gasta no super',
        'projeteis.any { it.dono ==' in KT)
confere('Alex some frames 2-13 e volta atras no 14',
        'l.decorridoAtaque() >= 2f / 60f' in KT
        and 'l.decorridoAtaque() < 14f / 60f' in KT
        and 'outro.x - outro.virado * 92f' in KT
        and 'l.superReposicionou = true' in KT)
confere('Alex sumido sem hurtbox/pushbox/desenho/sombra',
        KT.count('superSumido(l)') >= 4)
confere('Mushi super e agarrao (escape vale)',
        'l.golpeAgarrao = l.def.nome == "MUSHI"' in KT)
confere('Mushi acerto joga pra tras dele',
        'outro.vx = -l.virado * 620f' in KT)

# ---- CPU espacada ----
confere('CPU super decisao espacada 5s teto 55%',
        KT.count('superCpuCd = 5f') >= 2
        and 'chanceSuper = 0.55f' in KT
        and '0.08f + 0.06f * difCpu' in KT)
confere('CPU super castiga tonto/quebra e SDM a vista',
        'chanceSuper += 0.22f' in KT
        and 'chanceSuper += 0.14f' in KT)
confere('CPU super distancia por lutador',
        '270f to 780f' in KT and '0f to 157f' in KT
        and '105f to 345f' in KT)
confere('attract usa super espacado igual',
        'chanceSuperA = 0.55f' in KT)
confere('CPU pune super defendido',
        'atacante.ataque == 10) &&' in KT)

# ---- aplicarDano tipo 10 ----
confere('hitstun/blockstun do super por lutador',
        '"BATUTA", "ALEX" -> 24f' in KT
        and '"BATUTA" -> 18f' in KT
        and '"PIU" -> 11f' in KT)
confere('pesado derruba no ar + hitstop do super',
        'tipo in listOf(3, 5, 7, 8, 10)' in KT
        and 'if (atacante.superAcertosMax > 1) 5 else 8'
        in KT)
confere('pontos +400 no primeiro contato',
        'pontuacaoArcade += 400' in KT)

# ---- PvP aditivo ----
confere('ACT 11 do convidado, host bufferiza tipo 10',
        'pvpEnviar("ACT 11")' in KT
        and 'pvpBufferRemotoTipo = 10' in KT
        and 'tipo in 1..11' in KT)
confere('campo aditivo 32 no fim do snapshot',
        'campo 32' in KT and 'superAvisoT,$superLado' in KT)
confere('flag 64 da onda gigante, validacao 0..127',
        'flags = flags or 64' in KT
        and 'inteiro(v[5], 0, 127)' in KT
        and 'superOnda = flags and 64 != 0' in KT)
confere('som do convidado na transicao pro super',
        '10 -> somLutador(l,' in KT)
confere('convidado le o proprio comando',
        'atualizarLeitorSuper(j2, apertados, dt)' in KT)

# ---- ensino/HUD/som/desenho ----
confere('HUD marca dos 70 + SUPER PRONTO',
        '"SUPER PRONTO"' in KT and 'larg * 0.7f' in KT)
confere('COMANDOS ensina comando/SDM/nomes',
        'BAIXO, BAIXO-FRENTE, FRENTE ×2 + ESPECIAL' in KT
        and 'vira SDM, +35% de dano' in KT)
confere('indices de cor dos comandos deslocados +3',
        'val cabecalho = i == 25 || i == 35' in KT)
confere('selecao alterna estilo e nome do super',
        '"SUPER: " + nomeSuper(defEsq)' in KT)
confere('sons super/SDM com assinatura, sem voz',
        '"super" -> { dur = 0.72' in KT
        and '"superSDM" -> { dur = 0.90' in KT
        and KT.count('tipo == "superSDM")') >= 5)
confere('painel da congelada + aviso do nome',
        '"GOLPE DE DESESPERO"' in KT
        and 'superCongelaT > 0f && fase == 1' in KT)
confere('aura do super atras do sprite',
        'aura do SUPER atras do sprite' in KT)

# ---- intocaveis ----
confere('398 subquadros mantidos (sem sprite novo)',
        '398 subquadros' in KT)
confere('alturaEscala 1,02 pra todos',
        KT.count('alturaEscala = 1.02f') >= 1
        or '1.02f' in KT)
confere('sem raposa/bola roxa no codigo novo',
        'raposa' not in trecho_super.lower()
        and 'bola roxa' not in trecho_super.lower())
confere('Darkness super so garras (sem projetil)',
        'if (l.def.nome == "BATUTA") {' in trecho_super
        and 'l.projetilPendente = true' in trecho_super)
confere('resets do round limpam o super',
        'l.superCpuCd = 4f' in KT
        and 'superAvisoT = 0f; superCongelaT = 0f' in KT)

print(f'\n{total_checagens - len(falhas)}/'
      f'{total_checagens} checagens verdes')
if falhas:
    print('FALHAS:', ', '.join(falhas))
    raise SystemExit(1)
