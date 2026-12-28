#!/usr/bin/env python3
# Auditoria fichas/cards verso (2026-12-27): nome/estilo/historia/cor
# batem com o personagem nas tres, sem texto cortado, Jhonatan fora.
import pathlib, re, sys
H=pathlib.Path.home()
M=H/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
D=H/"workspace/jogo-luta-3ds/3ds/source/main.c"
R=H/"workspace/r36s-ports/aquela-galera/src/main.c"
m,d,r=[p.read_text(errors="ignore") for p in (M,D,R)]
falhas=[]
def chk(c,msg):
    print(("OK  " if c else "FALHA ")+msg)
    if not c: falhas.append(msg)
def trecho(t,a,b):
    i=t.index(a); return t[i:t.index(b,i)]

# R36S: verso tem que mostrar NOME REAL igual Mobile/3DS (nao repetir titulo)
real=trecho(r,"static const char* CARD_REAL","static const char* CARD_APELIDO")
for nome in ["GUILHERME FERREIRA (GUIGO)","RODOLPHO MOTTA","LUCAS ARVERES",
             "VICTOR SAGA","DANIEL SALES","ALEX FREIRE","JOÃO MONTEIRO",
             "RAFAEL NAZÁRIO","GIL MARVILA","PAULO VITOR"]:
    chk(nome in real,f"R36S verso nome real: {nome}")
# linha apelido+real cabe no card (x 130..510, fonte 6px/caractere)
apel=trecho(r,"static const char* CARD_APELIDO","static const char* CARD_ESTILO")
reais=re.findall(r'"([^"]+)"',real); apels=re.findall(r'"([^"]+)"',apel)
for i,(a,rr) in enumerate(zip(apels,reais)):
    if i==7: continue
    larg=len(f"{a} - {rr}")*6-1
    chk(320-larg//2>=136 and 320+larg//2<=504,f"R36S verso linha apelido+real {i} sem corte ({larg}px)")
# historia R36S: 2 linhas cabem (x146, 6px/car)
hist=trecho(r,"static const char* CARD_HISTORIA","/* 2.53.0 cor de tema")
for s in re.findall(r'"([^"]+)"',hist):
    chk(146+len(s)*6-1<=504,f"R36S historia sem corte: {s[:34]}")

# 3DS: verso/bottom do Sombra nao pode mostrar SUPER: —
chk('quem==IDX_ASSOMBRADO?"SUPER: O DE QUEM COPIOU, NAS TREVAS"' in d,
    "3DS verso Sombra: super copiado, nao travessao")
chk('snprintf(buf,sizeof(buf),"Super: %s",\n    SUPER_NOME[quem]);' not in d,
    "3DS tela de baixo Sombra: super copiado, nao travessao")
# Mobile: super do Sombra nao e generico
chk('"GOLPE DE DESESPERO"' not in m,"Mobile verso Sombra: super copiado nomeado")

# Jargao interno nao vai pro jogador
chk("Opção D" not in m,"Mobile verso/skin Darkness sem jargao Opcao D")
chk("Opção D" not in d,"3DS verso/skin Darkness sem jargao Opcao D")
chk("casaco" not in trecho(d,"FICHA_TECNICA[N_LUTADORES]","static int sombraLiberadaAgora"),
    "3DS verso Darkness: colete do sprite, nao casaco")

# Mobile verso: titulo completo igual irmas (nao so nome curto)
verso=trecho(m,"private fun desenharVersoCard","private fun desenharFormato")
chk("nomeCompletoCard" in verso or "DARKNESS OF THE MOON" in verso,
    "Mobile verso titulo completo (DARKNESS OF THE MOON etc)")
# Historia Mobile sem frase quebrada (verso usa textosEnding)
chk("pra ele ficar\"" not in m,"Mobile historia Alex: frase completa")
chk("Muay Thai\"\n            \"ao fim" not in m and "entrou de joelho, Muay Thai" not in m,
    "Mobile historia PV: frase completa")

# Cores tema iguais nas tres por personagem
temas=[(168,85,247),(255,120,40),(74,222,128),(56,189,248),(220,38,38),
       (37,99,235),(153,27,27),(125,160,200),(244,63,94),(45,212,191),(249,115,22)]
for t in temas:
    s=f"{t[0]},{t[1]},{t[2]}"; s2=f"{t[0]}, {t[1]}, {t[2]}"
    chk((s in d or s2 in d) and (s in r or s2 in r) and (s in m or s2 in m),
        f"cor tema {t} nas tres")
# Jhonatan fora das ordens de card
chk("0,1,2,3,4,5,6,8,9,10,11" in r,"R36S CARD_ORDEM sem Jhonatan(7), Sombra ultimo")
chk("0,1,2,3,4,5,7,9,10,11,6" in d,"3DS ORDEM_SELECAO sem Jhonatan(8), Sombra ultimo")
chk("JHONATAN" in m and "ORDEM_SELECAO" in m,"Mobile ordem presente (conferida na captura)")
# Caracteristicas ensinadas no verso/historia
for s,msg in [("death metal","Batuta death metal"),("computa","Nuscas computacao"),
              ("quack","Piu quack"),("birra","Mushi birrento"),("poser do rock","Alex poser"),
              ("Agente Seco","Jao agente seco"),("bêbado","Rafael bebado"),("Joe","PV Joe")]:
    chk(s.lower() in (m+d+r).lower(),f"caracteristica ensinada: {msg}")
print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
