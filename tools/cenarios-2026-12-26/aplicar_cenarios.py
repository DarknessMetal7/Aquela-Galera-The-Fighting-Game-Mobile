#!/usr/bin/env python3
# CENARIOS_2026_12_26: Praca da Roldao + Sala de Pratica com
# fundo pintado original nosso nas tres versoes (metodo da
# Usina), camadas vivas mantidas, procedural vira reserva.
# So desenho/asset; gameplay/hitbox/ticks/posicoes intactos.
import pathlib, shutil
H = pathlib.Path.home()
TOOLS = H / "workspace/jogo-luta-3ds/mobile/tools/cenarios-2026-12-26"
MOB = H / "workspace/jogo-luta-3ds/mobile"
DS = H / "workspace/jogo-luta-3ds/3ds"
R36 = H / "workspace/r36s-ports/aquela-galera"

def troca(path, pares):
    s = path.read_text(errors="surrogateescape")
    for velho, novo in pares:
        if novo in s and velho not in s:
            continue
        assert velho in s, f"{path}: nao achei {velho[:80]!r}"
        s = s.replace(velho, novo, 1)
    path.write_text(s, errors="surrogateescape")
    print("editado", path)

# ---- assets ----
shutil.copy(TOOLS/"praca-960x540.png", MOB/"app/src/main/assets/cenarios/praca.png")
shutil.copy(TOOLS/"pratica-960x540.png", MOB/"app/src/main/assets/cenarios/treino.png")
shutil.copy(TOOLS/"praca-448x252.png", DS/"gfx/cenario_praca.png")
shutil.copy(TOOLS/"pratica-448x252.png", DS/"gfx/cenario_treino.png")
shutil.copy(TOOLS/"praca-960x540.png", R36/"gamedata/cenarios/praca.png")
shutil.copy(TOOLS/"pratica-960x540.png", R36/"gamedata/cenarios/treino.png")
t3s = DS/"gfx/cenarios.t3s"
if "cenario_praca.png" not in t3s.read_text():
    t3s.write_text(t3s.read_text().rstrip()+"\ncenario_praca.png\n")
print("assets copiados")

# ---- Mobile ----
kt = MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
troca(kt, [
("""        // 0.80.0 Praca da Turma e desenhada por codigo
        // (desenharPracaLuta), sem asset novo
        if (cenario == 4) return null
        if (cenariosBmp.containsKey(cenario)) return cenariosBmp[cenario]
        val nome = when (cenario) { 2 -> "bar"; 3 -> "terror"; else -> "treino" }""",
 """        // CENARIOS_2026_12_26: Praca da Roldao ganha fundo
        // pintado (praca.png, mesmo asset 3DS/R36S); o
        // palco por codigo (desenharPracaLuta) vira reserva
        // se o asset faltar. Pratica: treino.png novo
        // (sala com espelho/sacos/tatame, sai a cidade roxa).
        if (cenariosBmp.containsKey(cenario)) return cenariosBmp[cenario]
        val nome = when (cenario) {
            2 -> "bar"; 3 -> "terror"; 4 -> "praca"; else -> "treino" }"""),
("""            matriz.setSaturation(if (cenario == 2) 1.06f else 1.10f)
            val escurece = if (cenario == 2)""",
 """            matriz.setSaturation(
                if (cenario == 2) 1.06f
                else if (cenario == 3) 1.10f else 1.03f)
            val escurece = if (cenario == 1 || cenario == 4)
                // CENARIOS_2026_12_26 fundos novos: so recua
                // leve, sem veu chapado apagando a pintura
                android.graphics.ColorMatrix(floatArrayOf(
                    0.94f, 0f, 0f, 0f, -4f, 0f, 0.92f, 0f, 0f, -5f,
                    0f, 0f, 0.98f, 0f, 0f, 0f, 0f, 0f, 1f, 0f))
            else if (cenario == 2)"""),
("""            if (cenario == 2) {
                val dxU = dx.coerceIn(-18f, 18f)""",
 """            if (cenario != 3) {
                // CENARIOS_2026_12_26 Praca/Pratica no mesmo
                // zoom 1,04 da Usina (Terror mantem o dele)
                val dxU = dx.coerceIn(-18f, 18f)"""),
("""            p.shader = if (cenario == 2) gradVeuUsina
                else gradVeuPalco""",
 """            p.shader = if (cenario == 3) gradVeuPalco
                else gradVeuUsina // veu leve nos fundos novos"""),
("""                else -> intArrayOf(190, 140, 255) // pratica: roxo""",
 """                else -> intArrayOf(150, 190, 255) // pratica: luar frio"""),
("""                    p.color = Color.argb((18 + pulso * 22).toInt(), 168, 85, 247)""",
 """                    p.color = Color.argb((12 + pulso * 16).toInt(), 96, 180, 250) // CENARIOS_2026_12_26 filete frio no tatame"""),
# cordoes ancorados nos postes/coreto pintados
("""            val x0 = (if (trecho == 0) 316f else 480f) + dx * 1.6f
            val x1 = (if (trecho == 0) 480f else 644f) + dx * 1.6f
            val y0 = 272f; val y1 = if (trecho == 0) 196f else 272f
            val yMeio = if (trecho == 0) 272f else 196f""",
 """            // CENARIOS_2026_12_26 ancoras do fundo pintado:
            // postes x~232/752, topo do coreto x=480
            val x0 = (if (trecho == 0) 232f else 480f) + dx * 1.6f
            val x1 = (if (trecho == 0) 480f else 752f) + dx * 1.6f
            val y0 = 258f; val y1 = if (trecho == 0) 218f else 258f
            val yMeio = if (trecho == 0) 258f else 218f"""),
])

# workflow mobile confere praca.png
troca(MOB/".github/workflows/build.yml", [
("for f in cenarios/bar.png cenarios/terror.png cenarios/treino.png logo.png; do",
 "for f in cenarios/bar.png cenarios/terror.png cenarios/treino.png cenarios/praca.png logo.png; do"),
])

# ---- 3DS ----
c = DS/"source/main.c"
troca(c, [
('#define ATLAS_CENARIOS_N 3 /* 0.142.0 bar/terror/treino (5551) */',
 '#define ATLAS_CENARIOS_N 4 /* CENARIOS_2026_12_26 bar/terror/treino/praca (5551) */'),
(""" if(idx==4)desenharPracaLutaM(par); /* 0.73.0 sem PNG */
 else if(imgAtlasOk(cenarios,idx-1,ATLAS_CENARIOS_N)){""",
 """ /* CENARIOS_2026_12_26 Praca com fundo pintado no atlas
  * (idx4 -> imagem 3); palco por codigo vira reserva */
 if(idx==4&&!imgAtlasOk(cenarios,3,ATLAS_CENARIOS_N))
  desenharPracaLutaM(par);
 else if(imgAtlasOk(cenarios,idx-1,ATLAS_CENARIOS_N)){"""),
("float dw=TOP_W*(idx==1?1.04f:1.16f)*camZoom,dh=dw*ih/iw;",
 "float dw=TOP_W*(idx==2?1.16f:1.04f)*camZoom,dh=dw*ih/iw; /* cenarios novos 1,04 */"),
("rectM(-180,-100,1320,740,CORA(4,2,12,idx==1?6:52)); /* video: Usina quente aparece */",
 "rectM(-180,-100,1320,740,CORA(4,2,12,idx==2?52:6)); /* CENARIOS_2026_12_26 veu leve, Terror pesado */"),
("rectM(-180,330,1320,310,CORA(2,1,8,idx==1?10:36));",
 "rectM(-180,330,1320,310,CORA(2,1,8,idx==2?36:10));"),
("elipseM(480-360,40,720,400,CORA(255,190,105,idx==1?34:13));",
 "elipseM(480-360,40,720,400,CORA(255,190,105,idx==2?13:30));"),
("elipseM(480-250,80,500,330,CORA(255,222,165,idx==1?26:10));",
 "elipseM(480-250,80,500,330,CORA(255,222,165,idx==2?10:22));"),
("elipseM(480-150,120,300,260,CORA(255,240,205,idx==1?16:6));",
 "elipseM(480-150,120,300,260,CORA(255,240,205,idx==2?6:14));"),
("for(int i=0;i<8;i++)rectM(0,452+i*11,960,11,CORA(0,0,0,idx==1?3+i*3:8+i*5));",
 "for(int i=0;i<8;i++)rectM(0,452+i*11,960,11,CORA(0,0,0,idx==2?8+i*5:3+i*3));"),
("rectM(0,450,960,4,CORA(255,220,150,idx==1?170:110));",
 "rectM(0,450,960,4,CORA(255,220,150,idx==2?110:150));"),
("""   i%2?CORA(168,85,247,(idx==1?44:20)-i*2):
       CORA(255,190,110,(idx==1?52:24)-i*3));}""",
 """   i%2?CORA(168,85,247,(idx==2?20:36)-i*2):
       CORA(255,190,110,(idx==2?24:44)-i*3));}"""),
("for(int i=0;i<6;i++){int a=idx==1?52-i*8:86-i*14;",
 "for(int i=0;i<6;i++){int a=idx==2?86-i*14:52-i*8;"),
# pratica: scanline/holograma recuam sobre o dojo pintado
("""  rectM(0,sy2,960,3,CORA(56,189,248,60));
  rectM(0,sy2+3,960,10,CORA(56,189,248,18));""",
 """  rectM(0,sy2,960,3,CORA(56,189,248,18)); /* CENARIOS_2026_12_26 recua */
  rectM(0,sy2+3,960,10,CORA(56,189,248,7));"""),
("CORA(139,92,246,a));}}",
 "CORA(96,180,250,a/2));}} /* anel frio no tatame */"),
("int alfa=42+((frameCena/12+i)%3)*26;",
 "int alfa=18+((frameCena/12+i)%3)*12;"),
("CORA(56,189,248,aceso?120:34));}}}",
 "CORA(56,189,248,aceso?52:16));}}}"),
])

# 3DS: camada viva da Praca sobre o fundo pintado
s = c.read_text(errors="surrogateescape")
marca = " /* primeiro plano: colunas escuras nas bordas"
bloco = """ else if(idx==4){ /* CENARIOS_2026_12_26 Praca viva sobre
  * o fundo pintado: plateia atras da grade vibrando,
  * vagalumes e folhas (elementos de sempre, sem faixa/
  * banda de codigo duplicando o coreto pintado) */
  float excit=1.0f+(comboHits>=2?0.9f:0)+
   (fase==FASE_FIM_ROUND||fase==FASE_FIM_LUTA?1.2f:0)+
   (hitstop>0?0.7f:0);
  for(int i=0;i<10;i++){float px=48+i*96+par*6.0f;
   float bob=fabsf(senoT(frameCena/13.0f-i*0.62f))*7*excit;
   bob=(float)((int)(bob/3.0f)*3);
   elipseM(px-26,436-bob,52,26,COR(14,10,28));
   circuloM(px,428-bob,14,COR(14,10,28));}
  rectM(-80,422,1120,4,COR(96,100,124));
  rectM(-80,448,1120,4,COR(96,100,124));
  for(int i=0;i<17;i++)
   rectM(-40+i*64+par*6.0f,422,4,30,COR(80,84,108));
  for(int i=0;i<10;i++){
   float vx=fmodf(i*211.0f+frameCena*0.3f,960);
   float vy=300+fmodf(i*67.0f,120)+
    senoT(frameCena/19.0f+i*1.7f)*9;
   int alfa=70+(int)(90*(0.5f+0.5f*
    senoT(frameCena/11.0f+i*2.3f)));
   circuloM(vx,vy,2.5f,CORA(255,232,150,alfa));}
  for(int i=0;i<6;i++){
   float lx=fmodf(i*157.0f+frameCena*(0.5f+i*0.07f),980.0f)-10;
   float ly=fmodf(i*89.0f+frameCena*0.35f,420.0f);
   if((frameCena/8+i)%2)rectM(lx,ly,8,4,CORA(190,130,70,150));
   else rectM(lx,ly,4,8,CORA(190,130,70,150));}}
"""
if "Praca viva sobre" not in s:
    assert marca in s
    s = s.replace(marca, bloco + marca, 1)
    c.write_text(s, errors="surrogateescape")
    print("3ds praca viva ok")

# ---- R36S ----
r = R36/"src/main.c"
s = r.read_text(errors="surrogateescape")
# loader generico + camadas vivas, antes de desenhaFundoPraca
ancora = "static void desenhaFundoPraca(int escuro,float cam){"
novo = """/* CENARIOS_2026_12_26: fundos pintados da Praca da
   Roldao e da Sala de Pratica, MESMOS assets do Mobile/
   3DS (praca.png/treino.png 960x540 em gamedata/cenarios),
   desenhados 704x396 ancorados no rodape com parallax
   leve, igual a Usina. Por cima so camadas vivas (plateia
   da grade/vagalumes na Praca; poeira/luz na Pratica);
   o procedural antigo de cada uma vira reserva se o PNG
   faltar. So desenho. */
static SDL_Texture*texFundoCen[2]; static int fundoCenTentou[2];
static int desenhaFundoCenPNG(int qual,int escuro,float cam){
  /* qual: 0=praca, 1=treino(pratica) */
  if(!fundoCenTentou[qual]){ char path[768]; int w=0,h=0;
    fundoCenTentou[qual]=1;
    snprintf(path,sizeof path,"%s/cenarios/%s.png",baseDir,
             qual?"treino":"praca");
    texFundoCen[qual]=carregaPNG(path,&w,&h);
    if(texFundoCen[qual]&&(w!=960||h!=540)){
      SDL_DestroyTexture(texFundoCen[qual]);
      texFundoCen[qual]=NULL; } }
  if(!texFundoCen[qual]) return 0;
  { int dx=-(int)((cam-CAM_MAX/2.0f)*0.10f);
    SDL_Rect dst={-32+dx+cenaDX,84+cenaDY,704,396};
    cor(10,6,16,255); ret(-24,0,LW+48,LH);
    copiaTex(texFundoCen[qual],NULL,&dst); }
  modoMistura(SDL_BLENDMODE_BLEND);
  if(qual==0){ /* Praca viva: plateia da grade + vagalumes */
    int i;
    float amp=plateiaAnim>0?6.0f:2.0f+pulsoBatida()*1.6f;
    for(i=0;i<18;i++){ int x=px((float)(i*58-40),cam,0.82f);
      int pulo=(int)(fabsf(sinf(cenaFrame*(plateiaAnim>0?
        0.30f:0.16f)+i*1.71f))*amp);
      if(x<-30||x>LW+10) continue;
      cor(14,10,28,255);
      ret(x,398-pulo,26,26); ret(x+4,384-pulo,18,16);
      if(plateiaAnim>0||i%3==0){ ret(x-4,388-pulo,5,16);
        ret(x+25,388-pulo,5,16); } }
    cor(96,100,124,255); ret(-24,402,LW+48,3);
    ret(-24,420,LW+48,3);
    for(i=0;i<17;i++){ int x=px((float)(i*64-40),cam,0.82f);
      cor(80,84,108,255); ret(x,402,3,21); }
    for(i=0;i<14;i++){ unsigned hh=hashInt((unsigned)i*53u+7u);
      int x=(int)((hh%620)+(cenaFrame/3+i*7)%40)-20;
      int y=250+(int)(hh%110)+
        (int)(sinf(cenaFrame*0.05f+i*1.7f)*6);
      int alfa=70+((cenaFrame/6+i*3)%5)*36;
      cor(255,232,150,alfa>230?230:alfa); ret(x,y,3,3); }
  } else { /* Pratica viva: poeira na luz + brilho das
              lampadas pintadas respirando */
    int i;
    for(i=0;i<22;i++){ unsigned hh=hashInt((unsigned)i*71u+13u);
      int x=60+(int)(hh%520);
      int y=90+(int)((hh>>8)%260)+
        (int)(sinf(cenaFrame*0.03f+i*2.1f)*8);
      cor(200,220,255,36+((cenaFrame/9+i)%4)*14);
      ret(x,y,2,2); }
    { int pulso=18+(int)(10*sinf(cenaFrame*0.04f));
      cor(255,190,110,pulso); ret(150,96,90,70);
      ret(400,96,90,70); }
  }
  if(escuro){ cor(4,2,10,120); ret(-24,0,LW+48,LH); }
  return 1;
}
"""
if "desenhaFundoCenPNG" not in s:
    assert ancora in s
    s = s.replace(ancora, novo + ancora, 1)
    # liga nos dois fundos procedurais (reserva)
    s = s.replace(ancora + "\n", ancora +
        "\n  if(desenhaFundoCenPNG(0,escuro,cam)) return;\n", 1)
    ancora2 = "static void desenhaFundoPratica(int escuro,float cam){"
    assert ancora2 in s
    s = s.replace(ancora2 + "\n", ancora2 +
        "\n  if(desenhaFundoCenPNG(1,escuro,cam)) return;\n", 1)
    r.write_text(s, errors="surrogateescape")
    print("r36s fundos ok")

troca(r, [
("cor(9,5,18,cenarioAtual==CEN_USINA?30:58); ret(-24,0,LW+48,FLOOR_Y+8); /* USINA_2026_12_26 veu leve */",
 "cor(9,5,18,cenarioAtual==CEN_TERROR?58:30); ret(-24,0,LW+48,FLOOR_Y+8); /* CENARIOS_2026_12_26 veu leve nos fundos pintados */"),
])
print("OK aplicar_cenarios")
