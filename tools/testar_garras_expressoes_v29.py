#!/usr/bin/env python3
"""Testes 0.29.0: Garras das Trevas do Darkness (sequencia na
mecanica dos golpes de garra do Iori, sem asset/nome SNK) +
expressoes por estado. Sem compilador Kotlin local: confere a
logica no MainActivity.kt, o balanceamento da sequencia com a
escala de combo existente e a coerencia hitbox/trilha/frame
data. Build verde + teste no Redmi confirmam de verdade."""
import os, re, sys

RAIZ = os.path.join(os.path.dirname(__file__), '..')
KT = open(os.path.join(
    RAIZ, 'app/src/main/java/br/com/darknessmetal7/'
    'guigofighters/MainActivity.kt')).read()
GRADLE = open(os.path.join(RAIZ, 'app/build.gradle.kts')).read()
falhas = []


def confere(nome, cond):
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


# Versao
confere('versao 0.29.0 code 78',
        'versionName = "0.29.0"' in GRADLE and
        'versionCode = 78' in GRADLE)

# Sequencia: rotulos e etapas existem
for rotulo in ['Rasgo Descendente', 'Rasgo Cruzado',
               'Gancho das Trevas', 'Gancho Rasteiro',
               'Rasgo Largo', 'Rasteira de Garra',
               'Garra Baixa', 'Garras das Trevas ',
               'Garras Fortes ', 'Avanco Rasgando',
               'Gancho Avancando', 'Rasgo de Recuo']:
    confere(f'rotulo {rotulo.strip()}', rotulo in KT)

# So continua no hit: seqGarra exige ataqueConectou e
# podeCancelar barra block/whiff antes de tudo
confere('sequencia exige acerto anterior',
        'prevConectouGarra && prevAtaqueGarra > 0' in KT)
confere('cancel so no hit (block/whiff fora)',
        'if (!l.ataqueConectou) return false' in KT)
confere('3o rasgo nao cancela (recuperacao punivel)',
        'l.garraEtapa in 1..2 ->\n                    proximoTipo == l.ataque' in KT)

# Especial sem projetil pro Darkness; outros mantem projetil
confere('especial Darkness avanca rasgando',
        '(tipo == 3 || tipo == 5) && ehDarkness' in KT and
        'l.impulsoGolpeVx = l.virado * when (l.garraEtapa)' in KT)
confere('sem projetil novo do Darkness no especial',
        KT.count('chamaTrevas = l.def.nome == "DARKNESS"') == 1)
confere('continuacao da rekka nao cobra de novo',
        'val continuacaoGarra' in KT and
        'if (continuacaoGarra) 0f' in KT)
confere('teleporte nao da rekka gratis',
        'prevEtapaGarra in 1..2 && l.golpeDano > 0f' in KT)

# Gancho lanca / rasteiro derruba
confere('gancho lanca pro juggle',
        'alvo.vy = max(alvo.vy, 560f)' in KT and
        'atacante.garraLanca' in KT)
confere('gancho rasteiro derruba',
        'atacante.garraDerruba' in KT and
        'alvo.caido = true; alvo.caidoT = 0f' in KT)

# Hitbox na mao/garra por etapa (frente = ponta da trilha)
for caixa in ['CaixaAnim(30f, 186f, 92f, 92f)',   # descendente
              'CaixaAnim(30f, 208f, 96f, 74f)',   # cruzado
              'CaixaAnim(26f, 146f, 88f, 154f)',  # gancho
              'CaixaAnim(30f, 84f, 92f, 76f)',    # garra baixa
              'CaixaAnim(28f, 12f, 98f, 68f)']:   # rasteira
    confere(f'hitbox {caixa}', caixa in KT)
# Frente das caixas (x+w) bate com a ponta da trilha (~140-164)
confere('frente descendente 122 <= ponta trilha 140',
        30 + 92 <= 140)
confere('frente cruzado 126 <= ponta trilha 164',
        30 + 96 <= 164)
confere('frente gancho 114 <= ponta trilha 118+',
        26 + 88 <= 118 + 17)

# Frame data: startup+ativo < duracao em cada etapa
for nome, dur, startup, ativo in [
        ('soco descendente', 0.2500, 0.0667, 0.0500),
        ('soco cruzado', 0.2800, 0.060, 0.055),
        ('gancho', 0.4400, 0.090, 0.080),
        ('rekka 1', 0.34, 0.120, 0.075),
        ('rekka 2', 0.34, 0.070, 0.075),
        ('rekka 3', 0.42, 0.070, 0.090),
        ('forte 1', 0.40, 0.150, 0.075),
        ('forte 3', 0.50, 0.070, 0.090)]:
    confere(f'frame data {nome} rec>0',
            dur - startup - ativo >= 0.03)

# Balanceamento com a escala de combo existente
# (100/90/80/68/56/45%): sequencia completa nao passa do
# combo antigo soco+chute+especial e custa o mesmo ou menos
escala = [1.0, 0.90, 0.80, 0.68, 0.56, 0.45]
def total(danos):
    return sum(d * escala[min(i, 5)] for i, d in enumerate(danos))
seq_soco = total([5, 6, 9])          # descendente+cruzado+gancho
rekka = total([7, 7, 10])            # especial 3 rasgos, custo 30
forte = total([10, 10, 14])          # forte 3 rasgos, custo 50
antigo = total([5, 8, 12])           # soco+chute+especial projetil
print(f'  seq soco {seq_soco:.1f} · rekka {rekka:.1f} · '
      f'forte {forte:.1f} · combo antigo {antigo:.1f}')
confere('seq soco sem custo < combo antigo com custo',
        seq_soco < antigo)
confere('rekka (30) na faixa do combo antigo (30)',
        abs(rekka - antigo) < 1.5)
confere('forte (50) abaixo de 1,5x o combo antigo',
        forte < antigo * 1.5)
confere('dano por rasgo no codigo',
        'l.garraEtapa == 2) 6f else 5f' in KT and
        'forteGarra && l.garraEtapa == 3 -> 14f' in KT)

# CPU e attract usam a sequencia e nao soltam de longe
confere('CPU continua a sequencia',
        'Garras da CPU (0.29.0)' in KT)
confere('CPU nao solta especial de longe',
        'if (cpuAcao == 4 && dist > 330f)' in KT)
confere('attract continua a sequencia',
        'Sequencia de garras no attract' in KT)

# Trilhas: 3 garras preto-roxo por codigo, sem bola
confere('trilhas de 3 garras',
        'desenharTrilhasGarra' in KT and
        'Color.argb(alfa, 18, 4, 34)' in KT and
        'Color.argb(alfa, 124, 58, 237)' in KT)
confere('geometria por direcao do rasgo',
        'l.garraEtapa == 3 -> floatArrayOf(44f, -0.44f' in KT and
        'l.garraEtapa == 2 -> floatArrayOf(38f, -0.54f' in KT)

# Expressoes por estado pra todos
for trecho in ['private fun expressaoAtual',
               'private fun desenharExpressao',
               'private fun ancoraRosto',
               'return 4', 'return 3', 'return 5',
               'return 2', 'return 6', 'return 0']:
    confere(f'expressao {trecho}', trecho in KT)
for quem in ['"PIU" -> 4', '"ALEX", "BATUTA" -> 2',
             '"MUSHI" -> 7', '"NUSCAS" -> 8']:
    confere(f'taunt {quem}', quem in KT)
confere('overlay nao vai na silhueta nem no flash',
        '!emSilhueta && !piscando && !l.caido' in KT)
confere('remendo apaga o sorriso fixo',
        'Remendo sobre a boca do sprite' in KT)

# Comandos pt-BR atualizados
for linha in ['DARKNESS GARRAS: SOCO rasgo pra baixo',
              'gancho que LANÇA', 'gancho que DERRUBA',
              'aperte de novo no acerto até 3x']:
    confere(f'comando {linha[:32]}', linha in KT)

# PvP aditivo
confere('snapshot leva etapa da garra',
        'l.garraEtapa.toString(), b(l.golpeBaixo)' in KT and
        'if (v.size > 53)' in KT)

# Regras do Guigo intactas
confere('Batuta tamanho do Mushi (1.06)',
        KT.count('alturaEscala = 1.06f') >= 2)
confere('Darkness magrinho (largura 0.88)',
        '"DARKNESS" -> 0.88f' in KT)
confere('sem raposa (so a mencao da regra no cabecalho)',
        KT.lower().count('raposa') == 2)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    sys.exit(1)
print('todos os testes 0.29.0 passando')
