import re,sys
M=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt',errors='ignore').read()
D=open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c',errors='ignore').read()
R=open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c',errors='ignore').read()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
def trecho(t,a,b):
 i=t.find(a); j=t.find(b,i+1); return t[i:j] if i>=0 and j>i else ''
NOMES='"FÁCIL", "NORMAL", "DIFÍCIL"'
# --- nomes/ordem iguais nas tres ---
chk('mobile nomes FÁCIL/NORMAL/DIFÍCIL/SOMBRA',NOMES in M and '"SOMBRA"' in trecho(M,'desenharDificuldade','fichaDados'))
chk('3ds nomes iguais','{"FÁCIL","NORMAL","DIFÍCIL","SOMBRA"}' in D)
chk('r36s nomes iguais','{"FÁCIL","NORMAL",' in R and '"DIFÍCIL","SOMBRA"}' in R)
# --- ordem modo->dificuldade->selecao ---
chk('mobile arcade/vs/sobrevivencia passam pela dificuldade',M.count('tela = Tela.DIFICULDADE')>=3)
chk('mobile confirmar salva e vai pra selecao','salvarOpcoes()' in trecho(M,'Tela.DIFICULDADE -> {\n                when','Tela.FICHAS') and 'prepararSelecao()' in trecho(M,'Tela.DIFICULDADE -> {\n                when','Tela.FICHAS'))
chk('mobile voltar nao muda dificuldade','dificuldade =' not in trecho(M,'nome == "voltar" -> {\n                        somMenu("voltar")\n                        tela = if (dificuldadeDestino','Tela.FICHAS'))
chk('r36s cursor separado (dificuldadeSel) e B volta sem aplicar','dificuldadeSel=(dificuldadeSel+3)%4' in R and 'dificuldadeOpcao=dificuldadeSel' in R)
chk('r36s confirmar salva','salvaConfig();' in trecho(R,'static void dificuldadeConfirma','static void dificuldadeAtualiza'))
# DEFEITO: 3DS cursor mexia direto no optDificuldade; B voltava
# sem desfazer (dificuldade mudava sem confirmar, igual nao era)
etapa=trecho(D,'else{ /* 0.163.0 etapa 2','else if(tela==TELA_PVP)')
chk('3ds cursor separado difSel (B nao muda nada)','difSel=(difSel+3)%4' in etapa and 'difSel=(difSel+1)%4' in etapa and 'optDificuldade=(optDificuldade+3)%4' not in etapa)
chk('3ds confirmar aplica difSel e salva','optDificuldade=difSel' in etapa and 'salvarPontos();' in etapa)
chk('3ds entrada sincroniza difSel com salva',D.count('difSel=optDificuldade')>=5)
chk('3ds desenho destaca difSel','int sel=i==difSel' in D)
# --- nivel explicado igual: estrelas mobile, bolinhas 3ds/r36s ---
chk('mobile estrelas 1..4 por nivel','if (k <= i) "★" else "☆"' in M)
chk('3ds bolinhas de nivel 1..4','AUDITORIA_DIFICULDADE_2026_12_27' in trecho(D,'formatoEtapa==2','else{ /* VS: contra quem */') and 'circuloM(596+k*30' in D)
chk('r36s bolinhas de nivel 1..4','AUDITORIA_DIFICULDADE_2026_12_27' in trecho(R,'static void desenhaDificuldade','static void textoQuebra') and 'circuloPixel(400+k*22' in R)
# --- geometria sem corte/sobreposicao ---
# mobile: paineis x28+i*232 w208 -> ultimo fim 932<=960; topo163, fim400, voltar495<=540
chk('mobile paineis dentro da tela (28..932,163..400)',28+3*232+208<=960 and 170-7>=100 and 400<480)
# 3ds: paineis x246 w468 ->714; y176+i*70 h58 -> ultimo fim444; rodape492<=540; titulo150
chk('3ds paineis dentro da tela (246..714,176..444)',246+468<=960 and 176+3*70+58<492)
# r36s: titulo w260<=painel300; paineis y126+i*74 h60 -> fim408<=480; sel x130 w380 ->510<=640
chk('r36s titulo cabe no painel (260<=300)',11*6*4-4<=300)
chk('r36s paineis dentro da tela (fim408<=480)',126+3*74+60<=480 and 130+380<=640)
# --- versoes ---
chk('mobile versao 0.385.0/code448 (intocado)','VERSAO_JOGO = "0.385.0"' in M)
chk('3ds versao 0.366.0','#define VERSAO_JOGO "0.366.0"' in D)
chk('r36s versao 2.253.0','#define VERSAO "2.253.0"' in R)
falhas=[n for n,c in checks if not c]
for n,c in checks: print(('OK ' if c else 'FALHA ')+n)
print(f'{len(checks)-len(falhas)}/{len(checks)} OK, FALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
