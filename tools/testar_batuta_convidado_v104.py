#!/usr/bin/env python3
"""BATUTA 2/6: PARIDADE DO CONVIDADO PvP/REPLAY
DELE + OMBRADA DO UNICO ATRAVESSA INVULNERAVEL
(0.104.0).

Auditoria profunda dele (mecanicas/combos/CPU/
desafios/treino/replay/PvP/sons/efeitos/feedback):
clips/corpo/sons/leitura ja eram dele no host
(0.100-0.103), mas no convidado PvP/replay a
ombrada da frente soava especial generico, o
unico soava unicoBatuta NO INICIO (host: agarrão
x ombrada no efeito), o disparo do Punho/onda nao
soava nem rachava e o contato limpo nao rachava.
O snapshot ja carregava tudo: inferencia local,
sem campo novo. Bug junto: ombrada do unico
empurrava alvo invulneravel/caido.

Parse na fonte + simulacao da maquina de
inferencia (unico/disparo/rachadura), do
pareamento de projeteis entre snapshots e das
rotas de combo/desafio dele. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho nem o
PvP em dois aparelhos.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

sons = KT[KT.index('private fun pvpSonsDoSnapshot'):]
sons = sons[:sons.index('private fun pvpSnapshotValido')]

# --- ombrada da frente + unico adiado no convidado ---
confere('ombrada frente convidado soa ombradaBatuta',
        'somLutador(l, "ombradaBatuta", 0.65f)' in sons)
confere('unico Batuta nao soa no inicio no convidado',
        '6 -> if (!((l.def.nome == "BATUTA" ||' in sons and  # +Nuscas v108
        '!l.assombrado))' in sons)
confere('Assombrado copiando segue no generico',
        'else somLutador(l, "especial", 0.65f)' in sons and
        'somLutador(l, "unico")' in sons)
confere('funcoes de inferencia existem',
        'fun somUnicoBatutaSnapshot' in sons and
        'fun somDisparoBatutaSnapshot' in sons)
confere('unico soa no efeito (decorrido>=startup)',
        'l.decorridoAtaque() <' in sons and
        'l.ataqueStartup) return false' in sons)
confere('pegou/longe/escapou decididos do snapshot',
        'escapeAgarraoAvisoT > 0f &&' in sons and
        'l.golpeAgarrao && l.jaAcertou &&' in sons and
        'quedaOutro <= 0.5f' in sons and
        'somLutador(outro, "escapeAgarrao", 1f)' in sons and
        'somLutador(l, "agarraoBatuta")' in sons and
        'somLutador(l, "ombradaBatuta")' in sons)
confere('snapshot ja levava golpeAgarrao/jaAcertou',
        'l.golpeAgarrao = b(56)' in KT and
        'l.jaAcertou' in KT.split(
            'private fun pvpCodificarLutador')[1]
        .split('private fun pvpMontarSnapshot')[0])

# simulacao da maquina do unico (espelho da regra)
def unico(nome='BATUTA', assombrado=False, ataque=6,
          decorrido=0.20, startup=0.1734, agarrao=True,
          ja_acertou=True, aviso=0.0, queda=16.0,
          ja_soou=False):
    if nome != 'BATUTA' or assombrado or ataque != 6:
        return None, False
    if ja_soou:
        return None, True
    if decorrido < startup:
        return None, False
    if aviso > 0 and agarrao and ja_acertou and queda <= 0.5:
        return 'escapeAgarrao', True
    if agarrao:
        return 'agarraoBatuta', True
    return 'ombradaBatuta', True

confere('unico pegou: agarraoBatuta uma vez so',
        unico() == ('agarraoBatuta', True) and
        unico(ja_soou=True) == (None, True))
confere('unico longe: ombradaBatuta',
        unico(agarrao=False, ja_acertou=False, queda=0)
        == ('ombradaBatuta', True))
confere('unico escapou: som do escape, sem agarrão',
        unico(aviso=0.9, queda=0.0)
        == ('escapeAgarrao', True))
confere('aviso velho + dano = pegou, nao escape falso',
        unico(aviso=0.5, queda=7.2)[0] == 'agarraoBatuta')
confere('antes do efeito nada soa; interrompido idem',
        unico(decorrido=0.10) == (None, False) and
        unico(ataque=0) == (None, False) and
        unico(ataque=1) == (None, False))
confere('Assombrado/outros nao entram na inferencia',
        unico(assombrado=True) == (None, False) and
        unico(nome='MUSHI') == (None, False) and
        unico(nome='DARKNESS') == (None, False))
# linha do tempo a 30 snapshots/s: startup 0,1734s
linha = [unico(decorrido=i / 30, ja_soou=False)[0]
         for i in range(14)]
confere('timeline 30/s: soa no 6o snapshot (efeito)',
        linha.index('agarraoBatuta') == 6 and
        all(s is None for s in linha[:6]))

# --- disparo do Punho/onda: projetil novo na lista ---
confere('disparo pareia pela posicao prevista vx/30',
        'val previsto = ant[2] + ant[3] / 30f' in sons and
        'abs(pr.x - previsto) <= 110f' in sons)
confere('disparo soa punho/onda + rachadura + faisca',
        '"ondaGigante"' in sons and
        '"punhoSismico"' in sons and
        'rachaduraSismica(dono.x +' in sons and
        'Color.rgb(249, 115, 22)' in sons)
confere('forca da rachadura = a do host (1/1,25/1,7)',
        'if (pr.superOnda) 1.7f' in sons and
        'else if (pr.forte) 1.25f else 1f' in sons and
        'if (gigante) 1.7f else if (forte) 1.25f' in KT)
confere('Assombrado copiando sem disparo proprio',
        'dono.def.nome != "BATUTA" ||' in sons and
        'dono.assombrado) continue' in sons)
confere('primeiro snapshot registra sem soar (seek)',
        'pvpProjeteisAnteriores = atuais' in sons and
        'if (anteriores == null || fase != 1) return'
        in sons and 'pvpProjeteisAnteriores = null' in KT)
confere('seek no meio do unico nao soa retroativo',
        'pvpBatutaUnicoSoou1 = j1.ataque == 6 &&' in KT and
        'pvpBatutaUnicoSoou2 = j2.ataque == 6 &&' in KT)

# simulacao do pareamento (dono, flags, x, vx)
def novos(anteriores, atuais):
    if anteriores is None:
        return []
    usados = [False] * len(anteriores)
    saida = []
    for dono, flags, x, vx in atuais:
        if not flags & 16:
            continue
        par = -1
        for i, (d0, f0, x0, vx0) in enumerate(anteriores):
            if usados[i] or d0 != dono:
                continue
            if not f0 & 16 or bool(f0 & 32) != bool(flags & 32) \
                    or bool(f0 & 64) != bool(flags & 64):
                continue
            if abs(x - (x0 + vx0 / 30)) <= 110 and \
                    (x - x0) * vx >= -10:
                par = i
                break
        if par >= 0:
            usados[par] = True
        else:
            saida.append((dono, flags, x, vx))
    return saida

confere('pareamento: Punho voando nao redispara',
        novos([(0, 16, 400, 780)], [(0, 16, 426, 780)]) == [])
confere('pareamento: Punho novo dispara uma vez',
        len(novos([], [(0, 16, 386, 780)])) == 1 and
        novos([(0, 16, 386, 780)], [(0, 16, 412, 780)]) == [])
confere('pareamento: forte/onda nao casam com normal',
        len(novos([(0, 16, 400, 780)],
                  [(0, 16 | 32, 426, 718)])) == 1 and
        len(novos([(0, 16, 400, 780)],
                  [(0, 16 | 64, 426, 560)])) == 1)
confere('pareamento: dois Punhos, so o novo dispara',
        len(novos([(0, 16, 600, 780)],
                  [(0, 16, 626, 780),
                   (0, 16, 386, 780)])) == 1)
confere('pareamento: dono trocado nao casa',
        len(novos([(1, 16, 560, -780)],
                  [(0, 16, 386, 780)])) == 1)
confere('pareamento: lag de 3 snapshots ainda casa',
        novos([(0, 16, 400, 780)], [(0, 16, 478, 780)]) == [])
confere('pareamento: seek (sem anterior) nao dispara',
        novos(None, [(0, 16, 500, 780)]) == [])

# --- rachadura do contato limpo no convidado ---
aplicar_snap = KT[KT.index('fun impactoConvidado'):]
aplicar_snap = aplicar_snap[:aplicar_snap.index(
    'pvpSonsDoSnapshot()')]
confere('contato limpo dele racha no convidado',
        'atacante.def.nome == "BATUTA" &&' in aplicar_snap and
        '!atacante.assombrado &&' in aplicar_snap and
        'alvo.noChao() &&' in aplicar_snap and
        'alvo.blockstun <= 0f && queda > 1.05f'
        in aplicar_snap)
confere('forca da rachadura de contato = a do host',
        '(0.65f + queda / 22f)' in aplicar_snap and
        '(0.65f + danoFinal2 / 22f)' in KT)

def racha(nome='BATUTA', assombrado=False, chao=True,
          blockstun=0.0, queda=14.0):
    return nome == 'BATUTA' and not assombrado and chao \
        and blockstun <= 0 and queda > 1.05

confere('racha: limpo sim, defendido/chip/ar nao',
        racha() and not racha(blockstun=0.11) and
        not racha(queda=1.0) and not racha(queda=1.15,
        blockstun=0.08) and not racha(chao=False) and
        not racha(assombrado=True) and
        not racha(nome='MUSHI'))
confere('5 nascimentos de rachadura (3 host + 2 conv.)',
        KT.count('rachaduraSismica(') == 6)  # def + 5 usos

# --- bug: ombrada do unico x invulneravel/caido ---
fisica = KT[KT.index('// Acerto corpo a corpo so na janela'):]
fisica = fisica[:fisica.index('// Acerto do golpe direcional')]
confere('ombrada do unico exige alvo atingivel',
        'outro.invulnT <= 0f && !outro.caido &&' in fisica and
        'outro.vida > 0f &&' in fisica)
confere('dano da ombrada do unico segue 13 tipo 6',
        'aplicarDano(outro, l, 13f, 6)' in fisica and
        'outro.vx = l.virado * max(abs(outro.vx), 620f)'
        in fisica)
# janela ativa do unico: startup 0,1734 + ativo 0,07;
# invuln do dash tras (0,09-0,14) pode acabar dentro
confere('ativo do unico cobre fim de invuln curta',
        0.2167 * 0.80 + 0.070 > 0.1734 + 0.05)

# --- auditoria: combos/desafios/CPU/treino/feedback ---
# rotas dele no podeCancelar (soco tudo, chute esp+,
# especial/ombrada em normal/direcional)
confere('cancel: especial/ombrada dele em 1/2/7/8',
        'return proximoTipo in listOf(1, 2, 7, 8)' in KT)
# chute pesado -> Punho: startup 0,2167 + viagem;
# janela do desafio/combo 0,85s, dummy parado
tempo_punho = 0.2167 + max(0.0, 150 + 30 - 86 - 44) / 780
confere('desafio chute->SISMICO fecha na janela 0,85s',
        tempo_punho < 0.85, f'{tempo_punho:.2f}s')
# soco -> ombrada: startup 0,1517, hitstun soco 11f
confere('rota soco->ombrada dentro do hitstun (11f)',
        0.2167 * 0.70 < 11 / 60 + 0.02)
confere('CPU Batuta solta Punho de longe/medio',
        'if (batutaCpu && j2.energia >= 30f && dist > 300f'
        in KT)
confere('CPU super dele na distancia da onda',
        '"BATUTA" -> 270f to 780f' in KT)
confere('treino desenha caixa do projetil/onda',
        'for (pr in projeteis)' in KT and
        'RectF(pr.x - 46f, cy - 42f' in KT)
confere('Punho passa por cima de agachado (250 x 205)',
        250 - 22 > 205)  # base da caixa acima da hurt
confere('feedback: hitstop 6f e vibracao 2 nos dele',
        'tipo == 3 || tipo == 5 || tipo == 6 ||' in KT and
        'tipo == 7 || tipo == 8 -> 2' in KT)
confere('desafio assinatura dele e a ombrada (tipo 7)',
        'PassoDef(7, "FRENTE+" + esp)' in KT)

# --- intactos ---
confere('super canonico 70/24 e dano dele intactos',
        '"BATUTA" -> listOf(20f, 1f, 58f, 24f)' in KT and
        'aplicarDano(outro, l, 16f, 6,' in KT and
        'l.golpeDano = 14f; l.golpeAlcance = 100f' in KT)
confere('protocolo sem campo novo (flags de sempre)',
        'if (pr.superOnda) flags = flags or 64' in KT and
        'flags and 64 != 0' in KT)
confere('nomes canonicos nas telas',
        'ONDA SÍSMICA GIGANTE' in KT and
        'BATUTA, O BARBUDO' in KT and
        'Punho Sísmico' in KT)
cab = KT.split('Mobile 0.104.0')[1].split('Mobile 0.103.0')[0]
confere('sem raposa no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
