import re
M=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt',errors='ignore').read()
D=open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c',errors='ignore').read()
R=open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c',errors='ignore').read()
G=open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/build.gradle.kts',errors='ignore').read()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
def trecho(t,a,b):
 i=t.find(a); j=t.find(b,i+1); return t[i:j] if i>=0 and j>i else ''
# Mobile TalkBack: foco em opcao tem nome+valor+explicacao, nunca generico
nf=trecho(M,'private fun nomeFocoAcess','private fun atualizarAcessibilidade')
chk('mobile sem foco generico acessibilidade','". Foco em acessibilidade"' not in nf)
chk('mobile sem foco generico opcao','". Foco numa opção"' not in nf)
chk('mobile foco usa linhasOpcoes nome+valor','linhasOpcoes()' in nf and 'linha.second' in nf and 'linha.third' in nf)
chk('mobile foco usa explicacao','explicacaoOpcao(' in nf)
# Mobile explicacoes cobrem todas as chaves das 5 paginas
ex=trecho(M,'private fun explicacaoOpcao','private fun desenharOpcoes')
for chave in ['opcao0','opcao7','carregarJogoSalvo','controle0','controle7','toque0','toque5','treino0','treino5','acess0','acess7']:
 chk('mobile explicacao '+chave,('"'+chave) in ex or chave in ex)
textos=re.findall(r'-> "([^"]+)"',ex)
chk('mobile explicacoes >=20',len(textos)>=20)
chk('mobile explicacoes cabem rodape 15f (<=102 chars)',all(len(t)<=102 for t in textos))
# Mobile rodape mostra explicacao da opcao focada (nao so cor/posicao)
do=trecho(M,'private fun desenharOpcoes','private fun desenharEfeitos')
chk('mobile rodape explicacao focada','explicacaoOpcao(focoFisico' in do)
chk('mobile desenhar usa linhasOpcoes','val linhas = linhasOpcoes()' in do)
# 3DS ja explica a selecionada nas 3 paginas (irma limpa)
for nome,arr,n in [('jogo','ajuda[8]',8),('controles','ajudaC[10]',10),('acess','ajudaA[5]',5)]:
 seg=trecho(D,'const char*'+arr.split('[')[0]+'['+str(n)+']','};')
 chk('3ds ajuda '+nome+' completa',seg.count('"')>=2*n)
chk('3ds rodape ajuda selecionada','ajuda[optSel]' in D and 'ajudaC[optSel]' in D and 'ajudaA[optSel]' in D)
# R36S: ajuda por opcao selecionada (pagina geral + acessibilidade)
chk('r36s ajuda geral por opcao','AJUDA_OPCOES[10]' in R and 'AJUDA_OPCOES[opcoesSel]' in R)
chk('r36s ajuda acess por opcao','AJUDA_ACESS[6]' in R and 'AJUDA_ACESS[acessSel]' in R)
for arr,n in [('AJUDA_OPCOES',10),('AJUDA_ACESS',6)]:
 seg=trecho(R,arr+'['+str(n)+']','};')
 ts=re.findall(r'"([^"]*)"',seg)
 chk('r36s '+arr+' completa',len(ts)>=n)
 chk('r36s '+arr+' cabe 640 (<=96 chars)',all(len(t)<=96 for t in ts))
# Mobile subtitulo OPCOES nao fica atras do 1o painel (captura 0.385)
do2=trecho(M,'private fun desenharOpcoes','private fun desenharEfeitos')
chk('mobile subtitulo opcoes fora do painel','cabecalhoMenu(c, "OPÇÕES", "")' in do2 and 'texto(c, subtitulo, 480f, 66f' in do2)
subs=re.findall(r'-> "([^"]+)"',trecho(do2,'val subtitulo','cabecalhoMenu'))
chk('mobile subtitulos curtos topo',len(subs)>=5 and all(len(t)<=38 for t in subs))
# versoes
chk('mobile 0.385.0/code448','versionCode = 448' in G and 'versionName = "0.385.0"' in G and '"0.385.0"' in M)
chk('r36s 2.252.0','#define VERSAO "2.252.0"' in R)
chk('3ds 0.365.0 intocado','#define VERSAO_JOGO "0.365.0"' in D)
for n,c in checks: print(('OK  ' if c else 'FALHA ')+n)
print('FALHAS',sum(1 for _,c in checks if not c),'de',len(checks))
