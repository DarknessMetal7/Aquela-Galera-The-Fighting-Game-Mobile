import re,sys
M=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt',errors='ignore').read()
D=open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c',errors='ignore').read()
R=open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c',errors='ignore').read()
G=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/build.gradle.kts',errors='ignore').read()
def trecho(t,a,b):
 i=t.find(a); j=t.find(b,i+1); return t[i:j] if i>=0 and j>i else ''
cm=trecho(M,'fun desenharCreditos','fun desenharTitulo')
cd=trecho(D,'desenharCreditosTopo','plateiaShowM')
cr=trecho(R,'"CRÉDITOS",250,204,21','desenhaLegendaFinal')
turma=['Darkness','Batuta','Nuscas','Piu','Mushi','Alex','Jão','Rafael','Gil','PV','Jonathan','Sombra']
checks=[]
def chk(n,c): checks.append((n,bool(c)))
for nome,c in [('mobile',cm),('3ds',cd),('r36s',cr)]:
 chk(nome+' creditos existe',len(c)>200)
 chk(nome+' nome Guigo completo','Guilherme Ferreira (Guigo)' in c or 'GUILHERME FERREIRA (GUIGO)' in c)
 chk(nome+' direitos reservados','direitos reservados' in c.lower())
 for t in turma: chk(nome+' turma '+t, t.lower() in c.lower() or t.upper() in c)
 chk(nome+' sem nome antigo exibido','Real Fighters' not in c and 'Guigo Fighters' not in c)
vm=re.search(r'VERSAO_JOGO\s*=\s*"([^"]+)"',M).group(1)
chk('mobile versao=gradle',('versionName = "%s"'%vm) in G)
chk('3ds versao 0.362.0','#define VERSAO_JOGO "0.362.0"' in D)
chk('r36s versao 2.249.0','#define VERSAO "2.249.0"' in R)
chk('mobile versao 0.382.0',vm=='0.382.0')
falhas=[n for n,c in checks if not c]
for n,c in checks: print(('OK ' if c else 'FALHA ')+n)
print(f'{len(checks)-len(falhas)}/{len(checks)} OK, FALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
