#!/usr/bin/env python3
"""JOGO SALVO (0.153.0): autosave toda vez ao voltar
ao menu principal depois de zerar/ver o final +
item exato "Carregar jogo salvo" nas OPCOES pra
comecar de novo com o Sombra liberado se ja zerou
uma vez. Simula a regra de ponta a ponta (zerar
libera, save persiste/carrega, migracao da 0.152.0,
sem zerada nao inventa desbloqueio). Folha A-E do
Sombra segue NAO aplicada. Sem Java/Kotlin local:
nao e o APK, sem teste em aparelho."""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v153-save.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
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

confere('versao 0.154.0 code 213 (pino v154) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154), nome oficial',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.152.0 guardado',
        'VERSAO_JOGO = "0.152.0"' in ANTES)

# ---- item exato nas OPCOES ----
# 0.154.0: o item virou 3 linhas, uma por slot
confere('item "Carregar jogo salvo" por slot na GERAL',
        '"carregarJogoSalvo${i + 1}",' in COD and
        '"Carregar jogo salvo · Slot ${i + 1}",'
        in COD and 'rotuloSlot(i)' in COD)
confere('valor do item: ativo/vazio/zeradas do slot',
        '"ativo · $progresso"' in COD and
        '"vazio"' in COD and
        '"$zeradas zeradas"' in COD)
confere('toque/foco do item chama carregarJogoSalvo',
        'nome.startsWith(' in COD and
        'carregarJogoSalvo(' in COD)
confere('foco acessivel anuncia o item e o estado',
        '". Foco em Carregar jogo salvo, "' in COD)
# 11 linhas na GERAL (0.154.0): 96 + 10*30 + 27 < 432
confere('layout 11 linhas cabe antes da navegacao',
        'linhas.size > 9 -> 30f' in COD and
        96 + 10 * 30 + 27 < 432)
confere('outras paginas no passo de sempre',
        'else -> 40f' in COD and 'else -> 108f' in COD)

# ---- autosave ao voltar ao menu depois do final ----
confere('bandeira acende ao ver o final (2 lugares)',
        COD.count('salvarAoVoltarMenuPendente = true') == 2
        and 'private fun iniciarEnding()' in COD
        and 'private fun terminarCutscene()' in COD)
confere('irPara(MENU) dispara o autosave',
        'if (nova == Tela.MENU)\n'
        '            salvarJogoAutomaticamente()' in COD)
bloco_auto = COD.split(
    'private fun salvarJogoAutomaticamente()')[1][:900]
confere('autosave so com bandeira e zerada, sem somar',
        'if (!salvarAoVoltarMenuPendente) return'
        in bloco_auto and
        'salvarAoVoltarMenuPendente = false'
        in bloco_auto and
        'if (arcadeZeradas <= 0) return' in bloco_auto and
        'arcadeZeradas + 1' not in bloco_auto and
        'slotsZeradas[slotAtivo] +' not in bloco_auto)
confere('aviso do autosave no menu (pt-BR)',
        '"💾 Jogo salvo automaticamente · "' in COD)
confere('soma da zerada segue 1x, so na queda do chefao',
        COD.count('arcadeZeradas + 1') == 1)

# ---- gravar/carregar: chaves e commit ----
bloco_gravar = COD.split(
    'private fun gravarJogoSalvo()')[1][:1600]
confere('grava contador+save+instante com commit',
        '.putInt("arcade_zeradas", arcadeZeradas)'
        in bloco_gravar and
        '.putInt("jogo_salvo_zeradas",'
        in bloco_gravar and
        '.putLong("jogo_salvo_em", agora)'
        in bloco_gravar and
        'editor.commit()' in bloco_gravar)
confere('nunca grava save de quem nao zerou',
        'if (max(arcadeZeradas, maiorSlot) <= 0)'
        in bloco_gravar)
confere('carrega jogo_salvo_zeradas sem aplicar sozinho',
        'lerInt("jogo_salvo_zeradas", 0)' in COD and
        'slotsZeradas[0] = legado' in COD)
bloco_carregar = COD.split(
    'private fun carregarJogoSalvo(slot: Int)')[1][:2200]
confere('sem zerada: avisa, nao libera, fica nas OPCOES',
        'if (arcadeZeradas <= 0)' in bloco_carregar and
        '"vazio · zere o Arcade pra "' in bloco_carregar and
        'avisoJogoSalvoOk = false' in bloco_carregar)
confere('com zerada: aplica, regrava e volta ao menu',
        'arcadeZeradas = zeradasSlot' in bloco_carregar and
        'gravarJogoSalvo()' in bloco_carregar and
        'irPara(Tela.MENU)' in bloco_carregar and
        'arcadeZeradas + 1' not in bloco_carregar)
confere('da pausa da luta nao arranca o jogador',
        'if (!opcoesDeLuta)' in bloco_carregar)
confere('aviso do carregado (pt-BR)',
        '"💾 Slot "' in COD and
        '"carregado · "' in COD)
confere('COMANDOS ensina autosave + carregar',
        'OPÇÕES > Carregar jogo salvo, Slot 1, '
        'Slot 2 ou Slot 3' in COD)
confere('liberado segue = contador > 0 (0.152.0)',
        'private fun sombraLiberado(): Boolean =\n'
        '        arcadeZeradas > 0' in COD)


# ---- simulacao fiel da regra ----
class Jogo:
    """Espelho da logica: prefs = SharedPreferences."""

    def __init__(self, prefs=None):
        self.prefs = dict(prefs or {})
        self.zeradas = max(0, min(999999, self.prefs.get(
            'arcade_zeradas', 0)))
        self.salvo = max(0, min(999999, self.prefs.get(
            'jogo_salvo_zeradas', 0)))
        if self.salvo < self.zeradas:  # migracao 0.152.0
            self.salvo = self.zeradas
        self.contada = False
        self.pendente = False
        self.tela = 'MENU'
        self.aviso = ''
        self.relogio = 0

    def liberado(self):
        return self.zeradas > 0

    def disponivel(self):
        return max(self.zeradas, self.salvo) > 0

    def _gravar(self):
        zeradas = max(self.zeradas, self.salvo)
        if zeradas <= 0:
            return False
        self.relogio += 1
        self.prefs['arcade_zeradas'] = zeradas
        self.prefs['jogo_salvo_zeradas'] = zeradas
        self.prefs['jogo_salvo_em'] = self.relogio
        return True

    def derrubar_chefao_arcade(self):
        if not self.contada:
            self.contada = True
            self.zeradas = min(999999, self.zeradas + 1)
            self.prefs['arcade_zeradas'] = self.zeradas

    def ver_final(self):
        self.pendente = True
        self.tela = 'PONTUACOES'

    def ir_menu(self):
        if self.pendente:  # autosave
            self.pendente = False
            if self.zeradas > 0:
                if self._gravar():
                    self.salvo = max(self.salvo,
                                     self.zeradas)
                self.aviso = 'salvo automaticamente'
        self.tela = 'MENU'

    def carregar(self, da_pausa=False):
        zeradas = max(self.zeradas, self.salvo)
        if zeradas <= 0:
            self.aviso = 'nenhum jogo salvo ainda'
            self.tela = 'OPCOES'
            return False
        self.zeradas = zeradas
        self.salvo = zeradas
        self._gravar()
        self.aviso = 'jogo salvo carregado'
        self.tela = 'OPCOES' if da_pausa else 'MENU'
        return True

    def nova_campanha(self):
        self.contada = False


j = Jogo()
confere('sim: nunca zerou = bloqueado, sem save',
        not j.liberado() and not j.disponivel())
confere('sim: carregar sem zerada falha e nao inventa',
        not j.carregar() and not j.liberado() and
        j.tela == 'OPCOES' and
        'jogo_salvo_zeradas' not in j.prefs)
j.ir_menu()
confere('sim: voltar ao menu sem final nao salva',
        'jogo_salvo_zeradas' not in j.prefs)
j.derrubar_chefao_arcade()
confere('sim: zerar libera o Sombra (contador 1)',
        j.zeradas == 1 and j.liberado())
j.ver_final()
j.ir_menu()
confere('sim: volta ao menu apos final = autosave',
        j.prefs.get('jogo_salvo_zeradas') == 1 and
        j.prefs.get('arcade_zeradas') == 1 and
        'jogo_salvo_em' in j.prefs and
        j.aviso == 'salvo automaticamente')
quando = j.prefs['jogo_salvo_em']
j.ir_menu()
confere('sim: menu de novo sem final nao regrava',
        j.prefs['jogo_salvo_em'] == quando)
j2 = Jogo(j.prefs)  # fechou e reabriu o app
confere('sim: save persiste e recarrega liberado',
        j2.zeradas == 1 and j2.liberado() and
        j2.disponivel())
confere('sim: carregar volta ao menu pra comecar de novo',
        j2.carregar() and j2.tela == 'MENU' and
        j2.liberado() and j2.zeradas == 1)
j2.nova_campanha()
j2.derrubar_chefao_arcade()
j2.ver_final()
j2.ir_menu()
confere('sim: 2a zerada + final + menu salva de novo (2)',
        j2.prefs['jogo_salvo_zeradas'] == 2 and
        j2.prefs['jogo_salvo_em'] > quando)
mig = Jogo({'arcade_zeradas': 1})  # save so da 0.152.0
confere('sim: migracao 0.152.0 tem save pra carregar',
        mig.disponivel() and mig.liberado())
confere('sim: carregar migracao grava as chaves novas',
        mig.carregar() and
        mig.prefs.get('jogo_salvo_zeradas') == 1 and
        'jogo_salvo_em' in mig.prefs)
so_save = Jogo({'jogo_salvo_zeradas': 1})
confere('sim: so o save existe = bloqueado ate carregar',
        not so_save.liberado() and so_save.disponivel())
confere('sim: carregar o save libera o Sombra',
        so_save.carregar() and so_save.liberado() and
        so_save.prefs['arcade_zeradas'] == 1)
pausa = Jogo({'jogo_salvo_zeradas': 3})
confere('sim: carregar da pausa nao sai da luta',
        pausa.carregar(da_pausa=True) and
        pausa.tela == 'OPCOES' and pausa.liberado() and
        pausa.zeradas == 3)
corrompido = Jogo({'arcade_zeradas': -5,
                   'jogo_salvo_zeradas': -2})
confere('sim: save corrompido nao libera nem carrega',
        not corrompido.liberado() and
        not corrompido.carregar())

# ---- protocolo/frame data/folha intactos ----
def campos_snapshot(fonte):
    return sorted(set(re.findall(r'campos\[(\d+)\]',
                                 fonte)))


confere('snapshot PvP/replay: mesmos campos do backup',
        campos_snapshot(COD) == campos_snapshot(COD_ANTES))
stats = r'(vidaMax|velocidade|dano\w+|dur\w+) = ([\d.]+)f'
confere('stats iguais ao backup (dano/vida/frame data)',
        re.findall(stats, COD) == re.findall(stats,
                                             COD_ANTES))
confere('clips/subquadros iguais ao backup',
        COD.count('QuadroAnim("') ==
        COD_ANTES.count('QuadroAnim("'))
confere('folha do Sombra nao aplicada (sem sprite novo)',
        not (RAIZ / 'app/src/main/assets/sprites/sombra')
        .exists() and
        'desenho-novo-sombra/opcoes' not in COD)
confere('super canonico 70 presente',
        'SUPER PRONTO' in COD)

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
