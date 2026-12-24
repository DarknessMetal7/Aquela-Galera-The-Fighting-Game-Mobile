#!/usr/bin/env python3
# Renders v3: opcoes A redesenhada / B original / C simples em zoom,
# elenco e luta com a A aplicada. Render-espelho, nao captura.
import io, os, zipfile, importlib.util
from PIL import Image, ImageDraw, ImageFont
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec=importlib.util.spec_from_file_location("ce",os.path.join(RAIZ,"tools/corrigir_expressoes.py"))
ce=importlib.util.module_from_spec(spec); spec.loader.exec_module(ce)
z=zipfile.ZipFile(os.path.join(RAIZ,"tools/sprites-antes-expressoes.zip"))
def fonte(t):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,t)
    return ImageFont.load_default()
CHARS=[("piu","PIU"),("mushi","MUSHI"),("rodolpho","BATUTA"),("alex","ALEX")]
POSES=[("idle","serio","GUARDA"),("soco","esforco","SOCO"),("hit","dor","APANHANDO")]
def rosto(ch,pose,tipo,opcao):
    nome=f"sprites/{ch}/skin1/{pose}.png"
    if nome in z.namelist():
        orig=Image.open(io.BytesIO(z.read(nome))).convert("RGBA")
    else:
        orig=Image.open(os.path.join(RAIZ,f"app/src/main/assets/sprites/{ch}/skin1/{pose}.png")).convert("RGBA")
    anc=ce.ancora(ch,pose,orig)
    if anc is None:  # pose ja certa (dor cabeca pra tras): mostra atual
        im=Image.open(os.path.join(RAIZ,f"app/src/main/assets/sprites/{ch}/skin1/{pose}.png")).convert("RGBA")
        bb=im.getbbox(); cx,cy=bb[0]+(bb[2]-bb[0])//2,bb[1]+42
        return im.crop((cx-42,cy-52,cx+42,cy+42)).resize((252,282),Image.NEAREST)
    im=ce.corrigir(orig,ch,pose,tipo,anc,opcao)
    x,y,w,h=anc; cx,cy=x+w//2,y+h//2
    return im.crop((cx-42,cy-52,cx+42,cy+42)).resize((252,282),Image.NEAREST)
# 149 opcoes zoom: linhas personagem, colunas A/B/C na guarda
for num,pose,tipo,rot in [(154,"idle","serio","GUARDA"),(155,"soco","esforco","SOCO"),(156,"hit","dor","APANHANDO")]:
    cellw,cellh=270,320
    sheet=Image.new("RGB",(cellw*3,cellh*4+46),(24,20,38)); d=ImageDraw.Draw(sheet)
    d.text((14,10),f"{rot}: A limpa (aplicada) | B original | C simples",fill=(255,220,120),font=fonte(17))
    for r,(ch,nome) in enumerate(CHARS):
        for c,op in enumerate("ABC"):
            crop=rosto(ch,pose,tipo,op)
            if crop is None: continue
            bg=Image.new("RGBA",(cellw,cellh),(58,54,78,255)); bg.alpha_composite(crop,(9,26))
            sheet.paste(bg.convert("RGB"),(c*cellw,46+r*cellh))
            d.text((c*cellw+10,46+r*cellh+5),f"{nome} opcao {op}",fill=(255,255,150),font=fonte(16))
    sheet.save(os.path.join(RAIZ,f"renders/{num}-expressoes-v3-{pose}-zoom.png"))
    print(num)
# 152 elenco aplicado (sprites atuais) + 153 luta
def sprite(ch,pose):
    return Image.open(os.path.join(RAIZ,f"app/src/main/assets/sprites/{ch}/skin1/{pose}.png")).convert("RGBA")
elenco=[("guigo","DARKNESS"),("piu","PIU"),("mushi","MUSHI"),("rodolpho","BATUTA"),("alex","ALEX"),("nuscas","NUSCAS")]
W,H=1200,540; im=Image.new("RGB",(W,H),(26,20,44)); d=ImageDraw.Draw(im)
for i,(ch,nome) in enumerate(elenco):
    sp=sprite(ch,"idle"); sp.thumbnail((185,440))
    x=18+i*196; im.paste(sp,(x+(185-sp.width)//2,H-52-sp.height),sp)
    d.text((x+52,H-40),nome,fill=(255,255,255),font=fonte(17))
d.text((14,10),"ESPELHO - elenco com boca redesenhada limpa (opcao A)",fill=(255,220,120),font=fonte(19))
im.save(os.path.join(RAIZ,"renders/157-elenco-boca-limpa-v3.png"))
W,H=1200,540; im=Image.new("RGB",(W,H),(30,22,52)); d=ImageDraw.Draw(im)
d.rectangle([0,H-90,W,H],fill=(52,38,80))
a=sprite("piu","soco"); a.thumbnail((430,440)); im.paste(a,(120,H-70-a.height),a)
b=sprite("alex","hit"); b=b.transpose(Image.FLIP_LEFT_RIGHT); b.thumbnail((430,440)); im.paste(b,(680,H-70-b.height),b)
d.text((14,10),"ESPELHO - Piu soco (esforco) x Alex apanhando (dor), boca limpa v3",fill=(255,220,120),font=fonte(19))
im.save(os.path.join(RAIZ,"renders/158-luta-boca-limpa-v3.png"))
print("157 158")
