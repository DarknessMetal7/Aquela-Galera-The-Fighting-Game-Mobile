#!/usr/bin/env python3
"""Renders reais dos sprites fieis 0.14.0 (sprites de assets, sem
mockup gerado): 31 poses skin1, 32 luta Mushi x Alex, 33 elenco.
Rotulo honesto: render com os sprites do jogo, nao captura do aparelho."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SPR = os.path.join(BASE, "app", "src", "main", "assets", "sprites")
REN = os.path.join(BASE, "renders")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHARS = [("guigo", "DARKNESS"), ("rodolpho", "BATUTA"), ("nuscas", "NUSCAS"),
         ("piu", "PIU"), ("mushi", "MUSHI"), ("alex", "ALEX")]
POSES = ["idle", "andar", "correr", "pular", "soco", "chute", "especial",
         "hit", "bloquear", "agachar", "cair", "levantar", "taunt", "vitoria"]


def fonte(t):
    return ImageFont.truetype(FB, t)


def sprite(ch, pose, altura, virado=False, skin=1):
    im = Image.open(os.path.join(SPR, ch, f"skin{skin}", pose + ".png")).convert("RGBA")
    im = im.resize((max(1, int(im.width * altura / im.height)), altura), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if virado else im


def poses_sheet():
    W, H = 1680, 1860
    img = Image.new("RGB", (W, H), (26, 10, 48))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 18, W - 30, 96], 18, outline=(250, 204, 21), width=3)
    d.text((W // 2, 48), "SPRITES FIÉIS AOS AMIGOS (0.14.0)", font=fonte(34),
           fill=(250, 204, 21), anchor="mm")
    d.text((W // 2, 80), " · ".join(POSES), font=fonte(17), fill=(220, 200, 255), anchor="mm")
    tw, th = W // 7, (H - 110) // 6
    for ci, (ch, nome) in enumerate(CHARS):
        for pi, pose in enumerate(POSES):
            x, y = (pi % 7) * tw, 110 + (ci * 2 + pi // 7) * (th // 2)
            im = sprite(ch, pose, th // 2 - 16)
            if im.width > tw - 8:
                im = im.resize((tw - 8, int(im.height * (tw - 8) / im.width)), Image.LANCZOS)
            img.paste(im, (x + (tw - im.width) // 2, y + (th // 2 - im.height)), im)
        d.text((8, 112 + ci * th), nome, font=fonte(15), fill=(250, 204, 21))
    img.save(os.path.join(REN, "31-sprites-fieis.png"))


def luta():
    W, H, CHAO = 960, 540, 468
    bg = Image.open(os.path.join(BASE, "app", "src", "main", "assets",
                                 "cenarios", "bar.png")).convert("RGB")
    bg = bg.resize((W, H)).filter(ImageFilter.GaussianBlur(3))
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    img = bg.copy()
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([120, CHAO - 14, 420, CHAO + 16], fill=(0, 0, 0, 120))
    d.ellipse([540, CHAO - 14, 840, CHAO + 16], fill=(0, 0, 0, 120))
    mushi = sprite("mushi", "idle", 330)
    alex = sprite("alex", "idle", 343, virado=True)
    img.paste(mushi, (270 - mushi.width // 2, CHAO - mushi.height), mushi)
    img.paste(alex, (690 - alex.width // 2, CHAO - alex.height), alex)
    # HUD arcade simples
    for x0, nome, flip in [(24, "MUSHI DANIEL SALES", False), (W - 404, "ALEX FREIRE", True)]:
        d.rounded_rectangle([x0, 18, x0 + 380, 46], 6, fill=(20, 20, 30), outline=(250, 204, 21), width=2)
        d.rectangle([x0 + 4, 22, x0 + 376, 42], fill=(250, 204, 21))
        d.text((x0 + (376 if flip else 4), 58), nome, font=fonte(20),
               fill=(255, 255, 255), anchor="rm" if flip else "lm")
    d.ellipse([W // 2 - 34, 10, W // 2 + 34, 78], fill=(20, 10, 30), outline=(250, 204, 21), width=3)
    d.text((W // 2, 44), "99", font=fonte(34), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, H - 22), "USINA DO METAL · render com sprites reais do jogo (0.14.0)",
           font=fonte(15), fill=(230, 220, 255), anchor="mm")
    img.save(os.path.join(REN, "32-luta-mushi-alex-fieis.png"))


def elenco():
    W, H = 1440, 560
    img = Image.new("RGB", (W, H), (22, 8, 42))
    d = ImageDraw.Draw(img)
    d.text((W // 2, 44), "AQUELA GALERA — ELENCO FIEL (0.14.0)", font=fonte(36),
           fill=(250, 204, 21), anchor="mm")
    nomes = ["DARKNESS\nOf The Moon", "BATUTA\nO Barbudo", "NUSCAS\nSamambaia",
             "PIU\nPói Pangua", "MUSHI\nDaniel Sales", "ALEX\nFreire"]
    for i, ((ch, _), nome) in enumerate(zip(CHARS, nomes)):
        x = 120 + i * 240
        d.ellipse([x - 85, H - 92, x + 85, H - 58], fill=(0, 0, 0, 140))
        im = sprite(ch, "idle", 380)
        img.paste(im, (x - im.width // 2, H - 78 - im.height), im)
        d.multiline_text((x, H - 48), nome, font=fonte(19), fill=(255, 255, 255),
                         anchor="mm", align="center")
    img.save(os.path.join(REN, "33-elenco-fiel.png"))


if __name__ == "__main__":
    poses_sheet(); luta(); elenco()
    print("renders 31/32/33 ok")
