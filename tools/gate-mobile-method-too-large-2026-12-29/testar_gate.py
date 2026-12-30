#!/usr/bin/env python3
import hashlib, re, sys
p = '/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
L = open(p).read().splitlines()
falhas = []
lazy = [x for x in L if re.match(r'    private val POSES_PRELOAD\w* by lazy \{', x)]
inline = [x for x in L if re.match(r'    private val POSES_PRELOAD\w* =', x)]
if len(lazy) != 322: falhas.append(f'lazy={len(lazy)} != 322')
if inline: falhas.append(f'inline restantes={len(inline)}')
# strings dentro das declaracoes preload (spans por balanco)
starts = [i for i, x in enumerate(L) if re.match(r'    private val POSES_PRELOAD\w* by lazy \{', x)]
strings = []
for i in starts:
    depth, instr, esc, j = 0, False, False, i
    while True:
        for ch in L[j]:
            if instr:
                if esc: esc = False
                elif ch == '\\': esc = True
                elif ch == '"': instr = False
            else:
                if ch == '"': instr = True
                elif ch in '([{': depth += 1
                elif ch in ')]}': depth -= 1
        if depth == 0: break
        j += 1
    strings += re.findall(r'"([^"]*)"', '\n'.join(L[i:j+1]))
h = hashlib.sha256('\n'.join(strings).encode()).hexdigest()
if len(strings) != 9106: falhas.append(f'strings={len(strings)} != 9106')
if h != '9735d577e7c3d906eaa0c2710fe61bc4ff2fc52466d35403952177ff832a3581':
    falhas.append(f'hash={h}')
src = '\n'.join(L)
if 'VERSAO_JOGO = "0.614.0"' not in src: falhas.append('versao')
if src.index('mostrarLogoDesenvolvedora') > src.index('iniciarIntroVideo(raiz)', src.index('mostrarLogoDesenvolvedora')):
    falhas.append('ordem logo->intro')
print('lazy', len(lazy), 'strings', len(strings), 'hash', h[:12])
print('FALHAS', len(falhas), falhas)
sys.exit(1 if falhas else 0)
