import re,sys
M=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt',errors='ignore').read()
D=open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c',errors='ignore').read()
R=open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c',errors='ignore').read()
G=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/build.gradle.kts',errors='ignore').read()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
def trecho(t,a,b):
 i=t.find(a); j=t.find(b,i+1); return t[i:j] if i>=0 and j>i else ''
# Mobile menu: logo centro/altura, primeiro item y (10 itens)
mm=trecho(M,'private fun desenharMenu(c: Canvas)','// 0.153.0 aviso')
m=re.search(r'desenharLogoEm\(c, ([\d.]+)f, ([\d.]+)f, ([\d.]+)f\)',mm)
cx,cy,h=map(float,m.groups()); larg=h*960/373; topo,base=cy-h/2,cy+h/2
chk(f'mobile logo sem corte topo ({topo:.0f}>=2)',topo>=2)
chk(f'mobile logo nao encosta ARCADE y182 (gap {182-base:.0f}>=8)',182-base>=8)
chk(f'mobile logo legivel/larga ({larg:.0f}x{h:.0f})',h>=150 and larg>=380)
chk(f'mobile logo dentro da tela x ({cx-larg/2:.0f}..{cx+larg/2:.0f})',cx-larg/2>=8 and cx+larg/2<=952)
# 3DS menu: mesmas coordenadas 960x540, primeiro item y192
md=trecho(D,'static void desenharMenuTopo','static void placaFormato')
m=re.search(r'logoEmM\(([\d.]+),([\d.]+),([\d.]+)\)',md)
cx,cy,h=map(float,m.groups()); larg=h*512/199; topo,base=cy-h/2,cy+h/2
chk(f'3ds logo sem corte topo ({topo:.0f}>=2)',topo>=2)
chk(f'3ds logo nao encosta ARCADE y192 (gap {192-base:.0f}>=8)',192-base>=8)
chk(f'3ds logo legivel/larga ({larg:.0f}x{h:.0f})',h>=150 and larg>=380)
chk(f'3ds logo dentro da tela x ({cx-larg/2:.0f}..{cx+larg/2:.0f})',cx-larg/2>=8 and cx+larg/2<=952)
# R36S menu 640x480: logo w/y, primeiro item y170
mr=trecho(R,'static void desenhaMenu(void)','static void desenhaFormato')
m=re.search(r'int w=(\d+),h=logoH\*w.*?SDL_Rect d=\{320-w/2,(\d+),w,h\}',mr,re.S)
w,y=map(int,m.groups()); h=373*w//960; base=y+h
chk(f'r36s logo sem corte topo (y{y}>=2)',y>=2)
chk(f'r36s logo nao encosta ARCADE y170 (gap {170-base}>=6)',170-base>=6)
chk(f'r36s logo legivel/larga ({w}x{h})',w>=380 and h>=140)
chk(f'r36s logo dentro da tela x ({320-w//2}..{320-w//2+w})',320-w//2>=8 and 320-w//2+w<=632)
# logo aprovada nao redesenhada: assets intactos (dimensoes no codigo)
chk('mobile asset logo 960x373 citado','logo.png 960x373' in M)
chk('3ds asset logo 512x199 citado','gfx/logo.png 512x199' in D)
chk('r36s carrega logo.png','%s/logo.png' in R)
# versoes novas
chk('mobile versao 0.384.0/code447','VERSAO_JOGO = "0.384.0"' in M and 'versionCode = 447' in G and 'versionName = "0.384.0"' in G)
chk('3ds versao 0.364.0','#define VERSAO_JOGO "0.364.0"' in D)
chk('r36s versao 2.251.0','#define VERSAO "2.251.0"' in R)
falhas=[n for n,c in checks if not c]
for n,c in checks: print(('OK ' if c else 'FALHA ')+n)
print(f'{len(checks)-len(falhas)}/{len(checks)} OK, FALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
