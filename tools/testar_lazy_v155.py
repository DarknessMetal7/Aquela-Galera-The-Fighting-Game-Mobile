#!/usr/bin/env python3
"""LAZY (0.155.0): correcao do MethodTooLarge no
<clinit> da classe do arquivo (MainActivityKt).
Os 407 val de topo (LUTADORES, indices, caixas,
PESOS_SUPER_SEQ, AGACHAR_FUNDO, 389 clips e
CLIPS_ANIM) inicializavam todos no clinit, acima
do limite de 64 KB de bytecode por metodo. Agora
cada um e by lazy: clinit so cria os delegados e
cada valor nasce no primeiro acesso, no seu
proprio lambda. Este teste prova que nenhum
valor mudou contra o backup da 0.154.0. Sem
Java/Kotlin local: nao e o APK, sem aparelho."""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v155-lazy.kt.bak'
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


confere('versao 0.155.0 code 214 (sem declarar 1.0)',
        'versionCode = 214' in GRADLE and
        'versionName = "0.155.0"' in GRADLE and
        'VERSAO_JOGO = "0.155.0"' in KT)
confere('README 0.155.0 LAZY no topo, nome oficial',
        README.startswith('# Aquela Galera') and
        '> **0.155.0 (LAZY' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.154.0 guardado',
        'VERSAO_JOGO = "0.154.0"' in ANTES and
        'by lazy' not in ANTES.split('class JogoView')[0]
        .split('enum class Tela')[1])


def declaracoes(fonte):
    """val de topo em MAIUSCULAS antes do JogoView:
    nome -> corpo do inicializador (sem o wrapper
    by lazy), na ordem do arquivo."""
    linhas = fonte.split('\n')
    inicios = []
    for i, l in enumerate(linhas, 1):
        if i < 14500 and re.match(
                r'^(private\s+)?(val|var|fun|class|object|'
                r'data class|enum class|const val)\b', l):
            inicios.append(i)
    saida = []
    for idx, s in enumerate(inicios):
        m = re.match(r'^(private\s+)?val\s+'
                     r'([A-Z][A-Z0-9_]*)\s*(=|by lazy \{)\s',
                     linhas[s - 1])
        if not m:
            continue
        e = (inicios[idx + 1] - 1
             if idx + 1 < len(inicios) else s)
        j = e
        while j > s and (linhas[j - 1].strip() == '' or
                         linhas[j - 1].strip().startswith(
                             ('//', '*', '/*'))):
            j -= 1
        corpo = '\n'.join(linhas[s - 1:j])
        corpo = re.sub(r'^((?:private\s+)?val\s+'
                       r'[A-Z][A-Z0-9_]*)\s*(?:=|by lazy \{)\s',
                       '', corpo, count=1)
        if m.group(3) == 'by lazy {':
            assert corpo.rstrip().endswith(' }'), m.group(2)
            corpo = corpo.rstrip()[:-2]
        saida.append((m.group(2), m.group(3),
                      re.sub(r'\s+', ' ', corpo).strip()))
    return saida


novas = declaracoes(KT)
velhas = declaracoes(ANTES)
confere('407 val de topo, todos by lazy (clinit so '
        'cria delegados, longe dos 64 KB)',
        len(novas) == 407 and
        all(tipo == 'by lazy {' for _, tipo, _ in novas),
        f'({len(novas)})')
confere('nenhum val de topo ansioso sobrou',
        not re.search(r'^(private\s+)?val\s+'
                      r'[A-Z][A-Z0-9_]*\s*=',
                      KT.split('class JogoView')[0],
                      re.M))
confere('mesmos nomes, mesma ordem da 0.154.0',
        [n for n, _, _ in novas] ==
        [n for n, _, _ in velhas])
confere('corpos identicos aos da 0.154.0 (so o '
        'wrapper by lazy entrou)',
        [c for _, _, c in novas] ==
        [c for _, _, c in velhas])
clips = [n for n, _, _ in novas
         if n.startswith('CLIP_')]
confere('389 clips + CLIPS_ANIM lazy',
        len(clips) == 389 and
        dict((n, t) for n, t, _ in novas)
        ['CLIPS_ANIM'] == 'by lazy {',
        f'({len(clips)} clips)')
confere('QuadroAnim: mesma contagem de subquadros',
        KT.count('QuadroAnim("') ==
        ANTES.count('QuadroAnim("'),
        f"({KT.count('QuadroAnim(')} chamadas)")
ticks_novo = sum(int(x) for x in re.findall(
    r'QuadroAnim\("[^"]+",\s*(\d+)', KT))
ticks_velho = sum(int(x) for x in re.findall(
    r'QuadroAnim\("[^"]+",\s*(\d+)', ANTES))
confere('ticks dos quadros identicos (frame data '
        'intacto)', ticks_novo == ticks_velho,
        f'({ticks_novo} ticks)')
anim_novo = dict((n, c) for n, _, c in novas)
anim_velho = dict((n, c) for n, _, c in velhas)
confere('CLIPS_ANIM: mesma lista, mesma ordem',
        anim_novo['CLIPS_ANIM'] ==
        anim_velho['CLIPS_ANIM'] and
        anim_novo['CLIPS_ANIM'].count('CLIP_') == 389)
confere('LUTADORES e indices lazy (indice le a '
        'lista lazy sem ordem de clinit)',
        all(dict((n, t) for n, t, _ in novas)[n] ==
            'by lazy {' for n in
            ('LUTADORES', 'DARKNESS_IDX',
             'ASSOMBRADO_IDX', 'PESOS_SUPER_SEQ',
             'AGACHAR_FUNDO', 'HURT_PE', 'HIT_SOCO')))


def balanceado(fonte):
    """() {} [] zerados fora de string/comentario
    (bloco aninhado e template ${}, como o Kotlin;
    mesmo lexer do testar_slots_v154.py)."""
    i, n = 0, len(fonte)
    pilha = [('code', None)]
    paren = chave = colch = 0
    eventos = []
    while i < n:
        topo = pilha[-1]
        c, dois = fonte[i], fonte[i:i + 2]
        if topo[0] == 'linha':
            if c == '\n':
                pilha.pop()
            i += 1
            continue
        if topo[0] == 'bloco':
            if dois == '/*':
                pilha[-1] = ('bloco', topo[1] + 1)
                i += 2
                continue
            if dois == '*/':
                if topo[1] == 1:
                    pilha.pop()
                else:
                    pilha[-1] = ('bloco', topo[1] - 1)
                i += 2
                continue
            i += 1
            continue
        if topo[0] in ('string', 'raw'):
            if topo[0] == 'string' and c == '\\':
                i += 2
                continue
            if fonte[i:i + 3] == '"""' and topo[0] == 'raw':
                pilha.pop()
                i += 3
                continue
            if dois == '${':
                pilha.append(('code', chave))
                chave += 1
                i += 2
                continue
            if topo[0] == 'string' and c == '"':
                pilha.pop()
                i += 1
                continue
            if topo[0] == 'string' and c == '\n':
                eventos.append('string aberta')
                pilha.pop()
                i += 1
                continue
            i += 1
            continue
        if dois == '//':
            pilha.append(('linha',))
            i += 2
            continue
        if dois == '/*':
            pilha.append(('bloco', 1))
            i += 2
            continue
        if fonte[i:i + 3] == '"""':
            pilha.append(('raw',))
            i += 3
            continue
        if c == '"':
            pilha.append(('string',))
            i += 1
            continue
        if c == "'":
            j = i + (3 if fonte[i + 1:i + 2] == '\\' else 2)
            if j < n and fonte[j] == "'":
                i = j + 1
                continue
        if c == '(':
            paren += 1
        elif c == ')':
            paren -= 1
            if paren < 0:
                eventos.append('paren negativo')
        elif c == '[':
            colch += 1
        elif c == ']':
            colch -= 1
        elif c == '{':
            chave += 1
        elif c == '}':
            chave -= 1
            if topo[1] is not None and chave == topo[1]:
                pilha.pop()
                i += 1
                continue
            if chave < 0:
                eventos.append('chave negativa')
        i += 1
    return ((paren, chave, colch) == (0, 0, 0) and
            pilha == [('code', None)] and not eventos)


confere('arquivo balanceado (parenteses/chaves/'
        'colchetes, comentario do cabecalho inteiro)',
        balanceado(KT))
confere('sem declarar 1.0 nem nome antigo no topo',
        '1.0.0' not in GRADLE and
        'Real Fighters' not in README[:2000])

print(f'\n{total - len(falhas)}/{total} OK' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
