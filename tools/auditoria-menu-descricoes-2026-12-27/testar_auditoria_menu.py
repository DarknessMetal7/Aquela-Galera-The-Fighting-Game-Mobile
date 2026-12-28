import re,sys
M=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt',errors='ignore').read()
D=open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c',errors='ignore').read()
R=open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c',errors='ignore').read()
G=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/build.gradle.kts',errors='ignore').read()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
def trecho(t,a,b):
 i=t.find(a); j=t.find(b,i+1); return t[i:j] if i>=0 and j>i else ''
itens=["ARCADE","VS","TREINO","DESAFIOS","SOBREVIVÊNCIA","REPLAYS","PONTUAÇÕES","FICHAS","OPÇÕES","CRÉDITOS"]
# Mobile: geometria da captura real 0.382 (titulo ~14px/letra a 27,
# descricao ~6,3px/letra a 14, titulo x=128, descricao termina x=488)
mm=re.search(r'descricoesMenu = arrayOf\((.*?)\)\n',M,re.S)
descM=re.findall(r'"([^"]*)"',mm.group(1)) if mm else []
chk('mobile 10 descricoes',len(descM)==10)
for nome,desc in zip(itens,descM):
 fim=128+14*len(nome); ini=488-6.3*len(desc)
 chk(f'mobile sem sobrepor {nome} (gap {ini-fim:.0f})',ini-fim>=12)
# 3DS: titulo tam19 (~10px/letra), descricao tam13 (~7,15px/letra),
# mesma ancora 128/488; dinamicas no pior caso plausivel
md=trecho(D,'static void desenharMenuTopo','static void placaFormato')
chk('3ds menu existe',len(md)>500)
dinamicas={
 'ARCADE zeradas':'slot 3 · zeradas (geral): 999 · Sombra liberado' if 'zeradas (geral)' in md else 'slot 3 · zeradas 999 · Sombra livre',
 'ARCADE novo':'slot 3 · 1v1 · 2v2 · 3v3 + chefão' if '1v1 · 2v2' in md else 'slot 3 · 1v1/2v2/3v3 + chefão',
 'SOBREVIVÊNCIA':'ondas sem fim · cura ao vencer' if 'cura ao vencer' in md else 'ondas sem fim · cura',
 'REPLAYS':'999 lutas · DARKNESS x DARKNESS',
 'DESAFIOS':'55 sequências · 55 feitas',
}
for nome,desc in dinamicas.items():
 base=nome.split()[0]; fim=128+10*len(base); ini=488-7.15*len(desc)
 chk(f'3ds sem sobrepor {nome} (gap {ini-fim:.0f})',ini-fim>=12)
# R36S: metrica exata textoLarg n*6*s-s; titulo s=2 x+18,
# descricao s=1 termina x+422
mr=re.search(r'MENU_DESC\[10\]=\{(.*?)\};',R,re.S)
descR=re.findall(r'"([^"]*)"',mr.group(1)) if mr else []
chk('r36s 10 descricoes',len(descR)==10)
for nome,desc in zip(itens,descR):
 fim=18+(len(nome)*12-2); ini=422-(len(desc)*6-1)
 chk(f'r36s sem sobrepor {nome} (gap {ini-fim})',ini-fim>=12)
# texto bate com o modo / canonico nas tres
for rotulo,desc in [('mobile',descM),('r36s',descR)]:
 if len(desc)==10:
  chk(rotulo+' VS formatos+CPU/jogador','1v1' in desc[1] and 'CPU' in desc[1])
  chk(rotulo+' desafios 55','55' in desc[3])
  chk(rotulo+' sobrevivencia ondas+cura','ondas' in desc[4] and 'cura' in desc[4])
chk('3ds VS formatos+CPU/jogador','1v1, 2v2 ou 3v3 · CPU ou jogador' in md)
chk('3ds desafios 55','55 sequências' in md)
# cursor nao trava: volta circular nas tres
chk('mobile cursor circular','volta circular' in M and 'navegarFoco' in M)
chk('3ds cursor circular','menuSel=(menuSel+9)%10' in D and 'menuSel=(menuSel+1)%10' in D)
chk('r36s cursor circular','menuSel=(menuSel+9)%10' in R and 'menuSel=(menuSel+1)%10' in R)
# ordem canonica
for rotulo,t in [('mobile',M),('3ds',D),('r36s',R)]:
 pos=[t.find('"'+i+'"') for i in itens]
 chk(rotulo+' ordem canonica presente',all(p>=0 for p in pos))
vm=re.search(r'VERSAO_JOGO\s*=\s*"([^"]+)"',M).group(1)
chk('mobile versao 0.383.0/code446',vm=='0.383.0' and 'versionCode = 446' in G and 'versionName = "0.383.0"' in G)
chk('3ds versao 0.363.0','#define VERSAO_JOGO "0.363.0"' in D)
chk('r36s versao 2.250.0','#define VERSAO "2.250.0"' in R)
falhas=[n for n,c in checks if not c]
for n,c in checks: print(('OK ' if c else 'FALHA ')+n)
print(f'{len(checks)-len(falhas)}/{len(checks)} OK, FALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
