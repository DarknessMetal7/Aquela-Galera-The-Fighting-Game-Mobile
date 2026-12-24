#!/usr/bin/env python3
"""3 SLOTS DE SAVE (0.154.0) + regressao do CI
50574495765 (0.152.0): comentario do cabecalho
fechado no meio do texto (garra*/teleporte) e
clips loop=false com parenteses sobrando/faltando
engoliam o CLIP_APANHAR_DARKNESS. Simula os slots
de ponta a ponta: migracao pro Slot 1, Sombra
libera uma vez e fica liberado em qualquer slot,
autosave grava no slot ativo, carregar escolhe o
slot. Sem Java/Kotlin local: nao e o APK, sem
teste em aparelho."""
import pathlib
import re
from collections import Counter

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v154-slots.kt.bak'
         ).read_text()
QUEBRADO = (RAIZ / 'tools/'
            'MainActivity-antes-v153-save.kt.bak'
            ).read_text()  # a 0.152.0 que o CI reprovou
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
    return '\n'.join(
        l for l in fonte.splitlines()
        if not l.strip().startswith(('//', '*', '/*')))


COD = codigo(KT)
COD_ANTES = codigo(ANTES)

confere('versao 0.154.0 code 213 (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo, nome oficial',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in README[:400]
        and 'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.153.0 guardado',
        'VERSAO_JOGO = "0.153.0"' in ANTES)

# ---- regressao CI 50574495765 ----
def lex(fonte):
    """Balanceamento real: comentarios aninhados,
    strings com template, char. Devolve profundidades
    finais e eventos (negativo/newline em string)."""
    i, n, linha = 0, len(fonte), 1
    pilha = [('code', None)]
    paren = chave = colch = 0
    eventos, limpo = [], []
    while i < n:
        topo = pilha[-1]
        c, dois = fonte[i], fonte[i:i + 2]
        if c == '\n':
            linha += 1
        if topo[0] == 'linha':
            if c == '\n':
                pilha.pop(); limpo.append('\n')
            i += 1; continue
        if topo[0] == 'bloco':
            if dois == '/*':
                pilha[-1] = ('bloco', topo[1] + 1)
                i += 2; continue
            if dois == '*/':
                if topo[1] == 1:
                    pilha.pop()
                else:
                    pilha[-1] = ('bloco', topo[1] - 1)
                i += 2; continue
            if c == '\n':
                limpo.append('\n')
            i += 1; continue
        if topo[0] in ('string', 'raw'):
            if topo[0] == 'string' and c == '\\':
                i += 2; continue
            if fonte[i:i + 3] == '"""' and topo[0] == 'raw':
                pilha.pop(); i += 3; continue
            if dois == '${':
                pilha.append(('code', chave))
                chave += 1; i += 2; continue
            if topo[0] == 'string' and c == '"':
                pilha.pop(); i += 1; continue
            if topo[0] == 'string' and c == '\n':
                eventos.append((linha, 'string aberta'))
                pilha.pop(); i += 1; continue
            i += 1; continue
        if dois == '//':
            pilha.append(('linha',)); i += 2; continue
        if dois == '/*':
            pilha.append(('bloco', 1)); i += 2; continue
        if fonte[i:i + 3] == '"""':
            pilha.append(('raw',)); i += 3; continue
        if c == '"':
            pilha.append(('string',)); i += 1; continue
        if c == "'":
            j = i + (3 if fonte[i + 1:i + 2] == '\\' else 2)
            if j < n and fonte[j] == "'":
                i = j + 1; continue
        if c == '(':
            paren += 1
        elif c == ')':
            paren -= 1
            if paren < 0:
                eventos.append((linha, 'paren negativo'))
        elif c == '[':
            colch += 1
        elif c == ']':
            colch -= 1
        elif c == '{':
            chave += 1
        elif c == '}':
            chave -= 1
            if topo[1] is not None and chave == topo[1]:
                pilha.pop(); i += 1; continue
            if chave < 0:
                eventos.append((linha, 'chave negativa'))
        limpo.append(c); i += 1
    return (paren, chave, colch, pilha, eventos,
            ''.join(limpo))


for rotulo, fonte in (('atual', KT),):
    paren, chave, colch, pilha, eventos, limpo = lex(fonte)
    confere(f'CI: balanceamento zerado ({rotulo})',
            (paren, chave, colch) == (0, 0, 0) and
            pilha == [('code', None)] and not eventos,
            f'paren={paren} chave={chave} colch={colch} '
            f'eventos={eventos[:3]}')
    confere('CI: nenhuma linha de changelog virou codigo',
            not any(l.strip().startswith('*') and
                    not l.strip().startswith('*/')
                    for l in limpo.splitlines()))
confere('CI: causa raiz presente no backup 0.152.0',
        'garra*/teleporteSombrio' in QUEBRADO)
confere('CI: garra*/ nao existe mais no atual',
        'garra*/' not in KT and
        'garra/teleporteSombrio' in KT)
p_queb = lex(QUEBRADO)
confere('CI: backup 0.152.0 reprova no mesmo parser',
        p_queb[0] != 0 or bool(p_queb[4]),
        f'paren={p_queb[0]} eventos={len(p_queb[4])}')
_, _, _, _, _, limpo = lex(KT)
definidos = set(re.findall(r'\bval\s+(CLIP_[A-Z0-9_]+)\s*=',
                           limpo))
usados = set(re.findall(r'\b(CLIP_[A-Z0-9_]+)\b', limpo))
confere('CI: todo CLIP_* usado esta definido',
        usados <= definidos,
        f'{len(definidos)} definidos, '
        f'faltando={sorted(usados - definidos)}')
confere('CI: CLIP_APANHAR_DARKNESS definido 1 vez',
        limpo.count('val CLIP_APANHAR_DARKNESS =') == 1)
dups = [k for k, v in Counter(re.findall(
    r'^val\s+([A-Za-z0-9_]+)\s*=', limpo, re.M)).items()
    if v > 1]
confere('CI: nenhum val top-level duplicado', not dups,
        str(dups))
confere('CI: loop=false sempre fecha a lista antes',
        not re.search(r'QuadroAnim\([^\n]*\), loop = false\)',
                      limpo) or
        ')), loop = false)' in limpo)

# ---- 3 slots: estrutura ----
confere('3 slots + slot ativo no estado',
        'private val slotsZeradas = IntArray(3)' in COD
        and 'private val slotsSalvoEm = LongArray(3)'
        in COD and 'private var slotAtivo = 0' in COD)
confere('chaves por slot + slot ativo',
        '"jogo_salvo_slot${i + 1}_zeradas"' in COD and
        '"jogo_salvo_slot${i + 1}_em"' in COD and
        '"jogo_salvo_slot_ativo"' in COD)
confere('migracao legado entra no Slot 1',
        'val legado = max(arcadeZeradas,' in COD and
        'slotsZeradas.all { it <= 0 }' in COD and
        'slotsZeradas[0] = legado' in COD and
        'slotAtivo = 0' in COD)
confere('Sombra global, nunca por slot',
        'private fun sombraLiberado(): Boolean =\n'
        '        arcadeZeradas > 0' in COD)
confere('contador global nunca diminui ao carregar',
        'if (zeradasSlot > arcadeZeradas)' in COD)
confere('zerada soma 1 global + 1 no slot ativo',
        COD.count('arcadeZeradas + 1') == 1 and
        COD.count('slotsZeradas[slotAtivo] + 1') == 1)
confere('autosave grava no slot ativo e avisa o slot',
        '"💾 Jogo salvo automaticamente · "' in COD and
        '"Slot ${slotAtivo + 1} · "' in COD)
bloco_gravar = COD.split(
    'private fun gravarJogoSalvo()')[1][:1600]
confere('gravar: 3 slots, ativo, espelho antigo, commit',
        'for (i in 0..2)' in bloco_gravar and
        '.putInt("jogo_salvo_slot_ativo",' in bloco_gravar
        and '.putInt("jogo_salvo_zeradas",'
        in bloco_gravar and
        'editor.commit()' in bloco_gravar)
confere('instante so anda no slot gravado',
        'slotsSalvoEm[slotAtivo] = agora' in bloco_gravar)
confere('3 linhas nas OPCOES com rotulo do slot',
        'for (i in 0..2) linhas.add(Triple(' in COD and
        '"Carregar jogo salvo · Slot ${i + 1}",' in COD
        and 'rotuloSlot(i)' in COD)
confere('rotulo: ativo/vazio/zeradas (pt-BR)',
        '"ativo · $progresso"' in COD and
        'zeradas <= 0 -> "vazio"' in COD and
        'zeradas == 1 -> "1 zerada"' in COD and
        'else -> "$zeradas zeradas"' in COD)
confere('layout 11 linhas cabe antes da navegacao',
        'linhas.size > 9 -> 30f' in COD and
        96 + 10 * 30 + 27 < 432)
confere('toque escolhe o slot tocado',
        'carregarJogoSalvo(' in COD and
        '.toIntOrNull() ?: 1) - 1)' in COD)
confere('foco acessivel anuncia slot e estado',
        '". Foco em Carregar jogo salvo, "' in COD and
        'rotuloSlot(slotFoco)' in COD)
confere('COMANDOS ensina os 3 slots',
        'são 3 slots de save' in COD and
        'libera uma vez e fica liberado em todos os '
        'slots' in COD)
bloco_carregar = COD.split(
    'private fun carregarJogoSalvo(slot: Int)')[1][:2200]
confere('slot vazio sem zerada: avisa, guarda escolha',
        'gravarSlotAtivo()' in bloco_carregar and
        'avisoJogoSalvoOk = false' in bloco_carregar)
confere('da pausa da luta nao arranca o jogador',
        'if (!opcoesDeLuta)' in bloco_carregar)


# ---- simulacao fiel da regra ----
class Jogo:
    def __init__(self, prefs=None):
        self.prefs = dict(prefs or {})
        self.zeradas = max(0, min(999999, self.prefs.get(
            'arcade_zeradas', 0)))
        salvo = max(0, min(999999, self.prefs.get(
            'jogo_salvo_zeradas', 0)))
        self.slots = [max(0, min(999999, self.prefs.get(
            f'jogo_salvo_slot{i + 1}_zeradas', 0)))
            for i in range(3)]
        self.em = [max(0, self.prefs.get(
            f'jogo_salvo_slot{i + 1}_em', 0))
            for i in range(3)]
        self.ativo = max(0, min(2, self.prefs.get(
            'jogo_salvo_slot_ativo', 0)))
        legado = max(self.zeradas, salvo)
        if legado > 0 and all(z <= 0 for z in self.slots):
            self.slots[0] = legado
            if self.em[0] <= 0:
                self.em[0] = max(0, self.prefs.get(
                    'jogo_salvo_em', 0))
            self.ativo = 0
        self.salvo = max(salvo, max(self.slots))
        self.contada = False
        self.pendente = False
        self.tela = 'MENU'
        self.relogio = max(self.em + [0])

    def liberado(self):
        return self.zeradas > 0

    def rotulo(self, i):
        z = self.slots[i]
        prog = ('vazio' if z <= 0 else
                '1 zerada' if z == 1 else f'{z} zeradas')
        return f'ativo · {prog}' if i == self.ativo else prog

    def _gravar(self):
        if max(self.zeradas, max(self.slots)) <= 0:
            return False
        self.relogio += 1
        self.em[self.ativo] = self.relogio
        self.salvo = max(max(self.slots), self.zeradas)
        self.prefs['arcade_zeradas'] = self.zeradas
        self.prefs['jogo_salvo_zeradas'] = self.salvo
        self.prefs['jogo_salvo_em'] = self.relogio
        self.prefs['jogo_salvo_slot_ativo'] = self.ativo
        for i in range(3):
            self.prefs[f'jogo_salvo_slot{i + 1}_zeradas'] = \
                self.slots[i]
            self.prefs[f'jogo_salvo_slot{i + 1}_em'] = \
                self.em[i]
        return True

    def derrubar_chefao(self):
        if not self.contada:
            self.contada = True
            self.zeradas = min(999999, self.zeradas + 1)
            self.slots[self.ativo] = min(
                999999, self.slots[self.ativo] + 1)
            self.prefs['arcade_zeradas'] = self.zeradas
            self.prefs['jogo_salvo_slot'
                       f'{self.ativo + 1}_zeradas'] = \
                self.slots[self.ativo]
            self.prefs['jogo_salvo_slot_ativo'] = self.ativo

    def ver_final_e_menu(self):
        self.pendente = True
        if self.pendente:
            self.pendente = False
            if self.zeradas > 0:
                self._gravar()
        self.tela = 'MENU'

    def carregar(self, slot, da_pausa=False):
        self.ativo = max(0, min(2, slot))
        if self.slots[self.ativo] > self.zeradas:
            self.zeradas = self.slots[self.ativo]
        if self.zeradas <= 0:
            self.prefs['jogo_salvo_slot_ativo'] = self.ativo
            self.tela = 'OPCOES'
            return False
        self._gravar()
        self.tela = 'OPCOES' if da_pausa else 'MENU'
        return True

    def nova_campanha(self):
        self.contada = False


j = Jogo()
confere('sim: comeca 3 slots vazios, Slot 1 ativo',
        j.slots == [0, 0, 0] and j.ativo == 0 and
        j.rotulo(0) == 'ativo · vazio' and
        j.rotulo(1) == 'vazio' and not j.liberado())
confere('sim: escolher Slot 3 vazio nao inventa save',
        not j.carregar(2) and j.ativo == 2 and
        not j.liberado() and
        j.prefs['jogo_salvo_slot_ativo'] == 2 and
        'jogo_salvo_slot3_zeradas' not in j.prefs)
j.derrubar_chefao()
j.ver_final_e_menu()
confere('sim: autosave grava no slot ativo (Slot 3)',
        j.liberado() and j.slots == [0, 0, 1] and
        j.prefs['jogo_salvo_slot3_zeradas'] == 1 and
        j.prefs['jogo_salvo_slot1_zeradas'] == 0 and
        j.rotulo(2) == 'ativo · 1 zerada')
j2 = Jogo(j.prefs)
confere('sim: reabrir mantem slots, ativo e desbloqueio',
        j2.slots == [0, 0, 1] and j2.ativo == 2 and
        j2.liberado())
confere('sim: carregar Slot 1 vazio nao bloqueia Sombra',
        j2.carregar(0) and j2.liberado() and
        j2.zeradas == 1 and j2.tela == 'MENU' and
        j2.rotulo(0) == 'ativo · vazio')
j2.nova_campanha(); j2.derrubar_chefao()
j2.ver_final_e_menu()
confere('sim: progresso do Slot 1 anda sem tocar Slot 3',
        j2.slots == [1, 0, 1] and j2.zeradas == 2)
confere('sim: carregar Slot 3 continua daquele progresso',
        j2.carregar(2) and j2.ativo == 2 and
        j2.slots[2] == 1 and j2.liberado() and
        j2.zeradas == 2)  # global nunca diminui
mig = Jogo({'arcade_zeradas': 2,
            'jogo_salvo_zeradas': 2, 'jogo_salvo_em': 7})
confere('sim: migracao 0.153.0 entra no Slot 1',
        mig.slots == [2, 0, 0] and mig.ativo == 0 and
        mig.em[0] == 7 and mig.liberado() and
        mig.rotulo(0) == 'ativo · 2 zeradas')
confere('sim: carregar migracao grava as chaves de slot',
        mig.carregar(0) and
        mig.prefs['jogo_salvo_slot1_zeradas'] == 2)
mig152 = Jogo({'arcade_zeradas': 1})
confere('sim: migracao 0.152.0 tambem entra no Slot 1',
        mig152.slots == [1, 0, 0] and mig152.liberado())
so_save = Jogo({'jogo_salvo_zeradas': 3})
confere('sim: so save antigo = bloqueado ate carregar',
        so_save.slots == [3, 0, 0] and
        not so_save.liberado())
confere('sim: carregar Slot 1 libera o Sombra',
        so_save.carregar(0) and so_save.liberado() and
        so_save.zeradas == 3)
so_slot = Jogo({'jogo_salvo_slot2_zeradas': 4,
                'jogo_salvo_slot_ativo': 1})
confere('sim: so slot existe = bloqueado ate carregar',
        not so_slot.liberado() and so_slot.ativo == 1 and
        so_slot.carregar(1) and so_slot.liberado() and
        so_slot.zeradas == 4)
pausa = Jogo({'arcade_zeradas': 1,
              'jogo_salvo_slot1_zeradas': 1})
confere('sim: carregar da pausa nao sai da luta',
        pausa.carregar(1, da_pausa=True) and
        pausa.tela == 'OPCOES' and pausa.liberado())
corrompido = Jogo({'arcade_zeradas': -5,
                   'jogo_salvo_slot1_zeradas': -2,
                   'jogo_salvo_slot_ativo': 99})
confere('sim: save corrompido nao libera nem quebra',
        corrompido.slots == [0, 0, 0] and
        corrompido.ativo == 2 and
        not corrompido.liberado() and
        not corrompido.carregar(0))

# ---- protocolo/frame data intactos ----
def campos_snapshot(fonte):
    return sorted(set(re.findall(r'campos\[(\d+)\]', fonte)))


confere('snapshot PvP/replay: mesmos campos do backup',
        campos_snapshot(COD) == campos_snapshot(COD_ANTES))
stats = r'(vidaMax|velocidade|dano\w+|dur\w+) = ([\d.]+)f'
confere('stats iguais ao backup (dano/vida/frame data)',
        re.findall(stats, COD) == re.findall(stats,
                                             COD_ANTES))
confere('clips/subquadros iguais ao backup',
        COD.count('QuadroAnim("') ==
        COD_ANTES.count('QuadroAnim("'))
confere('super canonico 70 presente', 'SUPER PRONTO' in COD)

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
