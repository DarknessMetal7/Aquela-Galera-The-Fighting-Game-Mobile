#!/usr/bin/env python3
"""Renders das telas novas/alteradas na paridade Mobile 0.13.0 /
3DS 0.8.0 (VS no Mobile, vitoria grande, HUD grande + Usina
viva, intro e menu com pontuacoes no 3DS). Mesmo layout/cores
do codigo; rotulo honesto: render, nao captura do aparelho."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE = os.path.join(os.path.dirname(__file__), "..", "..")
ASSETS = os.path.join(BASE, "mobile/app/src/main/assets")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
W, H, CHAO = 960, 540, 468

def fonte(tam, bold=True):
    return ImageFont.truetype(FB if bold else FR, tam)

def texto(d, s, x, y, tam, cor, anchor="mm", bold=True):
    d.text((x+2, y+2), s, font=fonte(tam, bold), fill=(0,0,0), anchor=anchor)
    d.text((x, y), s, font=fonte(tam, bold), fill=cor, anchor=anchor)

def contorno(d, s, x, y, tam, cor, cont):
    for dx, dy in [(-2,0),(2,0),(0,-2),(0,2),(-2,-2),(2,2)]:
        d.text((x+dx, y+dy), s, font=fonte(tam), fill=cont, anchor="mm")
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor="mm")

def grade(img):
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y/H
        d.line([(0,y),(W,y)], fill=(int(24-16*t), int(10-6*t), int(44-26*t)))
    for x in range(0, W+1, 60):
        d.line([(x,0),(x,CHAO)], fill=(139,92,246,90), width=2)
    for y in range(0, CHAO+1, 60):
        d.line([(0,y),(W,y)], fill=(139,92,246,90), width=2)
    d.line([(0,CHAO),(W,CHAO)], fill=(168,85,247,200), width=3)
    for i in range(-8, 9):
        d.line([(480+i*60,CHAO),(480+i*150,H)], fill=(168,85,247,140), width=2)
    return d

def chamas(d, forca=1.0, t=1.3):
    for i in range(26):
        x = 20 + i*37
        alt = (34 + 26*abs(math.sin(t*3+i*1.7))) * forca
        d.polygon([(x-16,H),(x,H-alt),(x+16,H)], fill=(220,38,38,110))
        d.polygon([(x-9,H),(x,H-alt*0.62),(x+9,H)], fill=(249,115,22,140))
    for i in range(22):
        x = (i*173 + int(t*40)) % W; y = H - (i*67 + int(t*55)) % 300
        d.ellipse([x-3,y-3,x+3,y+3], fill=(250,170,40,170))

def sprite(img, personagem, pose, cx, base, altura, flip=False, skin=1):
    p = os.path.join(ASSETS, "sprites", personagem, f"skin{skin}", pose+".png")
    if not os.path.exists(p): return
    sp = Image.open(p).convert("RGBA")
    bbox = sp.getbbox()
    if bbox: sp = sp.crop(bbox)
    larg = int(altura * sp.width / sp.height)
    sp = sp.resize((larg, int(altura)), Image.LANCZOS)
    if flip: sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(sp, (int(cx-larg/2), int(base-altura)))

def caixa(d, r, fundo, borda, raio=12):
    d.rounded_rectangle(r, raio, fill=fundo, outline=borda, width=3)

def barra(d, x0, frac, esquerda):
    y0, y1, larg, incl = 16, 56, 400, 24
    def poly(m=0):
        if esquerda:
            return [(x0-m,y0-m),(x0+larg+m,y0-m),(x0+larg-incl+m,y1+m),(x0-m,y1+m)]
        return [(x0+incl-m,y0-m),(x0+larg+m,y0-m),(x0+larg+m,y1+m),(x0-m,y1+m)]
    d.polygon(poly(4), fill=(38,40,52), outline=(210,216,232), width=3)
    d.polygon(poly(), fill=(74,12,18))
    # recorte simples do preenchimento
    fx = x0 if esquerda else x0 + larg*(1-frac)
    d.rectangle([fx, y0, fx+larg*frac, y1], fill=(52,220,110))
    d.rectangle([fx, y0, fx+larg*frac, y0+8], fill=(150,245,170))
    for i in range(1,10):
        sx = x0 + larg*i/10
        d.rectangle([sx, y0, sx+2, y1], fill=(0,0,0,80))

def hud(img, d, nome1, nome2, f1, f2, timer="47"):
    barra(d, 28, f1, True); barra(d, 532, f2, False)
    caixa(d, [436,8,524,82], (8,6,20,235), (250,204,21), 10)
    contorno(d, timer, 480, 48, 50, (255,255,255), (60,30,0))
    texto(d, nome1, 96, 84, 27, (255,255,255), anchor="lm")
    texto(d, nome2, 864, 84, 27, (255,255,255), anchor="rm")
    for cx, venceu in [(398,True),(426,False),(562,False),(534,False)]:
        d.polygon([(cx,76),(cx+11,88),(cx,100),(cx-11,88)],
                  fill=(250,204,21) if venceu else (20,16,36,90),
                  outline=(255,255,255))

# ---------- 28 VS (Mobile, novo) ----------
img = Image.new("RGBA", (W,H), (5,3,10,255)); d = grade(img); chamas(d, .85)
d.polygon([(0,0),(560,0),(400,H),(0,H)], fill=(88,36,150,120))
d.polygon([(560,0),(W,0),(W,H),(400,H)], fill=(120,20,30,110))
d.line([(560,0),(400,H)], fill=(250,204,21), width=3)
for cx, pers, nome, tit, flip in [(250,"guigo","DARKNESS OF THE MOON","Magia das Trevas",False),
                                  (710,"rodolpho","BATUTA, O BARBUDO","Death Metal Punk",True)]:
    d.ellipse([cx-130,84,cx+130,452], fill=(168,85,247,44))
    d.ellipse([cx-92,440,cx+92,462], fill=(0,0,0,140))
    sprite(img, pers, "idle", cx, 452, 370, flip)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([cx-190,452,cx+190,510], fill=(5,3,16,205))
    texto(d, nome, cx, 474, 23 if len(nome)>18 else 27, (255,255,255))
    texto(d, tit, cx, 498, 16, (216,180,254), bold=False)
contorno(d, "VS", 480, 262, 110, (250,204,21), (90,40,0))
texto(d, "ARCADE - LUTA 1/6", 480, 52, 30, (250,204,21))
texto(d, "USINA DO METAL", 480, 90, 20, (216,180,254), bold=False)
texto(d, "PONTOS 000000", 480, 124, 22, (250,204,21))
texto(d, "toque para pular", 480, 526, 15, (200,180,230), bold=False)
img.convert("RGB").save(os.path.join(BASE,"mobile/renders/28-vs.png"))

# ---------- 29 Vitoria grande ----------
img = Image.open(os.path.join(ASSETS,"cenarios/bar.png")).convert("RGBA").resize((W,H))
img = ImageEnhance.Brightness(img).enhance(0.55)
ov = Image.new("RGBA",(W,H),(0,0,0,0)); od = ImageDraw.Draw(ov)
od.rectangle([0,0,W,H], fill=(0,0,0,110))
od.ellipse([96,120,404,492], fill=(56,189,248,48))
img.alpha_composite(ov); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([140,474,360,498], fill=(0,0,0,150))
sprite(img, "mushi", "vitoria", 250, 488, 323)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "VITÓRIA", 655, 96, 46, (250,204,21))
texto(d, "MUSHI SALES MUSHIMBA", 655, 144, 34, (255,255,255))
texto(d, "Inteligente e talentoso · hoje o drama não me fez desistir, amigo!",
      655, 182, 17, (216,180,254), bold=False)
caixa(d, [430,356,880,420], (109,40,217,255), (250,204,21), 16)
texto(d, "PRÓXIMO OPONENTE ▶", 655, 390, 32, (255,255,255))
caixa(d, [500,432,810,486], (20,10,38,220), (139,92,246), 12)
texto(d, "MENU", 655, 461, 30, (255,255,255))
img.convert("RGB").save(os.path.join(BASE,"mobile/renders/29-vitoria-grande.png"))

# ---------- 30 HUD grande + Usina viva ----------
img = Image.open(os.path.join(ASSETS,"cenarios/bar.png")).convert("RGBA").resize((W,H))
ov = Image.new("RGBA",(W,H),(0,0,0,0)); od = ImageDraw.Draw(ov)
fx = 480 + math.sin(1.2)*330
od.polygon([(fx-26,0),(fx+26,0),(fx+150,CHAO),(fx-60,CHAO)], fill=(255,220,160,20))
od.ellipse([180,18,780,138], fill=(255,90,40,45))
img.alpha_composite(ov); d = ImageDraw.Draw(img, "RGBA")
sprite(img, "guigo", "idle", 300, CHAO, 330)
sprite(img, "rodolpho", "idle", 660, CHAO, 370, flip=True)
d = ImageDraw.Draw(img, "RGBA")
for i in range(13):  # plateia
    px = 300 + i*30; pulo = abs(math.sin(2.0+i*1.35))*7
    d.ellipse([px-13,519-pulo,px+13,545-pulo], fill=(6,3,12,190))
    if i % 3 == 0:
        d.line([(px+10,536-pulo),(px+20,508-pulo*1.6)], fill=(6,3,12,190), width=5)
hud(img, d, "DARKNESS", "BATUTA", .82, .64)
texto(d, "ARCADE 1/6 · 012340 PTS", 96, 112, 17, (250,204,21), anchor="lm")
contorno(d, "3 HITS!", 150, 146, 40, (250,204,21), (120,40,0))
img.convert("RGB").save(os.path.join(BASE,"mobile/renders/30-hud-usina-viva.png"))

# ---------- 3DS 27 Intro (400x240) ----------
img = Image.new("RGBA", (W,H), (5,3,10,255)); d = grade(img); chamas(d, .8)
d.ellipse([408,26,552,196], fill=(8,4,16,150))
for ex in (452,508):
    d.ellipse([ex-16,80,ex+16,112], fill=(255,60,60,80))
    d.ellipse([ex-7,89,ex+7,103], fill=(255,60,60,255))
pers = ["guigo","rodolpho","nuscas","piu","mushi","alex"]
nomes = ["DARKNESS","BATUTA","NUSCAS","PIU","MUSHI","ALEX"]
for i, (px, pers_i) in enumerate(zip([105,252,398,562,708,855], pers)):
    d.ellipse([px-58,462,px+58,478], fill=(0,0,0,130))
    sprite(img, pers_i, "idle", px, 472, 224, flip=px>=480)
    d = ImageDraw.Draw(img, "RGBA")
    texto(d, nomes[i], px, 492, 18, (255,255,255))
contorno(d, "UMA ARENA.", 480, 62, 44, (255,255,255), (60,30,90))
texto(d, "A pula a abertura", 480, 16, 14, (200,180,230), bold=False)
img.resize((400,240)).convert("RGB").save(os.path.join(BASE,"3ds/renders/27-intro.png"))

# ---------- 3DS 28 Menu com pontuacoes (400x240) ----------
img = Image.new("RGBA", (W,H), (5,3,10,255)); d = grade(img); chamas(d, .72)
logo = Image.open(os.path.join(ASSETS,"logo.png")).convert("RGBA")
lh = 130; lw = int(lh*logo.width/logo.height)
img.alpha_composite(logo.resize((lw,lh)), (480-lw//2, 70-lh//2))
d = ImageDraw.Draw(img, "RGBA")
texto(d, "By DarknessMetal7", 480, 146, 17, (216,180,254), bold=False)
itens = [("ARCADE","venca todos + chefao"),("3 CONTRA 3","times estilo KOF"),
         ("VERSUS","escolha o oponente"),("2 JOGADORES","contra um amigo"),
         ("TREINO","aprenda os golpes"),("PONTUACOES","recordes"),
         ("OPCOES","tempo, som e cenario"),("CREDITOS","quem fez o jogo")]
for i,(nome,desc) in enumerate(itens):
    y = 166 + i*40; sel = i == 5
    d.polygon([(262,y),(722,y),(700,y+33),(240,y+33)],
              fill=(88,36,150,235) if sel else (18,10,38,215),
              outline=(250,204,21) if sel else (120,84,190), width=2)
    if sel: texto(d, ">", 292, y+17, 26, (250,204,21))
    texto(d, nome, 322, y+17, 26, (255,255,255), anchor="lm")
    texto(d, desc, 688, y+17, 16, (200,180,230), anchor="rm", bold=False)
texto(d, "D-pad escolhe - A confirma - B sai", 480, 496, 16, (190,170,225), bold=False)
texto(d, "versao 0.8.0", 480, 520, 16, (150,130,185), bold=False)
img.resize((400,240)).convert("RGB").save(os.path.join(BASE,"3ds/renders/28-menu-pontuacoes.png"))

# ---------- 3DS 29 HUD grande (400x240) ----------
img = Image.open(os.path.join(ASSETS,"cenarios/bar.png")).convert("RGBA").resize((W,H))
d = ImageDraw.Draw(img, "RGBA")
for i in range(13):
    px = 300 + i*30; pulo = abs(math.sin(2.0+i*1.35))*7
    d.ellipse([px-13,519-pulo,px+13,545-pulo], fill=(6,3,12,190))
sprite(img, "guigo", "soco", 320, CHAO, 330)
sprite(img, "rodolpho", "hit", 640, CHAO, 370, flip=True)
d = ImageDraw.Draw(img, "RGBA")
hud(img, d, "DARKNESS", "BATUTA", .82, .55)
texto(d, "ARCADE 1/6", 96, 112, 17, (250,204,21), anchor="lm")
texto(d, "PONTOS 012340", 864, 112, 17, (250,204,21), anchor="rm")
img.resize((400,240)).convert("RGB").save(os.path.join(BASE,"3ds/renders/29-hud-grande.png"))
print("renders ok")
