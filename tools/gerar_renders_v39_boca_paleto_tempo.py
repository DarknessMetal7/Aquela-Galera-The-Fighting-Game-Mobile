#!/usr/bin/env python3
"""Renders-espelho 170-174 (0.30.5): boca original nitida
restaurada (zoom idle/soco, pixel original sem borrao),
Alex de paleto mafia (zoom no torso), Opcoes com Tempo do
round = Infinito, luta com HUD retrato Opcao A + timer
infinito e treino sem contagem (tempo infinito automatico).

Geometria espelhada do MainActivity real (960x540): HUD
igual ao render 168, Opcoes paineis y132+i*54 x170-790.
Sprites reais dos assets, NAO e captura do aparelho. Logo
Opcao A/icone/escala/estilos KOF/garra/Punho Sismico
intactos, sem raposa, sem bola roxa."""
import importlib.util
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

BASE = os.path.join(os.path.dirname(__file__), "..")
SPR = os.path.join(BASE, "app/src/main/assets/sprites")
OUT = os.path.join(BASE, "renders")
W, H = 960, 540
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AMARELO = (250, 204, 21)
VERMELHO = (248, 113, 113)

# Reusa os helpers do HUD do render 168/169 (mesma geometria)
_spec = importlib.util.spec_from_file_location(
    "v38", os.path.join(os.path.dirname(__file__),
                        "gerar_renders_v38_hud_retrato_aplicado.py"))
v38 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v38)


def sprite(nome, skin=1, pose="idle"):
    return Image.open(os.path.join(
        SPR, nome, f"skin{skin}/{pose}.png")).convert("RGBA")


def titulo(d, txt, sub):
    f = ImageFont.truetype(FB, 30)
    d.text((480, 38), txt, font=f, fill=AMARELO, anchor="mm",
           stroke_width=2, stroke_fill="black")
    f2 = ImageFont.truetype(FB, 16)
    d.text((480, 66), sub, font=f2, fill=(230, 220, 255),
           anchor="mm", stroke_width=1, stroke_fill="black")


def lutador_pose(bg, nome, pose, cx, espelhar=False, h=355):
    im = sprite(nome, pose=pose)
    w = round(im.width * h / im.height * v38.LARG[nome])
    im = im.resize((w, h), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    bg.alpha_composite(im, (cx - w // 2, 474 - h))


# 170: zoom nas bocas originais restauradas (idle + soco)
CENTROS_ROSTO = {
    ("piu", "idle"): (162, 72), ("alex", "idle"): (200, 68),
    ("mushi", "idle"): (184, 78), ("rodolpho", "idle"): (189, 72),
    ("piu", "soco"): (160, 68), ("alex", "soco"): (207, 66),
    ("mushi", "soco"): (202, 70), ("rodolpho", "soco"): (182, 68),
}
NOMES = {"piu": "PIU", "alex": "ALEX", "mushi": "MUSHI",
         "rodolpho": "BATUTA"}


def render_170():
    bg = Image.new("RGBA", (W, H), (24, 18, 42, 255))
    d = ImageDraw.Draw(bg, "RGBA")
    titulo(d, "BOCA ORIGINAL NÍTIDA — DE VOLTA",
           "Zoom no pixel original restaurado · sem borrão, "
           "sem remendo, sem overlay")
    f = ImageFont.truetype(FB, 15)
    for r, pose in enumerate(["idle", "soco"]):
        for c, nome in enumerate(["piu", "alex", "mushi",
                                  "rodolpho"]):
            im = sprite(nome, pose=pose)
            cx, cy = CENTROS_ROSTO[(nome, pose)]
            # recorte do rosto ampliado SEM filtro (pixel
            # original, nitidez de verdade)
            corte = im.crop((cx - 58, cy - 46, cx + 58, cy + 46))
            corte = corte.resize((216, 172), Image.NEAREST)
            x, y = c * 240 + 12, 96 + r * 216
            caixa = Image.new("RGBA", (216, 172), (44, 38, 70, 255))
            caixa.alpha_composite(corte)
            bg.alpha_composite(caixa, (x, y))
            d.rectangle([x, y, x + 216, y + 172],
                        outline=(139, 92, 246), width=3)
            rotulo = NOMES[nome] + (" · guarda" if pose == "idle"
                                    else " · soco")
            d.text((x + 108, y + 190), rotulo, font=f,
                   fill="white", anchor="mm")
    v38.rodape(d, "ESPELHO 0.30.5 · boca original restaurada "
                  "(430 sprites) · não é captura do aparelho")
    bg.convert("RGB").save(os.path.join(
        OUT, "170-boca-original-nitida-zoom.png"))


def render_171():
    bg = v38.fundo_luta()
    poses = [("idle", "Guarda"), ("soco", "Soco preciso"),
             ("taunt2", "Aponta dramático")]
    for i, (pose, _) in enumerate(poses):
        lutador_pose(bg, "alex", pose, 140 + i * 230, h=380)
    d = ImageDraw.Draw(bg, "RGBA")
    titulo(d, "ALEX · PALETÓ MÁFIA",
           "Paletó escuro normal · camisa branca · gravata "
           "escura · lapelas firmes")
    # zoom no torso (taunt2: camisa/gravata/lapelas inteiras,
    # pixel sem filtro)
    im = sprite("alex", pose="taunt2")
    corte = im.crop((92, 52, 212, 215)).resize((208, 236),
                                                Image.NEAREST)
    caixa = Image.new("RGBA", (216, 244), (26, 12, 48, 255))
    caixa.alpha_composite(corte, (4, 4))
    bg.alpha_composite(caixa, (726, 238))
    d.rectangle([726, 238, 942, 482], outline=AMARELO, width=4)
    d.rectangle([0, 474, W, 528], fill=(10, 5, 24, 200))
    f2 = ImageFont.truetype(FB, 16)
    for i, (_, rotulo) in enumerate(poses):
        d.text((140 + i * 230, 492), "ALEX", font=f2,
               fill="white", anchor="mm")
        d.text((140 + i * 230, 514), rotulo,
               font=ImageFont.truetype(FN, 13),
               fill=(251, 146, 60), anchor="mm")
    d.text((834, 492), "ALEX", font=f2, fill="white",
           anchor="mm")
    d.text((834, 514), "zoom no torso",
           font=ImageFont.truetype(FN, 13),
           fill=(251, 146, 60), anchor="mm")
    v38.rodape(d, "ESPELHO 0.30.5 · Alex Paletó Máfia nas 5 "
                  "skins · não é captura do aparelho")
    bg.convert("RGB").save(os.path.join(
        OUT, "171-alex-paleto-mafia-zoom.png"))


def render_172():
    # Opcoes espelhadas: paineis x170-790, y132+i*54, alt 46
    bg = Image.new("RGBA", (W, H), (18, 12, 36, 255))
    for yy in range(H):  # degrade roxo noite do menu
        t = yy / H
        cor = (int(28 + 30 * t), int(16 + 8 * t),
               int(54 + 26 * (1 - t)), 255)
        ImageDraw.Draw(bg).line([(0, yy), (W, yy)], fill=cor)
    # lutadores de vitrine nas laterais (menu real)
    lutador_pose(bg, "rodolpho", "idle", 82, h=330)
    lutador_pose(bg, "alex", "idle", 884, espelhar=True, h=330)
    d = ImageDraw.Draw(bg, "RGBA")
    titulo(d, "OPÇÕES", "toque num valor pra trocar")
    opcoes = [("Tempo do round", "Infinito"),
              ("Dificuldade da CPU", "Normal"),
              ("Som", "Ligado"), ("Música", "Ligada"),
              ("Cenário", "Aleatório"),
              ("Hitbox no treino", "Desligada")]
    f = ImageFont.truetype(FB, 24)
    for i, (nome, valor) in enumerate(opcoes):
        y = 132 + i * 54
        pts = [(186, y), (790, y), (774, y + 46), (170, y + 46)]
        d.polygon([(px, py + 4) for px, py in pts],
                  fill=(0, 0, 0, 150))
        d.polygon(pts, fill=(38, 26, 72, 235) if i == 0
                  else (26, 18, 52, 235),
                  outline=AMARELO if i == 0 else (110, 88, 170),
                  width=3 if i == 0 else 2)
        d.text((214, y + 32), nome, font=f, fill="white",
               anchor="ls")
        d.text((690, y + 32), valor, font=f, fill=AMARELO,
               anchor="rs")
        d.text((736, y + 32), "‹ ›", font=f,
               fill=(216, 180, 254), anchor="ms")
    f2 = ImageFont.truetype(FN, 15)
    d.text((480, 470), "30 → 60 → 99 → Infinito · no TREINO "
                       "o tempo é infinito automático",
           font=f2, fill=(220, 205, 245), anchor="mm")
    d.rounded_rectangle([400, 488, 560, 524], 10,
                        fill=(38, 26, 72, 255),
                        outline=(139, 92, 246), width=2)
    d.text((480, 512), "VOLTAR", font=ImageFont.truetype(FB, 18),
           fill="white", anchor="ms")
    v38.rodape(d, "ESPELHO 0.30.5 · Opções com Tempo do round "
                  "= Infinito · não é captura")
    bg.convert("RGB").save(os.path.join(
        OUT, "172-opcoes-tempo-infinito.png"))


def hud(bg, d, esq, dir_, nome_esq, nome_dir, frac_esq,
        frac_dir, secundaria_esq=None):
    v38.barra_vida(d, True, frac_esq)
    v38.barra_vida(d, False, frac_dir)
    v38.timer_e_pausa(d, "∞")  # tempo infinito, sem contagem
    bg.alpha_composite(v38.retrato(esq, 80), (24, 62))
    bg.alpha_composite(v38.retrato(dir_, 80, espelhar=True),
                       (856, 62))
    v38.moldura(d, 24, 62, 80, AMARELO)
    v38.moldura(d, 856, 62, 80, VERMELHO)
    v38.nome_hud(d, nome_esq, 114, "ls")
    v38.nome_hud(d, nome_dir, 846, "rs")
    if secundaria_esq:
        v38.secundaria(d, secundaria_esq, 114, "ls", AMARELO,
                       tam=17)


def render_173():
    bg = v38.fundo_luta()
    lutador_pose(bg, "guigo", "idle", 300)
    lutador_pose(bg, "alex", "idle", 660, espelhar=True)
    d = ImageDraw.Draw(bg, "RGBA")
    hud(bg, d, "guigo", "alex", "DARKNESS", "ALEX", 0.85, 0.92,
        secundaria_esq="ARCADE 1/4 · 000000 PTS")
    f = ImageFont.truetype(FB, 17)
    d.text((480, 96), "1 VS 1 SOLO · LUTA 1", font=f,
           fill=AMARELO, anchor="ms", stroke_width=2,
           stroke_fill="black")
    v38.barra_energia(d, True, 0.55, "ENERGIA  x1")
    v38.barra_energia(d, False, 0.30, "ENERGIA  x0")
    v38.rodape(d, "ESPELHO 0.30.5 · HUD retrato Opção A + "
                  "timer infinito · não é captura")
    bg.convert("RGB").save(os.path.join(
        OUT, "173-luta-hud-a-timer-infinito.png"))


def render_174():
    cen = Image.open(os.path.join(
        BASE, "app/src/main/assets/cenarios/treino.png")) \
        .convert("RGBA").resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(cen).enhance(0.8)
    faixa = Image.new("RGBA", (W, 128), (0, 0, 0, 0))
    fd = ImageDraw.Draw(faixa)
    for yy in range(128):
        fd.line([(0, yy), (W, yy)],
                fill=(4, 2, 12, int(150 * (1 - yy / 150))))
    bg.alpha_composite(faixa, (0, 0))
    lutador_pose(bg, "piu", "idle", 300)
    lutador_pose(bg, "mushi", "idle", 660, espelhar=True)
    d = ImageDraw.Draw(bg, "RGBA")
    hud(bg, d, "piu", "mushi", "PIU", "MUSHI", 1.0, 1.0)
    f = ImageFont.truetype(FB, 20)
    d.text((480, 176), "TREINO · tempo infinito automático",
           font=f, fill=AMARELO, anchor="mm", stroke_width=2,
           stroke_fill="black")
    f2 = ImageFont.truetype(FN, 15)
    d.text((480, 202), "sem contagem regressiva · treine "
                       "sem parar", font=f2,
           fill=(230, 220, 255), anchor="mm", stroke_width=1,
           stroke_fill="black")
    v38.barra_energia(d, True, 0.80, "ENERGIA  x2")
    v38.barra_energia(d, False, 0.80, "ENERGIA  x2")
    v38.rodape(d, "ESPELHO 0.30.5 · treino sem contagem "
                  "(infinito automático) · não é captura")
    bg.convert("RGB").save(os.path.join(
        OUT, "174-treino-sem-contagem.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    render_170()
    render_171()
    render_172()
    render_173()
    render_174()
    print("170-174 gerados")
