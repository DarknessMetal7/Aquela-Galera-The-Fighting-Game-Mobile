#!/usr/bin/env python3
"""MUSHI 6/6: AUDITORIA DA POSTURA (0.125.0).

A 0.124.0 fechou a CPU do kit dele; a auditoria
independente achou dois buracos reais:
(1) o Punho Sismico do Batuta entra no
aplicarDano como tipo 3/5 -- encostando na
postura do Mushi com o Batuta no chao a <200,
o contra-ataque projetava o Batuta e o Mushi
nao apanhava (projetil contra-atacado, contra
os COMANDOS). Agora aplicarDano recebe
projetil=true so da chamada do projetil e a
postura ignora projetil.
(2) a CPU adversaria respeitava a postura so
no soco/chute/CD: especial/frente/forte corpo
a corpo entravam e eram projetados de graca.
Agora respeita tambem esses (chance por
dificuldade, nunca sempre), exceto quem fura
de verdade: agarrao do espelho e Punho do
Batuta (ombrada dele respeita). Attract idem.

Parse na fonte + prova do bug no backup +
simulacao da condicao do contra-ataque e da
matriz de respeito. Sem Java/Kotlin local:
nao e o APK, nao prova o aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v125-mushi-postura-'
         'projetil.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: projetil sem marca '
        'e respeito so soco/chute',
        'projetil: Boolean' not in ANTES and
        'projetil = true' not in ANTES and
        '(cpuAcao == 2 || cpuAcao == 3) &&' in ANTES and
        'projetil: Boolean = false' in KT)

# --- aplicarDano: so a chamada do projetil marca ---
confere('aplicarDano recebe projetil=false por padrao',
        'parteSuper: Int = 0,\n'
        '                            projetil: Boolean = false)'
        in KT)
confere('so uma chamada marca projetil=true (a do Punho)',
        KT.count('projetil = true') == 1 and
        'else if (pr.forte) 5 else 3, contatoProj,\n'
        '                    projetil = true)' in KT)
confere('postura ignora projetil na condicao do contra',
        'alvo.def.nome == "MUSHI" && alvo.contraT > 0f &&\n'
        '            !projetil &&' in KT)
confere('tipo do projetil segue 3/5/10 (cancel/combo/chip)',
        'if (pr.superOnda) 10' in KT and
        'else if (pr.forte) 5 else 3' in KT)


# --- simulacao da condicao do contra-ataque ---
def contra(tipo, projetil=False, agarrao=False,
           atacante_chao=True, dist=150):
    return (not projetil and 1 <= tipo <= 8 and
            tipo != 4 and atacante_chao and
            not agarrao and dist < 200)


confere('simulacao: soco/chute/especial/frente/forte '
        'corpo a corpo sao contra-atacados',
        all(contra(t) for t in (1, 2, 3, 5, 7, 8)))
confere('simulacao: Punho tipo 3/5 e onda tipo 10 '
        'NAO sao contra-atacados',
        not contra(3, projetil=True) and
        not contra(5, projetil=True) and
        not contra(10, projetil=True) and
        not contra(10))
confere('simulacao: agarrao, golpe aereo e longe '
        'seguem furando a postura',
        not contra(3, agarrao=True) and
        not contra(2, atacante_chao=False) and
        not contra(1, dist=200))

# --- CPU adversaria: matriz de respeito ---
cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
confere('respeito cobre especial/frente/forte com '
        'excecao do espelho e do Punho',
        'cpuAcao == 4 || cpuAcao == 9 ||' in cpu and
        'cpuAcao == 12' in cpu and
        'j2.def.nome != "MUSHI"' in cpu and
        '(j2.def.nome != "BATUTA" ||' in cpu and
        'cpuAcao == 9' in cpu)


def respeita(acao, nome):
    if acao in (2, 3):
        return True
    if acao in (4, 9, 12):
        return nome != 'MUSHI' and \
            (nome != 'BATUTA' or acao == 9)
    return False


elenco = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
          'MUSHI', 'ALEX']
confere('matriz: soco/chute de todos respeitam; '
        'unico/recuo de ninguem',
        all(respeita(a, n) for a in (2, 3)
            for n in elenco) and
        not any(respeita(a, n) for a in (7, 10)
                for n in elenco))
confere('matriz: especial/frente/forte corpo a corpo '
        'respeitam (Darkness/Nuscas/Piu/Alex)',
        all(respeita(a, n) for a in (4, 9, 12)
            for n in ('DARKNESS', 'NUSCAS', 'PIU',
                      'ALEX')))
confere('matriz: agarrao do espelho e Punho do Batuta '
        'furam; ombrada do Batuta respeita',
        not any(respeita(a, 'MUSHI') for a in (4, 9, 12)) and
        not respeita(4, 'BATUTA') and
        not respeita(12, 'BATUTA') and
        respeita(9, 'BATUTA'))
confere('chance do respeito segue por dificuldade, '
        'nunca sempre (25/55/85)',
        '0 -> 0.25f; 2 -> 0.85f' in cpu and
        'else -> 0.55f' in cpu)

# --- attract espelha ---
attract = KT[KT.index('attractCpuT -= dt'):]
attract = attract[:attract.index('recordesPadrao')]
confere('attract espelha respeito especial/frente '
        'com as mesmas excecoes',
        'attractCpuAcao == 4 ||' in attract and
        'attractCpuAcao == 9' in attract and
        'j1.def.nome != "MUSHI"' in attract and
        '(j1.def.nome != "BATUTA" ||' in attract and
        'attractCpuAcao == 9' in attract)

# --- COMANDOS e intactos ---
confere('COMANDOS ensina projetil furando a postura',
        'agarrão e projétil furam a postura' in KT and
        'golpe de longe/no ar não é contra-atacado'
        in KT)
confere('kit da 0.124.0 segue inteiro (CPU dele)',
        '0.124.0 CPU DO MUSHI' in KT and
        'chanceKitM' in KT and
        'JUDÔ QUE JOGA LONGE' in KT)
confere('super canonico 70/25 e dano dele intactos',
        '"MUSHI" -> listOf(11f, 5f, 52f, 25f)' in KT and
        'l.energia -= 70f' in KT and
        'danoEspecial = 16f' in KT)
confere('protocolo sem campo novo (contraT ja viajava)',
        'l.contraT.toString()' in KT and
        'l.contraT = f(54)' in KT)
cab = KT.split('Mobile 0.125.0')[1].split(
    'Mobile 0.124.0')[0]
confere('sem raposa/raio novo no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', '') and
        'raio' not in cab.replace('sem raposa/', '')
        .replace('raio/avental', '')
        .replace('poses com\n *  raio', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
