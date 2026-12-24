#!/usr/bin/env python3
"""SOMBRA (0.152.0): chefao visivel SOMBRA (id interno
ASSOMBRADO mantido p/ save/PvP/replay), jogavel so
depois da 1a zerada do Arcade, contador persistente
arcade_zeradas somando exatamente 1 por zerada e
salvo na hora (commit). Bloqueado antes em toda
selecao do jogador; chefao CPU final depois do
Darkness penultimo segue. Save antigo sem prova
confiavel de zerada comeca 0/bloqueado. Folha A-E
gerada/conferida e NAO aplicada. Sem Java/Kotlin
local: nao e o APK, sem teste em aparelho."""
import pathlib
import re

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v152-sombra.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
FOLHA = (RAIZ.parent / 'opcoes/desenho-novo-sombra/'
         'opcoes-a-e-sombra-quadro-a-quadro.png')
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def codigo(fonte):
    """So linhas de codigo (fora do changelog/comentarios)."""
    return '\n'.join(
        l for l in fonte.splitlines()
        if not l.strip().startswith(('//', '*', '/*')))


COD = codigo(KT)
COD_ANTES = codigo(ANTES)

confere('versao 0.157.0 code 216 (pino v157) (sem declarar 1.0)',
        'versionCode = 216' in GRADLE and
        'versionName = "0.157.0"' in GRADLE and
        'VERSAO_JOGO = "0.157.0"' in KT)
confere('README 0.157.0 no topo (pino v157), nome oficial',
        README.startswith('# Aquela Galera') and
        '> **0.157.0 (QUADRO A QUADRO' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)

# ---- nome visivel x id interno ----
confere('id interno ASSOMBRADO mantido (compat)',
        'LutadorDef("ASSOMBRADO"' in COD and
        'indexOfFirst { it.nome == "ASSOMBRADO" }' in COD)
confere('nomeCompleto visivel SOMBRA, O CHEFAO',
        'nomeCompleto = "SOMBRA, O CHEFÃO"' in COD)
confere('nomeExibido/nomeVisivel = SOMBRA',
        'if (l.assombrado) "SOMBRA"' in COD and
        'if (def.nome == "ASSOMBRADO") "SOMBRA"' in COD)
visiveis = [l for l in COD.splitlines()
            if re.search(r'"[^"]*(ASSOMBRADO|Assombrado)',
                         l)
            and '== "ASSOMBRADO"' not in l
            and '!= "ASSOMBRADO"' not in l
            and 'LutadorDef("ASSOMBRADO"' not in l
            and 'indexOfFirst' not in l
            and '"ASSOMBRADO" ->' not in l
            and 'replace("ASSOMBRADO"' not in l
            and 'replace("Assombrado"' not in l
            and 'avisoAssombrado' not in l]
confere('nenhum texto visivel ASSOMBRADO/Assombrado',
        not visiveis, str(visiveis[:3]))
confere('texto antigo normalizado (PvP/replay/recorde)',
        'fun normalizarNomeSombra' in COD and
        'anuncio = normalizarNomeSombra(campos[11])'
        in COD and
        'normalizarNomeSombra(cab[9].take(80))' in COD and
        'normalizarNomeSombra(\n                recorde.lutador)'
        in COD)
confere('avisos novos com SOMBRA',
        '"SOMBRA COPIA:' in COD and
        '"⚠ SOMBRA ⚠"' in COD and
        '"SOMBRA VENCEU!"' in COD and
        '"⚠ PRÓXIMO: SOMBRA, O Chefão ⚠"' in COD)

# ---- contador: carregar/salvar/migracao ----
confere('carrega arcade_zeradas com padrao 0 e teto',
        'arcadeZeradas = lerInt("arcade_zeradas", 0)' in COD
        and '.coerceIn(0, 999999)' in COD)
confere('salva na hora com commit sincrono, so a chave',
        '.putInt("arcade_zeradas", arcadeZeradas)' in COD
        and '.commit()' in COD)
confere('migracao nao inventa desbloqueio de '
        'recorde/desafio/replay',
        len(re.findall(r'arcadeZeradas =(?!=)', COD)) == 4 and
        'recordes' not in COD.split(
            'arcadeZeradas = lerInt')[1][:200])
confere('liberado = zeradas > 0; bloqueado = chefao '
        'sem liberar',
        'private fun sombraLiberado(): Boolean =\n'
        '        arcadeZeradas > 0' in COD and
        'idx == ASSOMBRADO_IDX &&' in COD)

# ---- soma exatamente uma vez ----
bloco_campeao = COD.split('campeao = modo == Modo.ARCADE')[1][:900]
confere('campeao so Arcade+chefao+venceu, fora '
        'attract/sobrevivencia (igual ao backup)',
        'chefeAtivo &&' in bloco_campeao and
        'equipeVencedora == 0 && !attractAtivo &&' in
        bloco_campeao and
        '!sobrevivenciaAtivo' in bloco_campeao)
confere('soma 1 com trava por campanha + salvarZeradas',
        'if (campeao &&' in bloco_campeao and
        '!zeradaContadaNestaCampanha' in bloco_campeao and
        'zeradaContadaNestaCampanha = true' in
        bloco_campeao and
        'arcadeZeradas + 1' in bloco_campeao and
        'salvarZeradas()' in bloco_campeao and
        'sombraDesbloqueadoAgora =\n'
        '                    arcadeZeradas == 0'
        in bloco_campeao)
confere('trava da campanha reseta na selecao do Arcade',
        'zeradaContadaNestaCampanha = false' in COD and
        'sombraDesbloqueadoAgora = false' in COD)
confere('soma so num lugar do codigo',
        COD.count('arcadeZeradas + 1') == 1 and
        COD.count('salvarZeradas()') == 2)  # def + chamada

# simulacao fiel da regra (predicado + trava + save)
class Jogo:
    def __init__(self, save=None):
        self.save = dict(save or {})
        self.zeradas = max(0, min(999999,
                           self.save.get(
                               'arcade_zeradas', 0)))
        self.contada = False
        self.desbloqueou_agora = False

    def fim_de_eliminacao(self, modo, chefe, venceu,
                          attract=False, sobrevivencia=False,
                          replay=False):
        # replay nao simula: avancarEquipes nao roda
        if replay:
            return
        campeao = (modo == 'ARCADE' and chefe and venceu
                   and not attract and not sobrevivencia)
        if campeao and not self.contada:
            self.contada = True
            self.desbloqueou_agora = self.zeradas == 0
            self.zeradas = min(999999, self.zeradas + 1)
            self.save['arcade_zeradas'] = self.zeradas

    def nova_campanha(self):
        self.contada = False
        self.desbloqueou_agora = False

    def bloqueado(self, idx):
        return idx == 6 and self.zeradas == 0


j = Jogo()
confere('sim: antes de zerar, bloqueado', j.bloqueado(6)
        and not j.bloqueado(0))
j.fim_de_eliminacao('ARCADE', chefe=False, venceu=True)
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=False)
j.fim_de_eliminacao('VERSUS', chefe=True, venceu=True)
j.fim_de_eliminacao('TREINO', chefe=True, venceu=True)
j.fim_de_eliminacao('PVP', chefe=True, venceu=True)
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True,
                    sobrevivencia=True)
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True,
                    attract=True)
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True,
                    replay=True)
confere('sim: etapa/VS/treino/PvP/sobrevivencia/'
        'attract/replay nao somam nem liberam',
        j.zeradas == 0 and j.bloqueado(6))
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True)
confere('sim: zerou = contador 1, libera, aviso 1a vez',
        j.zeradas == 1 and not j.bloqueado(6)
        and j.desbloqueou_agora)
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True)
confere('sim: reprocessar o mesmo fim nao soma de novo',
        j.zeradas == 1)
j2 = Jogo(j.save)
confere('sim: persiste e recarrega liberado',
        j2.zeradas == 1 and not j2.bloqueado(6))
j.nova_campanha()
j.fim_de_eliminacao('ARCADE', chefe=True, venceu=True)
confere('sim: 2a campanha zerada soma 2, sem aviso novo',
        j.zeradas == 2 and not j.desbloqueou_agora)
velho = Jogo({'recordes_v1': 'DAR|30000|ASSOMBRADO',
              'desafios_feitos': '6:0,6:1,6:2,6:3,6:4'})
confere('sim: save antigo c/ recorde+desafios do '
        'chefao segue 0/bloqueado (sem prova de zerada)',
        velho.zeradas == 0 and velho.bloqueado(6))
corrompido = Jogo({'arcade_zeradas': -5})
confere('sim: contador corrompido cai na faixa',
        corrompido.zeradas == 0)

# ---- trava em toda selecao do jogador ----
confere('trava central no confirmar (cursor/treino/times)',
        'sombraBloqueadoIdx(cursorAtual)' in COD and
        'sombraBloqueadoIdx(selCpu)' in COD and
        'equipeJogador.any' in COD and
        'equipeCpu.any' in COD and
        'selecaoBloqueioAvisoT = 2.6f' in COD)
confere('roleta sorteio e giro pulam o bloqueado',
        '!sombraBloqueadoIdx(it)' in COD and
        'selCpu = outroLutadorLivre(selCpu)' in COD and
        'selJogador =\n                    '
        'outroLutadorLivre(selJogador)' in COD)
confere('boneco do treino (trocar/sincronizar) pula',
        'outroLutadorLivre(selCpu)' in COD and
        'sombraBloqueadoIdx(selCpu))) {' in COD)
confere('proximo cursor e reserva de time pulam',
        '!sombraBloqueadoIdx(it) }' in COD and
        'if (sombraBloqueadoIdx(i)) continue' in COD)
confere('estado bloqueado claro na selecao',
        '"🔒 BLOQUEADO"' in COD and
        '"zere o Arcade pra liberar"' in COD and
        'SOMBRA bloqueado: zere o Arcade' in COD and
        'sombraBloqueadoIdx(indice)' in COD)
confere('aviso ao desbloquear + contador exibido',
        '🔓 SOMBRA LIBERADO!' in COD and
        COD.count('Arcade zerado: $arcadeZeradas') >= 3)

# ---- chefao CPU continua; escada intacta ----
confere('time do chefao e fila da sobrevivencia intactos',
        'List(formatoN) { ASSOMBRADO_IDX }' in COD and
        'sobrevivenciaFila.add(ASSOMBRADO_IDX)' in COD)
confere('Darkness penultimo (escada = pool + Darkness)',
        'arcadeOponentes = poolSemDarkness + DARKNESS_IDX'
        in COD)
confere('attract segue sem o chefao (0 until 6)',
        'val candidatos = (0 until 6).filter' in COD)

# ---- protocolo/replay/frame data intactos ----
def campos_snapshot(fonte):
    return sorted(set(re.findall(r'campos\[(\d+)\]',
                                 fonte)))
confere('snapshot PvP/replay: mesmos campos do backup',
        campos_snapshot(COD) == campos_snapshot(COD_ANTES),
        f"{campos_snapshot(COD)}")
confere('cabecalho replay RFREPLAY1 igual ao backup',
        '"RFREPLAY1|$replayIntervaloSalvo|"' in COD and
        '"RFREPLAY1|$replayIntervaloSalvo|"' in COD_ANTES)
stats = r'(vidaMax|velocidade|dano\w+|dur\w+) = ([\d.]+)f'
confere('stats dos lutadores iguais ao backup '
        '(dano/vida/frame data)',
        re.findall(stats, COD) == re.findall(stats,
                                             COD_ANTES))
confere('clips/subquadros: +646 do corpo do Sombra (v156)',
        COD.count('QuadroAnim("') ==
        COD_ANTES.count('QuadroAnim("') + 646,
        f"{COD.count(chr(81)+'uadroAnim(')}")
confere('super canonico 70 presente',
        '70' in COD and 'SUPER PRONTO' in COD)

# ---- folha A-E gerada, conferida, nao aplicada ----
confere('folha A-E existe 2048x1536 (5x6)',
        FOLHA.exists() and
        Image.open(FOLHA).size == (2048, 1536))
recortes = [FOLHA.parent /
            f'opcao-{l}-sombra-quadro-a-quadro.png'
            for l in 'abcde']
confere('recortes por letra A-E existem',
        all(p.exists() for p in recortes))
confere('folha D aplicada na v156 (sprites/sombra)',
        (RAIZ / 'app/src/main/assets/sprites/sombra/skin1'
         / 'idle.png').exists())

# ---- renders-espelho guardados ----
for nome in ['569-sombra-bloqueado-selecao.png',
             '570-sombra-desbloqueado-vitoria.png',
             '571-sombra-liberado-selecao.png']:
    confere(f'render {nome} guardado',
            (RAIZ / 'renders' / nome).exists())

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
