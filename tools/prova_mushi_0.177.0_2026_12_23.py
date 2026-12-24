#!/usr/bin/env python3
"""Prova de host 0.177.0 (sprites, NAO captura do jogo
nem do aparelho, NAO render-espelho): andar pra tras,
impacto na guarda, derrota, especial e tonto do
Mushi. Intermediarios derivados declarados, nao
desenho a mao. Nao mostrar ao Guigo nesta rodada."""
import os

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/mushi/skin1")
SAIDA = os.path.join(os.path.dirname(RAIZ), "docs",
                     "provas-mushi-2026-12-23", "mobile")
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTE_P = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def quadro(nome, W=360, H=440):
    im = Image.open(os.path.join(SKIN, nome + ".png")).convert("RGBA")
    escala = min(W / im.width, H / im.height)
    w, h = max(1, round(im.width * escala)), \
        max(1, round(im.height * escala))
    im = im.resize((w, h), Image.LANCZOS)
    tela = Image.new("RGBA", (W, H), (24, 18, 38, 255))
    tela.alpha_composite(im, ((W - w) // 2, H - h))
    d = ImageDraw.Draw(tela)
    d.line([(0, H - 2), (W, H - 2)], fill=(150, 90, 220), width=3)
    return tela.convert("RGB")


def gif(titulo, antes, depois, arquivo, dur=140):
    f_tit = ImageFont.truetype(FONTE, 20)
    f_rot = ImageFont.truetype(FONTE_P, 16)
    quadros = []
    for i, nome in enumerate(depois):
        img = Image.new("RGB", (720, 520), (14, 10, 24))
        img.paste(quadro(antes[i % len(antes)]), (0, 56))
        img.paste(quadro(nome), (360, 56))
        d = ImageDraw.Draw(img)
        d.text((10, 6), f"{titulo} - PROVA DE HOST/SPRITES "
               "(nao e captura do jogo/aparelho)",
               font=f_rot, fill=(255, 220, 120))
        d.text((10, 28), f"ANTES: {antes[i % len(antes)]}",
               font=f_tit, fill=(255, 255, 255))
        d.text((370, 28), f"DEPOIS: {nome}",
               font=f_tit, fill=(170, 255, 190))
        d.line([(360, 52), (360, 520)], fill=(90, 70, 140), width=2)
        quadros.append(img)
    destino = os.path.join(SAIDA, arquivo)
    quadros[0].save(destino, save_all=True,
                    append_images=quadros[1:], duration=dur, loop=0)
    print(destino)


def folha(titulo, poses, arquivo, cols=6):
    cw, ch = 230, 300
    linhas = (len(poses) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, linhas * ch + 40),
                      (14, 10, 24))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(FONTE_P, 15)
    d.text((10, 10), f"{titulo} - PROVA DE HOST/SPRITES "
           "(nao e captura do jogo/aparelho)",
           font=f, fill=(255, 220, 120))
    for i, p in enumerate(poses):
        im = Image.open(os.path.join(SKIN, p + ".png")).convert("RGBA")
        im.thumbnail((cw - 10, ch - 34))
        x, y = (i % cols) * cw, 40 + (i // cols) * ch
        sheet.paste(im, (x + 5, y + 28), im)
        d.text((x + 8, y + 6), p, font=f, fill=(170, 255, 190))
    destino = os.path.join(SAIDA, arquivo)
    sheet.save(destino)
    print(destino)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    andar_tras = [f"u_m_andartras{i + 1:02d}" for i in range(12)]
    gif("MUSHI ANDAR PRA TRAS (guarda+passo)",
        ["bloquear2"], andar_tras,
        "mushi-andar-tras-0.177.0.gif")
    folha("MUSHI ANDAR PRA TRAS 12 QUADROS", andar_tras,
          "mushi-andar-tras-folha-0.177.0.png")
    folha("MUSHI IMPACTO/DERROTA/ESPECIAL/TONTO (meios novos)",
          ["u_m_imp01", "u_m_imp02", "u_m_impag01",
           "u_m_impag02", "u_m_especial01", "u_m_queda01",
           "u_m_judo01", "u_m_derrota01", "u_m_derrota03",
           "u_m_derrota04", "u_m_tonto01", "u_m_tonto03",
           "u_m_tonto05", "u_m_tonto08", "u_m_idle01",
           "u_m_correr01", "u_m_chute01", "u_m_cair01",
           "u_m_agarra01", "u_m_virar01", "u_m_contra01",
           "u_m_avanco01", "u_m_esquiva01", "u_m_empurrao01"],
          "mushi-meios-folha-0.177.0.png")


if __name__ == "__main__":
    main()
