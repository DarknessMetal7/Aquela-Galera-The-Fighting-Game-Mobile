#!/usr/bin/env python3
"""Provas rotuladas 0.172.0 (sprites, NAO captura do jogo
nem do aparelho): andar pra tras, impacto na guarda,
derrota e especial do Darkness + folha de contato.
Intermediarios derivados declarados, nao desenho a mao.
"""
import os

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")
SAIDA = os.path.join(RAIZ, "tools/provas-0.172.0")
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


def gif(titulo, antes, depois, arquivo, dur=110):
    f_tit = ImageFont.truetype(FONTE, 20)
    f_rot = ImageFont.truetype(FONTE_P, 16)
    quadros = []
    for i, nome in enumerate(depois):
        img = Image.new("RGB", (720, 520), (14, 10, 24))
        img.paste(quadro(antes[i % len(antes)]), (0, 56))
        img.paste(quadro(nome), (360, 56))
        d = ImageDraw.Draw(img)
        d.text((10, 6), f"{titulo} - PROVA DE SPRITES "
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


def main():
    os.makedirs(SAIDA, exist_ok=True)
    andar_tras = [f"u_andartras{i + 1:02d}" for i in range(18)]
    gif("DARKNESS ANDAR PRA TRAS (guarda+passo)",
        ["bloquear2", "d_bloquear25", "bloquear",
         "bloquear3", "bloquear2", "d_bloquear55"],
        andar_tras, "darkness-andartras-antes-depois.gif")
    gif("DARKNESS IMPACTO NA GUARDA",
        ["bloquear2"] * 13,
        ["bloquear", "u_imp01", "d_bloquear45", "d_bloquear15",
         "u_imp02", "bloquear3", "m_bloquear_bloquear3",
         "d_bloquear35", "u_imp03", "bloquear2",
         "m_bloquear2_bloquear", "d_bloquear25", "d_bloquear55"],
        "darkness-impacto-guarda.gif")
    gif("DARKNESS DERROTA (K.O. assentando)",
        ["cair"] * 13,
        ["hit4", "d_hit45", "cair3", "u_derrota01", "cair2",
         "u_derrota02", "cair4", "u_derrota03", "cair",
         "u_derrota05", "u_derrota07", "u_derrota11", "cair"],
        "darkness-derrota.gif")
    gif("DARKNESS ESPECIAL (descruzando)",
        ["idle", "idle2", "idle3", "d_guarda2", "d_garra"],
        ["idle", "m_idle_d_cruzado2", "d_cruzado2",
         "d_cruzado25", "d_guarda15", "d_guarda2", "d_guarda25",
         "d_guarda35", "d_garra", "d_garra15", "d_guarda2"],
        "darkness-especial.gif")
    # folha de contato dos u_* principais
    nomes = andar_tras[:6] + ["u_imp01", "u_imp03", "u_impag01",
                              "u_agachar_emenda", "u_levantar02",
                              "u_cair_meio", "u_derrota03",
                              "u_vitoria03", "u_max02"]
    cols, cw, ch = 5, 300, 400
    rows = (len(nomes) + cols - 1) // cols
    img = Image.new("RGB", (cols * cw, rows * ch + 44), (14, 10, 24))
    d = ImageDraw.Draw(img)
    d.text((10, 8), "DARKNESS 0.172.0 derivados u_* - folha de "
           "sprites (prova, nao e captura)",
           font=ImageFont.truetype(FONTE, 22), fill=(255, 220, 120))
    for i, nome in enumerate(nomes):
        x, y = (i % cols) * cw, 44 + (i // cols) * ch
        img.paste(quadro(nome, W=cw, H=ch - 30), (x, y))
        d.text((x + 8, y + ch - 26), nome,
               font=ImageFont.truetype(FONTE_P, 18),
               fill=(170, 255, 190))
    destino = os.path.join(SAIDA, "darkness-0.172.0-folha-u.png")
    img.save(destino, optimize=True)
    print(destino)


if __name__ == "__main__":
    main()
