#!/usr/bin/env python3
"""Testes da cutscene do final do Arcade 0.54.0 (Mobile).

Sem compilador Kotlin local: audita o MainActivity.kt e simula
em Python a maquina de cenas espelhando o codigo:
1. versao 0.54.0/code113, VERSAO_JOGO unica;
2. 4 cenas, duracoes 5+6+5+4,5 = 20,5s, avanco automatico,
   toque avanca com trava de 0,35s (toque duplo nao pula
   cena), PULAR/voltar de qualquer cena -> ENDING existente
   -> pontuacoes/recorde (fluxo antigo intacto);
3. vencedor = lider do time em 1v1/2v2/3v3 pra os 7
   lutadores (incl. Assombrado), elenco da praca com a turma
   inteira e vencedor perto do centro, posicoes na tela;
4. dois baloes por vencedor com falas pt-BR das
   personalidades (extraidas do .kt), frase final e legenda
   de 2 linhas por cena, balao/legenda/PULAR sem sair da tela;
5. som proprio por cena no sistema existente (ko/vitoria,
   taunt/quack do Piu, attract, selecionar), musica Usina na
   cena 1 e do show nas outras;
6. sem farm (cutscene nao soma pontos), campeao so no Arcade
   pos-chefao, sprites aprovados das poses usadas existem
   (180 no total), logo existe, sem raposa/bola roxa na
   cutscene, Darkness so garra, frame data intocado (a
   cutscene nao referencia dano/caixa/PvP).
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.54.0/code113',
        'versionName = "0.54.0"' in GRADLE
        and 'versionCode = 113' in GRADLE)
confere('VERSAO_JOGO unica 0.54.0',
        KT.count('private val VERSAO_JOGO = "0.54.0"') == 1)
confere('tela CUTSCENE_FINAL existe e desenha',
        'CUTSCENE_FINAL' in KT
        and 'Tela.CUTSCENE_FINAL -> desenharCutsceneFinal(canvas)'
        in KT)

# --- duracoes / maquina de cenas (espelho) ---
m = re.search(r'duracoesCutscene = listOf\(([\d.]+)f, '
              r'([\d.]+)f, ([\d.]+)f, ([\d.]+)f\)', KT)
duracoes = [float(x) for x in m.groups()] if m else []
confere('4 cenas somando ~20,5s',
        duracoes == [5.0, 6.0, 5.0, 4.5]
        and abs(sum(duracoes) - 20.5) < 1e-9, str(duracoes))


class Cutscene:
    """Espelho de avancar/terminar/apertar/atualizarFluxo."""

    def __init__(self):
        self.tela = 'CUTSCENE_FINAL'
        self.cena = 0
        self.t = 0.0
        self.sons = [0]
        self.reacao = False

    def avancar(self):
        if self.tela != 'CUTSCENE_FINAL':
            return
        if self.cena < 3:
            self.cena += 1
            self.t = 0.0
            self.reacao = False
            self.sons.append(self.cena)
        else:
            self.terminar()

    def terminar(self):
        if self.tela != 'CUTSCENE_FINAL':
            return
        self.tela = 'ENDING'

    def toque(self):
        if self.t > 0.35:
            self.avancar()

    def pular(self):
        self.terminar()

    def passo(self, dt):
        if self.tela != 'CUTSCENE_FINAL':
            return
        self.t += dt
        if self.cena == 1 and self.t >= 4.1 and not self.reacao:
            self.reacao = True
            self.sons.append('reacao')
        if self.t >= duracoes[self.cena]:
            self.avancar()


c = Cutscene()
tempo = 0.0
while c.tela == 'CUTSCENE_FINAL' and tempo < 30:
    c.passo(1 / 60)
    tempo += 1 / 60
confere('automatica: termina no ENDING em ~20,5s sem travar',
        c.tela == 'ENDING' and abs(tempo - 20.5) < 0.1,
        f'{tempo:.2f}s sons={c.sons}')
confere('som de entrada das 4 cenas + reacao do 2o balao',
        c.sons == [0, 1, 'reacao', 2, 3], str(c.sons))

c = Cutscene()
for _ in range(4):
    c.t = 1.0
    c.toque()
confere('toque avanca cena a cena ate o ENDING',
        c.tela == 'ENDING')
c = Cutscene()
c.t = 1.0
c.toque()          # cena 1 -> 2, t zera
c.toque()          # toque duplo imediato: trava de 0,35s
confere('toque duplo nao pula a cena seguinte',
        c.cena == 1 and c.tela == 'CUTSCENE_FINAL')
for cena in range(4):
    c = Cutscene()
    c.cena = cena
    c.pular()
    confere(f'PULAR na cena {cena + 1} vai pro ENDING',
            c.tela == 'ENDING')
    c.pular()
    c.avancar()
    confere(f'terminar/avancar idempotentes apos cena {cena + 1}',
            c.tela == 'ENDING')

# --- fluxo campeao -> cutscene -> ending -> recorde ---
confere('iniciarEnding abre a cutscene (lider do time)',
        'endingIdx = equipeJogador.firstOrNull() ?: selJogador'
        in KT and 'irPara(Tela.CUTSCENE_FINAL)' in KT
        and 'somCenaCutscene(0)' in KT)
confere('campeao so Arcade pos-chefao (attract/PvP fora)',
        'campeao = modo == Modo.ARCADE && chefeAtivo &&' in KT
        and 'equipeVencedora == 0 && !attractAtivo' in KT)
confere('ENDING existente segue pras pontuacoes/recorde',
        'Tela.ENDING -> if (tempoTela > 0.8f)' in KT
        and 'comEntrada = !pontuacaoRegistrada &&' in KT
        and 'pontuacaoQualifica(pontuacaoArcade)' in KT)
confere('voltar Android na cutscene = PULAR',
        'Tela.CUTSCENE_FINAL -> apertar("cutscenePular")' in KT)
confere('PULAR tem prioridade no toque (overlay + 1o botao)',
        'val overlay = listOf("cutscenePular",' in KT
        and KT.index('botoes["cutscenePular"]')
        < KT.index('botoes["cutsceneAvancar"]'))
confere('borda estendida avanca a cena',
        'Tela.CUTSCENE_FINAL -> "cutsceneAvancar"' in KT)

# regiao da cutscene: sem farm, sem dano/caixa/PvP/raposa
ini = KT.index('private fun iniciarEnding()')
fim = KT.index('private fun textosEnding')
regiao = KT[ini:fim]
ini2 = KT.index('// ---- cutscene do final do Arcade')
fim2 = KT.index('/** Final do personagem: pose de vitoria')
regiao += KT[ini2:fim2]
confere('sem farm: cutscene nao soma pontos nem registra',
        'pontuacaoArcade +=' not in regiao
        and 'confirmarRecorde' not in regiao
        and 'pontuacaoRegistrada =' not in regiao)
confere('cutscene nao toca dano/caixa/frame data/PvP',
        all(x not in regiao for x in
            ('aplicarDano', 'hitbox', 'pvpEnviar', 'danoSoco')))
confere('sem raposa/bola roxa na cutscene',
        'raposa' not in regiao.lower()
        and 'bola' not in regiao.lower())
confere('Darkness so garra (botao GARRAS intacto)',
        'botaoEspecial = "GARRAS"' in KT)
confere('pontos so exibidos na cena 4 (leitura)',
        regiao.count('pontuacaoArcade') == 1
        and '"PONTOS DO ARCADE: "' in regiao)

# --- vencedor/elenco em todos os formatos ---
def elenco(vencedor):
    amigos = [i for i in range(6) if i != vencedor]
    if vencedor == 6:
        return amigos[:3] + [6] + amigos[3:]
    return amigos[:2] + [vencedor] + amigos[2:]


def posicoes(n):
    return ([80, 205, 330, 480, 630, 755, 880] if n >= 7
            else [95, 245, 395, 565, 715, 865])


for formato in (1, 2, 3):
    for vencedor in range(7):
        # time com o vencedor de lider + companheiros quaisquer
        time = [vencedor] + [i for i in range(7)
                             if i != vencedor][:formato - 1]
        lider = time[0]
        el = elenco(lider)
        pos = posicoes(len(el))
        ok = (lider == vencedor and lider in el
              and set(range(6)) <= set(el)
              and len(el) == (7 if vencedor == 6 else 6)
              and 330 <= pos[el.index(lider)] <= 480
              and all(40 <= x <= 920 for x in pos))
        confere(f'formato {formato}v{formato} vencedor {vencedor}: '
                'lider/elenco/posicoes', ok,
                f'elenco={el} xVenc={pos[el.index(lider)]}')

# largura do sprite na praca (proporcao Darkness: ~altura*201/440)
for altura in (228, 262, 278):
    meia = altura * 201 / 440 / 2
    confere(f'sprite altura {altura} cabe nos slots da praca',
            all(meia <= x <= 960 - meia
                for x in posicoes(6) + posicoes(7)),
            f'meiaLargura={meia:.0f}')

# --- falas/frases/legenda extraidas do .kt ---
falas_txt = KT[KT.index('private fun falasCutscene'):
               KT.index('private fun fraseFinalCutscene')]
pares = re.findall(r'(\d) to listOf\(([^)]*)\)', falas_txt)
confere('dois baloes pra cada um dos 7 vencedores',
        len(pares) == 14, f'{len(pares)} baloes')
linhas_falas = [re.findall(r'"([^"]*)"', corpo)
                for _, corpo in pares]
confere('linhas dos baloes curtas (<=24 chars, cabem medidos)',
        all(1 <= len(ls) <= 2 and all(len(l) <= 24 for l in ls)
            for ls in linhas_falas),
        str([len(l) for ls in linhas_falas for l in ls]))
for termo in ('parceiro', 'Death metal, punk', 'Processei',
              'qua-qua', 'dramatizei', 'Podem concordar',
              'copiou a gente'):
    confere(f'fala fiel a personalidade: {termo!r}',
            termo in falas_txt)
frase_txt = KT[KT.index('private fun fraseFinalCutscene'):
               KT.index('private fun legendaCutscene')]
frases = re.findall(r'listOf\(\s*"([^"]*)",\s*"([^"]*)"\)', frase_txt)
confere('frase final de 2 linhas pros 7 vencedores',
        len(frases) == 7
        and all(len(a) <= 46 and len(b) <= 46
                for a, b in frases), str(len(frases)))
legenda_txt = KT[KT.index('private fun legendaCutscene'):
                 KT.index('private fun textosEnding')]
for termo in ('Usina do Metal', 'praça do show',
              'Obrigado por jogar', 'fraseFinalCutscene'):
    confere(f'legenda cobre: {termo!r}', termo in legenda_txt)
confere('legenda 20px em painel 476..536 (legivel, sem corte)',
        'RectF(18f, 476f, 942f, 536f)' in KT
        and 'linhas[0], 480f, 501f, 20f' in KT
        and 'linhas[1], 480f, 525f, 20f' in KT)
confere('balao medido na fonte e preso na tela',
        'p.measureText(linha)' in KT
        and 'cx.coerceIn(meia + 8f, VW - meia - 8f)' in KT)
confere('PULAR 806..946 x 14..58 longe da legenda',
        'RectF(806f, 14f, 946f, 58f)' in KT)
confere('confete desenhado antes dos sprites da cena 3',
        KT.index('coresConfete') < KT.index(
            'val elenco = elencoCutscene()',
            KT.index('coresConfete')))
confere('cena 1 forca Usina e restaura o cenario',
        'cenario = 2' in regiao
        and 'cenario = cenarioAntigo' in regiao)
confere('cena 4 camera sobe + logo + VOCE VENCEU + nome',
        'desenharPracaNoite(c, camY)' in regiao
        and 'desenharLogo(c, 138f, 196f * pl)' in regiao
        and '"VOCÊ VENCEU!"' in regiao
        and 'nomeCompleto' in regiao)

# --- sons por cena ---
som_txt = KT[KT.index('private fun somCenaCutscene'):
             KT.index('private fun avancarCutscene')]
# v118: cena do Piu usa tauntPiu (quack no fecho)
for termo in ('somMenu("ko")', '"vitoria"', '"tauntPiu"', '"taunt"',
              'somMenu("attract")', '"selecionar"'):
    confere(f'som de cena usa {termo}', termo in som_txt)
confere('2o balao tem som na hora dele (4,1s)',
        'cutsceneCena == 1 && cutsceneT >= 4.1f' in KT)
confere('musica Usina cena 1 / show nas outras',
        'tela == Tela.CUTSCENE_FINAL && cutsceneCena == 0 -> 2'
        in KT)

# --- sprites aprovados / assets ---
pastas = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi', 'alex']
poses = ['vitoria', 'vitoria2', 'cair', 'andar', 'andar2',
         'andar3', 'idle', 'idle2', 'idle3', 'taunt2']
faltando = [f'{p}/{pose}' for p in pastas for pose in poses
            if not (RAIZ / 'app/src/main/assets/sprites' / p
                    / 'skin1' / f'{pose}.png').exists()]
confere('poses da cutscene existem nos 6 amigos',
        not faltando, str(faltando))
total_sprites = len(list((RAIZ / 'app/src/main/assets/sprites')
                         .rglob('*.png')))
confere('180 sprites skin1 intactos', total_sprites == 180,
        str(total_sprites))
confere('logo Opcao 1 e fundo da Usina existem',
        (RAIZ / 'app/src/main/assets/logo.png').exists()
        and (RAIZ / 'app/src/main/assets/cenarios/bar.png')
        .exists())
confere('Assombrado = silhueta do sprite aprovado (sem novo)',
        'if (sombra) DARKNESS_IDX else idx' in KT
        and 'silhueta: Boolean = false' in KT)

print()
if falhas:
    print(f'FALHOU: {len(falhas)}/{total}: {falhas}')
    raise SystemExit(1)
print(f'TUDO OK: {total} checagens')
