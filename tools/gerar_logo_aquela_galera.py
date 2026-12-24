#!/usr/bin/env python3
"""Logo novo Aquela Galera The Fighting Game (0.15.0), desenhado
por codigo com a fonte gotica do projeto (UnifrakturCook-Bold,
a mesma dos banners By DarknessMetal7): letras com gradiente de
chama roxo->laranja->amarelo, contorno escuro, lavaredas atras e
subtitulo THE FIGHTING GAME espacado. Sem gerar imagem por IA e
sem asset de terceiros. Gera app/src/main/assets/logo.png
(transparente) e os icones do launcher (monograma AG em chamas).
O logo antigo (nome anterior) fica em tools/logo-nome-antigo.png.
Pacote e repositorios nao mudam."""
import math, os, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GOTICA = os.path.expanduser("~/workspace/fonts/UnifrakturCook-Bold.ttf")
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def gradiente(w, h, cores):
    """Gradiente vertical pelas cores (topo -> base)."""
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        u = y / max(1, h - 1) * (len(cores) - 1)
        i = min(len(cores) - 2, int(u))
        f = u - i
        px[0, y] = tuple(int(cores[i][k] + (cores[i + 1][k] - cores[i][k]) * f)
                         for k in range(3))
    return img.resize((w, h))


def texto_chama(img, centro, texto, fonte, espacamento=0):
    """Texto com preenchimento em gradiente de chama + contorno."""
    d = ImageDraw.Draw(img)
    larguras = []
    for ch in texto:
        bb = d.textbbox((0, 0), ch, font=fonte)
        larguras.append(bb[2] - bb[0])
    total = sum(larguras) + espacamento * (len(texto) - 1)
    asc, desc = fonte.getmetrics()
    altura = asc + desc
    mascara = Image.new("L", (total + 40, altura + 40), 0)
    md = ImageDraw.Draw(mascara)
    x = 20
    for ch, lw in zip(texto, larguras):
        md.text((x, 20), ch, font=fonte, fill=255)
        x += lw + espacamento
    grad = gradiente(mascara.width, mascara.height,
                     [(216, 180, 254), (168, 85, 247), (220, 38, 38),
                      (249, 115, 22), (250, 204, 21)])
    # Contorno escuro grosso: mascara dilatada atras
    contorno = mascara.filter(ImageFilter.MaxFilter(15))
    preto = Image.new("RGBA", mascara.size, (10, 4, 18, 255))
    pos = (centro[0] - mascara.width // 2, centro[1] - mascara.height // 2)
    img.paste(preto, pos, contorno)
    # Brilho roxo suave atras das letras
    brilho = Image.new("RGBA", mascara.size, (168, 85, 247, 120))
    img.paste(brilho, pos, mascara.filter(ImageFilter.GaussianBlur(9)))
    img.paste(grad, pos, mascara)
    return total, altura


def lavaredas(img, cx, cy, rx, ry, n=34):
    """Linguas de fogo ao redor do logo (deterministico)."""
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(n):
        ang = i * 2 * math.pi / n
        onda = 0.5 + 0.5 * math.sin(i * 2.7)
        comp = 46 + 58 * onda
        bx, by = cx + math.cos(ang) * rx, cy + math.sin(ang) * ry
        px = bx + math.cos(ang) * comp + math.sin(i * 1.9) * 14
        py = by + math.sin(ang) * comp - comp * 0.55
        tx, ty = -math.sin(ang) * 17, math.cos(ang) * 17
        d.polygon([(bx - tx, by - ty), (px, py), (bx + tx, by + ty)],
                  fill=(220, 38, 38, 120))
        d.polygon([(bx - tx * 0.55, by - ty * 0.55),
                   (bx + (px - bx) * 0.62, by + (py - by) * 0.62),
                   (bx + tx * 0.55, by + ty * 0.55)],
                  fill=(249, 115, 22, 150))
    for i in range(26):  # brasas
        ang = i * 2.4
        r = 0.75 + (i % 5) * 0.09
        x = cx + math.cos(ang) * rx * r
        y = cy + math.sin(ang) * ry * r - (i % 4) * 16
        cor = (250, 204, 21, 210) if i % 4 == 0 else (249, 115, 22, 190)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=cor)


def gerar_logo():
    W, H = 1180, 820
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lavaredas(img, W // 2, H // 2 - 10, 470, 300)
    texto_chama(img, (W // 2, 235), "Aquela", ImageFont.truetype(GOTICA, 235))
    texto_chama(img, (W // 2, 475), "Galera", ImageFont.truetype(GOTICA, 300))
    # Filetes + subtitulo espacado
    d = ImageDraw.Draw(img, "RGBA")
    fonte_sub = ImageFont.truetype(SANS, 54)
    larg, _ = texto_chama(img, (W // 2, 700), "THE FIGHTING GAME",
                          fonte_sub, espacamento=10)
    y = 700
    for x0, x1 in [(60, W // 2 - larg // 2 - 36),
                   (W // 2 + larg // 2 + 36, W - 60)]:
        d.rectangle([x0, y - 3, x1, y + 3], fill=(250, 204, 21, 230))
        d.polygon([(x0 if x0 == 60 else x1, y - 11),
                   (x0 + 14 if x0 == 60 else x1 - 14, y),
                   (x0 if x0 == 60 else x1, y + 11)],
                  fill=(249, 115, 22, 255))
    destino = os.path.join(BASE, "app/src/main/assets/logo.png")
    antigo = os.path.join(BASE, "tools/logo-nome-antigo.png")
    if os.path.exists(destino) and not os.path.exists(antigo):
        shutil.copy(destino, antigo)
    img.quantize(colors=256, method=Image.FASTOCTREE).save(destino, optimize=True)
    print("logo:", destino, img.size, os.path.getsize(destino), "bytes")


def gerar_icones():
    tam = 512
    img = Image.new("RGBA", (tam, tam), (8, 4, 18, 255))
    d = ImageDraw.Draw(img, "RGBA")
    # Fundo radial roxo escuro + chamas na base
    for r in range(300, 0, -12):
        alfa = int(70 * (1 - r / 300))
        d.ellipse([tam//2 - r, tam//2 - r, tam//2 + r, tam//2 + r],
                  fill=(109, 40, 217, alfa))
    lavaredas(img, tam // 2, tam // 2 + 30, 205, 185, n=26)
    texto_chama(img, (tam // 2, tam // 2 - 18), "AG",
                ImageFont.truetype(GOTICA, 300))
    texto_chama(img, (tam // 2, tam - 58), "AQUELA GALERA",
                ImageFont.truetype(SANS, 40), espacamento=3)
    for dens, t in {"mdpi": 48, "hdpi": 72, "xhdpi": 96,
                    "xxhdpi": 144, "xxxhdpi": 192}.items():
        pasta = os.path.join(BASE, f"app/src/main/res/mipmap-{dens}")
        os.makedirs(pasta, exist_ok=True)
        img.resize((t, t), Image.LANCZOS).convert("RGB").save(
            os.path.join(pasta, "ic_launcher.png"), optimize=True)
        redondo = img.resize((t, t), Image.LANCZOS)
        mascara = Image.new("L", (t, t), 0)
        ImageDraw.Draw(mascara).ellipse([0, 0, t, t], fill=255)
        redondo.putalpha(mascara)
        redondo.save(os.path.join(pasta, "ic_launcher_round.png"),
                     optimize=True)
        print("icone", dens, t)


if __name__ == "__main__":
    gerar_logo(); gerar_icones()
