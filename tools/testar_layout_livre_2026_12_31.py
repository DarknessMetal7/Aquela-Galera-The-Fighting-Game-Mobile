import re, os
P=os.path.expanduser('~/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
s=open(P,encoding='utf-8').read(); b=open(P+'.bak-antes-layout-livre-2026-12-31',encoding='utf-8').read()
for ch in '{}()[]':
    print(ch, b.count(ch), '->', s.count(ch), 'delta', s.count(ch)-b.count(ch))
def clip(nome, prox):
    i=s.index(f'val {nome} by lazy'); j=s.index(prox, i)
    seg=s[i:j]; qs=re.findall(r'QuadroAnim\("(\w+)", (\d+)', seg)
    print(nome, len(qs), 'quadros', sum(int(t) for _,t in qs), 'ticks', [q for q,_ in qs])
    assert all('hit =' not in seg.split(q)[1].split('QuadroAnim')[0] for q,_ in qs)
clip('CLIP_ANDAR','// Correr')
clip('CLIP_CORRER','// Pular')
for k in ['op_layout_livre','op_dir_livre_x','op_botoes_livres','toque8','editorSalvar','toqueEditorLayout','desenharEditorLayout','restaurarLayoutLivre']:
    print(k, s.count(k))
# assets wc/cr existem pros 12
base=os.path.expanduser('~/workspace/jogo-luta-3ds/mobile/app/src/main/assets/sprites')
for d in sorted(os.listdir(base)):
    f=set(os.listdir(f'{base}/{d}/skin1'))
    falta=[f'wc{i:02d}.png' for i in range(1,25)]+[f'cr{i:02d}.png' for i in range(1,19)]
    falta=[x for x in falta if x not in f]
    assert not falta, (d,falta)
print('assets wc01-24/cr01-18 OK nos 12')
