#!/usr/bin/env python3
"""Renders-espelho do PRIMEIRO GOLPE (Mobile 0.71.0 /
3DS 0.64.0 / R36S v1.45.0): 329-331, 257-259, 205-207.

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
ultima leva 18:04, proxima 21:04; quem mostra e o agente
principal). Espelho com sprites aprovados (poses
existentes, sem arte nova, sem raposa, rosto limpo).
Nao e captura de aparelho."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

WS = pathlib.Path.home() / 'workspace'
SPR = WS / 'jogo-luta-3ds/mobile/app/src/main/assets/sprites'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BRANCO=(245,240,255); AMARELO=(250,204,21); ROXO=(168,85,247)
VERMELHO=(248,113,113); VERDE=(74,222,128); AZUL=(56,189,248)

def fonte(s,b=True): return ImageFont.truetype(F if b else F2,s)
def sprite(pers,pose,altura,esp=False):
    im=Image.open(SPR/pers/'skin1'/f'{pose}.png').convert('RGBA')
    w=max(1,int(altura*im.width/im.height))
    im=im.resize((w,altura),Image.LANCZOS)
    return ImageOps.mirror(im) if esp else im
def por(im,spr,cx,chao):
    im.alpha_composite(spr,(int(cx-spr.width/2),int(chao-spr.height)))
def base(W,H,titulo,sub,plat):
    im=Image.new('RGBA',(W,H),(22,16,36,255)); d=ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0,y),(W,y)],fill=(22+y//40,16,36+y//30,255))
    d.rectangle([0,H-90,W,H],fill=(30,20,52,255))  # chao
    d.line([(0,H-90),(W,H-90)],fill=ROXO,width=3)
    d.text((30,20),titulo,font=fonte(max(20,W//36)),fill=BRANCO)
    d.text((30,20+W//30),sub,font=fonte(max(14,W//58),False),
           fill=(200,190,230))
    d.text((30,H-34),'ESPELHO (não é captura) · GUARDADO '
           'pra leva das 21:04 · '+plat,
           font=fonte(max(13,W//66)),fill=AMARELO)
    return im,d
def aviso(d,W,y,texto,cor,tam):
    d.text((W//2+3,y+3),texto,font=fonte(tam),fill=(60,30,0),
           anchor='ma')
    d.text((W//2,y),texto,font=fonte(tam),fill=cor,anchor='ma')
def barra(d,x,y,w,frac,cor):
    d.rectangle([x,y,x+w,y+16],fill=(40,30,60,255),outline=BRANCO,width=2)
    d.rectangle([x+2,y+2,x+2+int((w-4)*frac),y+14],fill=cor)

def cena(W,H,plat,nome,modo):
    chao=H-90; alt=int(H*0.58)
    if modo==1:
        im,d=base(W,H,'PRIMEIRO GOLPE!','primeiro acerto limpo '
                  'do round abre com aviso, sino e +300',plat)
        por(im,sprite('guigo','soco2',alt),W*0.38,chao)
        por(im,sprite('alex','hit',alt,True),W*0.62,chao)
        aviso(d,W,int(H*0.24),'PRIMEIRO GOLPE!',AMARELO,W//22)
        d.text((W//2,int(H*0.24)+W//20),'+300 PONTOS',
               font=fonte(W//40),fill=VERDE,anchor='ma')
        barra(d,40,int(H*0.16),W//3,1.0,VERDE)
        barra(d,W-40-W//3,int(H*0.16),W//3,0.92,VERDE)
    elif modo==2:
        im,d=base(W,H,'DEFENDIDO NÃO ABRE','chip/defesa/escudo/'
                  'armadura não contam — só acerto limpo',plat)
        por(im,sprite('guigo','chute2',alt),W*0.36,chao)
        por(im,sprite('rodolpho','bloquear',alt,True),W*0.64,chao)
        aviso(d,W,int(H*0.24),'DEFENDEU: SEM PRIMEIRO GOLPE',
              AZUL,W//30)
        d.text((W//2,int(H*0.24)+W//22),'o próximo acerto limpo '
               'ainda abre o round',font=fonte(W//44,False),
               fill=BRANCO,anchor='ma')
        barra(d,40,int(H*0.16),W//3,1.0,VERDE)
        barra(d,W-40-W//3,int(H*0.16),W//3,0.99,VERDE)
    else:
        im,d=base(W,H,'ABRA O ROUND ATACANDO','vale dos dois '
                  'lados · agarrão conta · reseta a cada round',plat)
        por(im,sprite('mushi','idle',alt),W*0.30,chao)
        por(im,sprite('piu','idle',alt,True),W*0.70,chao)
        aviso(d,W,int(H*0.22),'PRIMEIRO GOLPE!',AMARELO,W//24)
        aviso(d,W,int(H*0.22)+W//18,'CONTRA-ATAQUE!',VERMELHO,W//30)
        d.text((W//2,int(H*0.22)+W//10),'os dois avisos podem '
               'sair juntos — dano de sempre, sem buff',
               font=fonte(W//46,False),fill=BRANCO,anchor='ma')
    im.convert('RGB').save(nome); print(nome)

M=WS/'jogo-luta-3ds/mobile/renders'
D=WS/'jogo-luta-3ds/3ds/renders'
R=WS/'r36s-ports/aquela-galera/renders'
cena(1280,720,'Mobile 0.71.0',M/'329-primeiro-golpe-aviso.png',1)
cena(1280,720,'Mobile 0.71.0',M/'330-primeiro-golpe-defendido-nao-abre.png',2)
cena(1280,720,'Mobile 0.71.0',M/'331-primeiro-golpe-com-contra-ataque.png',3)
cena(960,540,'3DS 0.64.0',D/'257-primeiro-golpe-aviso.png',1)
cena(960,540,'3DS 0.64.0',D/'258-primeiro-golpe-defendido-nao-abre.png',2)
cena(960,540,'3DS 0.64.0',D/'259-primeiro-golpe-com-contra-ataque.png',3)
cena(640,480,'R36S v1.45.0',R/'205-primeiro-golpe-aviso.png',1)
cena(640,480,'R36S v1.45.0',R/'206-primeiro-golpe-defendido-nao-abre.png',2)
cena(720,720,'R36S v1.45.0 letterbox',R/'207-primeiro-golpe-letterbox-720.png',3)
