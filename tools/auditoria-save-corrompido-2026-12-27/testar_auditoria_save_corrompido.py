#!/usr/bin/env python3
"""Auditoria save corrompido/antigo 2026-12-27.

Defeitos provados:
1. Card liberado so libera zerando o Arcade, mas se o contador
   de zeradas corrompe/some (e o resto do save esta bom), o
   Sombra relockava nas tres versoes. Piso: card liberado
   prova >=1 zerada (igual placar venceu=1 do R36S).
2. Mobile: mascara de cards com valor absurdo (>4095, nunca
   gravado pelo jogo) caia no coerceIn e virava TODOS os
   cards. Faixa impossivel = chave recusada (0), igual
   3DS (mask>=4096 recusa) e R36S (string exata de 12).

Tambem fuzz dos parsers reais do 3DS (extraidos do main.c):
truncamento em todo ponto, bitflip em todo bit, NUL, lixo
depois do CHK e valor absurdo com checksum valido -- sem
crash (ASan/UBSan) e sem aceitar mutacao que mude o valor.
"""
import os, re, subprocess, sys, tempfile

RAIZ = os.path.expanduser("~/workspace")
MOBILE = f"{RAIZ}/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
DS = f"{RAIZ}/jogo-luta-3ds/3ds/source/main.c"
R36S = f"{RAIZ}/r36s-ports/aquela-galera/src/main.c"
falhas = []
total = 0

def checa(nome, cond):
    global total
    total += 1
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

mob = open(MOBILE).read()
ds = open(DS).read()
r36 = open(R36S).read()

# --- 1. piso cards -> zeradas nas tres ---
checa("Mobile piso cards->zerada",
      "AUDITORIA_SAVE_CORROMPIDO_2026_12_27" in mob
      and re.search(r"cardsDesbloqueados != 0 &&\s*\n?\s*arcadeZeradas < 1", mob) is not None)
checa("3DS piso cards->zerada em carregarCards",
      "AUDITORIA_SAVE_CORROMPIDO_2026_12_27" in ds
      and re.search(r"cardsLiberados&&zeradasArcade<1\)zeradasArcade=1", ds) is not None)
checa("R36S piso cards->zerada no carregaConfig",
      "AUDITORIA_SAVE_CORROMPIDO_2026_12_27" in r36
      and "cardsProvamZerada" in r36)

# simulacao da regra (piso, nunca diminui, sem card nao inventa)
def piso(zeradas, cards):
    return max(zeradas, 1) if cards else zeradas
checa("regra piso: contador corrompido 0 + card = 1", piso(0, 0b1) == 1)
checa("regra piso: sem card nao inventa", piso(0, 0) == 0)
checa("regra piso: contador maior fica", piso(7, 0b1) == 7)

# --- 2. Mobile mascara absurda nao vira todos os cards ---
ancora = mob.index('"cards_desbloqueados", 0)')
trecho = mob[ancora - 400:ancora + 700]
checa("Mobile cards sem coerceIn pra mascara cheia",
      ".coerceIn(0, (1 shl LUTADORES.size) - 1)" not in trecho)
checa("Mobile cards faixa-ou-zero",
      "in 0..((1 shl LUTADORES.size) - 1)" in trecho)
def mascara(v):
    return v if 0 <= v <= 4095 else 0
checa("regra mascara: absurdo 999999 recusa", mascara(999999) == 0)
checa("regra mascara: legitima cheia fica", mascara(4095) == 4095)
checa("regra mascara: negativa recusa", mascara(-1) == 0)

# --- 3. fuzz parsers reais do 3DS ---
linhas = ds.splitlines(True)
def grab_fn(nome):
    s = next(i for i, l in enumerate(linhas)
             if re.match(rf"static int {nome}\(", l))
    depth, started = 0, False
    for i in range(s, len(linhas)):
        depth += linhas[i].count("{") - linhas[i].count("}")
        if "{" in linhas[i]:
            started = True
        if started and depth == 0:
            return "".join(linhas[s:i + 1])
    raise RuntimeError(nome)

s = next(i for i, l in enumerate(linhas) if "static unsigned saveChecksum" in l)
e = next(i for i in range(s, len(linhas)) if "gravacao atomica UNICA" in linhas[i])
base = "".join(linhas[s:e]).rsplit("\n/* 0.74.0 gravacao", 1)[0]
fns = ["lerSaveArquivo", "lerDesafiosArquivo", "lerBonecoArquivo",
       "lerSobrevivenciaArquivo", "lerAcessibilidadeArquivo",
       "lerTouchCstickArquivo", "lerZeradasArquivo",
       "lerCardsArquivo", "lerSlotArquivo"]
parsers = base + "\n" + "\n".join(grab_fn(f) for f in fns)

harness = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N_PONTOS 8
#define N_SELECAO 12
#define N_LUTADORES 12
#define IDX_JHONATAN 8
#define BREC_ESPACOS 3
#define BREC_MAX 600
static unsigned char bonecoRecCarga[BREC_ESPACOS][BREC_MAX];
static int bonecoRecCargaLen[BREC_ESPACOS];
''' + parsers + r'''
static const char *PATH;
static void grava(const unsigned char *d,size_t n){
  FILE*f=fopen(PATH,"wb"); fwrite(d,1,n,f); fclose(f); }
static int tentaTodos(void){
  int quem[N_PONTOS],pts[N_PONTOS],opt[6],temOpt,ctl[7],temCtl;
  unsigned long long feitos; int q,o,pt,v[4],v2[2],z,mask,sl,r=0;
  if(lerSaveArquivo(PATH,quem,pts,opt,&temOpt,ctl,&temCtl))r|=1;
  if(lerDesafiosArquivo(PATH,&feitos))r|=2;
  if(lerBonecoArquivo(PATH))r|=4;
  if(lerSobrevivenciaArquivo(PATH,&q,&o,&pt))r|=8;
  if(lerAcessibilidadeArquivo(PATH,v))r|=16;
  if(lerTouchCstickArquivo(PATH,v2))r|=32;
  if(lerZeradasArquivo(PATH,&z)){r|=64; if(z<0||z>999999)return -1;}
  if(lerCardsArquivo(PATH,&mask)){r|=128; if(mask<0||mask>=4096)return -1;}
  if(lerSlotArquivo(PATH,&sl)){r|=256; if(sl<1||sl>3)return -1;}
  return r; }
static char *comChk(const char *corpo){
  static char buf[8192]; int n=snprintf(buf,sizeof buf,"%s",corpo);
  snprintf(buf+n,sizeof buf-n,"CHK %08x\n",saveChecksum(buf,n));
  return buf; }
int main(int argc,char**argv){
  PATH=argv[1];
  const char *corpos[]={
    "RFZE1\nZERADAS 3\n","RFCD1\nCARDS 2047\n","RFSL1\nATIVO 2\n",
    "RFDS1\nFEITOS fff\n","RFSV1\nRECORDE 0 5 12345\n",
    "RFAC1\nACESS 1 2 1 0\n","RFCT1\nTOUCH 1 0\n",
    "RFPT3\n0 50000\n1 42000\n4 35000\n5 28000\n2 22000\n3 16000\n6 10000\n0 5000\nOPT 60 1 1 1 0 0\nCTL 0 1 2 3 4 5 1\n",
    "RFBG1\nESPACO 0 2 0102\nESPACO 1 0 -\nESPACO 2 1 09\n",
    "RFPT2\n0 50000\n1 42000\n4 35000\n5 28000\n2 22000\n3 16000\n6 10000\n0 5000\nOPT 60 1 1 1 0 0\n"};
  static char copias[16][8192]; int nv=0;
  for(unsigned i=0;i<sizeof corpos/sizeof*corpos;i++)
    strcpy(copias[nv++],comChk(corpos[i]));
  strcpy(copias[nv++],"RFPT1\n0 50000\n1 42000\n4 35000\n5 28000\n"
                      "2 22000\n3 16000\n6 10000\n0 5000\n");
  long casos=0; int ruins=0;
  for(int i=0;i<nv;i++){
    size_t len=strlen(copias[i]);
    grava((unsigned char*)copias[i],len); casos++;
    if(tentaTodos()<=0){printf("valido %d recusado\n",i); ruins++;}
    for(size_t t=0;t<len;t++){ /* truncamento */
      grava((unsigned char*)copias[i],t); casos++;
      int r=tentaTodos();
      /* so tolera perder o \n final (CRLF/sem newline) e o
         RFPT1 antigo sem checksum com placar completo */
      if(r!=0 && !(t==len-1 && copias[i][len-1]=='\n')){
        printf("TRUNC aceito %d t=%zu\n",i,t); ruins++; } }
    for(size_t t=0;t<len;t++)for(int b=0;b<8;b++){ /* bitflip */
      static unsigned char m[8192]; memcpy(m,copias[i],len);
      m[t]^=(1<<b); grava(m,len); casos++;
      int r=tentaTodos();
      /* flip de caixa em hex do CHK nao muda o valor;
         RFPT1 sem checksum aceita valor na faixa (placar) */
      int hexChk = t>=len-9 && (b==5 ||
        (b==4 && copias[i][t]=='0')); /* caixa/zero->espaco: mesmo valor */
      if(r!=0 && !hexChk && i!=nv-1){
        printf("FLIP aceito %d t=%zu b=%d\n",i,t,b); ruins++; } }
    { static unsigned char m[9000]; memcpy(m,copias[i],len);
      memcpy(m+len,"LIXO\n",5); grava(m,len+5); casos++;
      if(tentaTodos()!=0){printf("LIXO aceito %d\n",i); ruins++;} }
  }
  const char *absurdos[]={
    "RFZE1\nZERADAS 1000000\n","RFZE1\nZERADAS -1\n",
    "RFZE1\nZERADAS 99999999999999999999\n",
    "RFCD1\nCARDS 4096\n","RFCD1\nCARDS -1\n",
    "RFSL1\nATIVO 0\n","RFSL1\nATIVO 99\n",
    "RFDS1\nFEITOS 1000000000000000\n",
    "RFSV1\nRECORDE 99 99999 99999999\n",
    "RFAC1\nACESS 9 9 9 9\n","RFCT1\nTOUCH 2 2\n"};
  for(unsigned i=0;i<sizeof absurdos/sizeof*absurdos;i++){
    char *c=comChk(absurdos[i]); grava((unsigned char*)c,strlen(c));
    casos++;
    if(tentaTodos()!=0){printf("ABSURDO aceito %u\n",i); ruins++;} }
  printf("casos=%ld ruins=%d\n",casos,ruins);
  return ruins!=0; }
'''
with tempfile.TemporaryDirectory() as td:
    src = os.path.join(td, "fuzz.c")
    exe = os.path.join(td, "fuzz")
    open(src, "w").write(harness)
    comp = subprocess.run(
        ["cc", "-std=c99", "-w", "-fsanitize=address,undefined", "-g",
         "-o", exe, src], capture_output=True, text=True)
    checa("fuzz 3DS compila", comp.returncode == 0)
    if comp.returncode == 0:
        run = subprocess.run([exe, os.path.join(td, "caso.txt")],
                             capture_output=True, text=True, timeout=300)
        print(run.stdout.strip())
        checa("fuzz 3DS trunc/flip/absurdo sem aceitar mutacao",
              run.returncode == 0)

# --- 4. R36S/Mobile superficies auditadas (estatico) ---
checa("R36S cardsParse string exata 12",
      "if(n!=12) return 0;" in r36)
checa("R36S config linha longa descartada inteira",
      "return longa?2:1;" in r36 and "if(r==2) continue;" in r36)
checa("Mobile leitura isolada por chave",
      "fun lerInt(chave: String, padrao: Int)" in mob)
checa("Mobile sequencia/desafios com teto de texto",
      "it.length <= 8192" in mob and "it.length <= 2048" in mob)

print(f"\n{total - len(falhas)}/{total} OK, FALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
