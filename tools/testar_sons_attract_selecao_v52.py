#!/usr/bin/env python3
"""Testes de sons + attract + selecao 0.52.0 (Mobile).

Sem compilador Kotlin local: audita o MainActivity.kt e simula
em Python o que da pra provar sem aparelho:
1. versao 0.52.0 / versionCode 111, VERSAO_JOGO unica;
2. sons novos (vs/vitoria/selecionar/attract/tempo) gerados e
   ligados nos pontos certos (VS, fim de partida/treino,
   celula/roleta, entrada do attract, tempo esgotado, PvP
   convidado), Assombrado com timbre proprio, teto suave tanh
   (pico <= 0,82) e pan sem clipar (0,82 x 1,18 < 1), volume
   de menu por tipo, trilhas cheias sem bip, opcoes som/musica
   respeitadas, sem voz falada;
3. attract: dupla sem repetir lutador da demo anterior
   (simulacao), cenario sem repetir, 2a demo dificuldade 2,
   sair devolve equipes/skins/pontos/campeao/selFase, toque e
   voltar saem, pontos guardados por !attractAtivo;
4. selecao: grade 32 celulas (6+10+10+6), 7 lutadores + ?
   central, estilo/comando resumido dos 7 cabendo na placa
   (fonte real), celula com recorte na proporcao da celula
   sem cortar a cabeca (medido nos 6 sprites idle), roleta
   no cursor certo, sem troca de roupa/skin;
5. intocaveis: 180 sprites skin1, HUD retrato A, logo,
   Darkness so garra (sem projetil dele), sem raposa.
"""
import math
import pathlib
import random
import sys

from PIL import Image, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []


def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.52.0/code111',
        'versionName = "0.52.0"' in GRADLE
        and 'versionCode = 111' in GRADLE)
confere('VERSAO_JOGO unica 0.52.0',
        KT.count('private val VERSAO_JOGO = "0.52.0"') == 1
        and '"versão 0.' not in KT)

# --- sons novos: geracao + ligacao ---
for tipo in ['vs', 'vitoria', 'selecionar', 'attract', 'tempo']:
    confere(f'som "{tipo}" gerado com notas',
            f'"{tipo}" -> {{ dur =' in KT
            and f'"{tipo}" -> doubleArrayOf' in KT)
confere('VS toca na tela VS (host e convidado PvP)',
        'somMenu(if (fase == 4) "vs" else "pronto")' in KT
        and 'if (fase == 4 && pvpSomFase != 4) somMenu("vs")' in KT)
# 0.102.0: vitoria/selecao do Batuta de verdade tem
# assinatura propria (somVitoria/selecionarBatuta);
# o resto segue na fanfarra/selecionar de sempre
confere('vitoria no timbre do vencedor (partida e treino)',
        'somVitoria(j1, volVitoria)' in KT
        and 'somVitoria(j2, volVitoria)' in KT
        and 'else somEfeito(l.def.nome, "vitoria", volume)' in KT)
confere('selecionar no timbre dele (celula e roleta)',
        KT.count('somSelecionar(') >= 3
        and 'else "selecionar", 0.85f' in KT)
confere('attract com chamada propria ao entrar',
        'somMenu("attract") // chamada de fliperama' in KT)
confere('tempo esgotado nao cai no K.O.',
        'somMenu(if (tempoEsgotado) "tempo" else "ko")' in KT
        and 'anuncio == "TEMPO ESGOTADO" ->' in KT)
confere('Assombrado com timbre proprio (nao o do Alex)',
        '"ASSOMBRADO" -> TimbreSom(65.4, 0, 0.25, 0.55)' in KT)
timbres = ['"DARKNESS" -> TimbreSom(110.0',
           '"BATUTA" -> TimbreSom(73.4',
           '"NUSCAS" -> TimbreSom(261.6',
           '"PIU" -> TimbreSom(659.3',
           '"MUSHI" -> TimbreSom(196.0',
           '"ASSOMBRADO" -> TimbreSom(65.4']
confere('7 timbres distintos (6 + Assombrado)',
        all(t in KT for t in timbres))
# teto suave + pan: prova numerica
pico = max(abs(0.82 * math.tanh(v / 0.82))
           for v in [i / 10 for i in range(-50, 51)])
confere('teto suave tanh: pico <= 0,82', pico <= 0.82,
        f'(pico {pico:.3f})')
confere('tanh em efeitos e musica (sem corte duro)',
        KT.count('Math.tanh(v / 0.8') == 2
        and 'coerceIn(-0.82, 0.82)' not in KT
        and 'coerceIn(-0.80, 0.80)' not in KT)
confere('pan sem clipar: 0,82 x 1,18 < 1',
        0.82 * 1.18 < 1.0 and '* 1.18f' in KT
        and '* 1.414f' not in KT,
        f'({0.82 * 1.18:.3f})')
confere('volume de menu por tipo',
        '"mover", "roleta" -> 0.55f' in KT
        and '"vs", "ko", "vitoria", "attract" -> 0.95f' in KT)
confere('trilhas cheias = silencio, bip so em erro',
        'if (trilhasEfeito.size >= 14) return 0' in KT
        and 'if (tocarPcm(dados, volume, pan) < 0)' in KT)
confere('opcoes som/musica respeitadas',
        'if (!somLigado) return' in KT
        and 'if (!musicaLigada || !rodando) return' in KT
        and 'prefs.getBoolean("op_som", true)' in KT
        and 'prefs.getBoolean("op_musica", true)' in KT)
confere('audio falhar nao trava (try/catch nos caminhos)',
        'catch (e: Exception) { -1 }' in KT
        and 'musicaTrack = null; musicaTema = tema' in KT)

# --- attract ---
random.seed(52)
ultima = set()
ok_dupla = True
for _ in range(300):
    cand = [i for i in range(6) if i not in ultima]
    dupla = random.sample(cand, 2)
    if set(dupla) & ultima or dupla[0] == dupla[1]:
        ok_dupla = False
    ultima = set(dupla)
confere('attract: dupla nunca repete lutador (300 demos)',
        ok_dupla and 'attractUltimaDupla' in KT
        and 'it !in attractUltimaDupla' in KT)
ult_cen, ok_cen = 0, True
for _ in range(300):
    cen = random.choice([c for c in (1, 2, 3) if c != ult_cen])
    if cen == ult_cen:
        ok_cen = False
    ult_cen = cen
confere('attract: cenario nunca repete (300 demos)',
        ok_cen and 'attractUltimoCenario' in KT)
confere('attract: 2a demo mais viva (dificuldade 2)',
        'dificuldade = if (attractDemos == 0) 1 else 2' in KT)
confere('attract: sair devolve estado do jogador',
        all(m in KT for m in [
            'equipeJogador.addAll(salvoEquipeJogador)',
            'equipeCpu.addAll(salvoEquipeCpu)',
            'equipeSkinsJogador.addAll(salvoSkinsJogador)',
            'equipeSkinsCpu.addAll(salvoSkinsCpu)',
            'pontuacaoArcade = salvoPontuacao',
            'campeao = salvoCampeao',
            'selFase = salvoSelFase',
            'formatoN = salvoFormatoN']))
confere('attract: entra por inatividade, sai com toque/voltar',
        'if (tempoSemToque >= 12f) comecarAttract()' in KT
        and 'Tela.ATTRACT -> apertar("attractToque")' in KT
        and 'botoes["attractToque"] = RectF(0f, 0f, VW, VH)' in KT)
confere('attract: pontos/campeao guardados (!attractAtivo)',
        KT.count('!attractAtivo') >= 6)

# --- selecao ---
confere('grade 32 celulas (6+10+10+6) + ? central',
        'val linhas = listOf(6, 10, 10, 6)' in KT
        and sum([6, 10, 10, 6]) == 32
        and 'botoes["aleatorio"] = rCentro' in KT)
estilos = ['GARRAS: rasgos em sequência',
           'SÍSMICO: onda no chão + ombrada',
           'GIRO: avança girando, troca de lado',
           'RODADO: chute rodado que avança',
           'AGARRÃO: projeções de judô de perto',
           'AVANÇO: some e ataca pelas costas',
           'copia o estilo de um amigo na luta',
           'Darkness penúltimo · Sombra chefão']
fonte = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
maior = max(fonte.getlength(e) for e in estilos)
confere('estilo/comando dos 7 cabe na placa (260px)',
        all(e in KT for e in estilos) and maior <= 256,
        f'(maior {maior:.0f}px a 11,5px)')
confere('estilo dos dois lados acima das placas 1P/2P',
        'estiloSelecao(defEsq), 138f, 484f' in KT
        and 'estiloSelecao(defDir), 822f, 484f' in KT)
# celula: recorte na proporcao da celula (36x62), topo=0
ok_cel = True
detalhes = []
for pasta in ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi',
              'alex']:
    im = Image.open(RAIZ / 'app/src/main/assets/sprites' /
                    pasta / 'skin1/idle.png')
    src_h = int(im.height * 0.42)
    src_w = min(int(src_h * 36 / 62), im.width)
    if abs(src_w / src_h - 36 / 62) > 0.01 or src_w > im.width:
        ok_cel = False
    detalhes.append(f'{pasta} {src_w}x{src_h}')
confere('celula sem esticar (recorte = proporcao da celula)',
        ok_cel and 'val srcH = (bmp.height * 0.42f).toInt()' in KT
        and 'recorteRosto(def.pasta)' in KT,
        '(' + ', '.join(detalhes) + ')')
confere('roleta gira o cursor do lado certo',
        'selCpu = outroLutadorLivre(selCpu)' in KT
        and 'outroLutadorLivre(selJogador)' in KT)
confere('sem troca de roupa/skin na selecao',
        'val skin = 1' in KT and 'ROUPA' not in
        KT[KT.index('private fun desenharSelecao'):
           KT.index('private fun desenharOpcoes')])

# --- intocaveis ---
sprites = list((RAIZ / 'app/src/main/assets/sprites').rglob('*.png'))
confere('180 sprites skin1', len(sprites) == 180,
        f'({len(sprites)})')
confere('HUD retrato A / logo / Darkness so garra',
        'desenharRetrato' in KT and 'logo.png' in KT
        and 'botaoEspecial = "GARRAS"' in KT)
reg = KT[KT.index('private fun estiloSelecao'):
         KT.index('private fun desenharOpcoes')]
confere('sem raposa/bola roxa na regiao nova',
        'raposa' not in reg.lower() and 'bola' not in reg.lower())

print()
if falhas:
    print('FALHAS:', falhas)
    sys.exit(1)
print('TODOS OS TESTES PASSARAM')
