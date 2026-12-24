#!/usr/bin/env python3
"""Renders 68-70 + video 0.21.0 Mobile (espelho do motor com
sprites reais e as constantes novas do MainActivity: lutador
348px, chao 474, cenario escurecido/dessaturado/desfocado com
veu de palco, sombra suave + reflexo com fade, estrela de
impacto, paleta 20 degraus, contorno fino, HUD KOF).
NAO e captura do aparelho. Video so com --video, depois de
conferir os renders."""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SPR = os.path.join(RAIZ, "mobile/app/src/main/assets/sprites")
CEN = os.path.join(RAIZ, "mobile/app/src/main/assets/cenarios")
REND = os.path.join(RAIZ, "mobile/renders")
OPC = os.path.join(RAIZ, "opcoes")
VW, VH, CHAO, ALT = 960, 540, 474, 348
ESC = {"guigo": 1.02, "rodolpho": 1.12, "nuscas": 1.0,
       "piu": 0.88, "mushi": 1.06, "alex": 1.04}
FATOR = {"soco": .92, "soco2": .92, "hit": .94, "hit2": .94,
         "chute": .96, "chute2": .96, "andar": .99, "andar2": .99,
         "andar3": .99, "correr": .94, "correr2": .94,
         "correr3": .94, "agachar": .72, "agachar2": .80,
         "pular": .82, "pular2": .82, "cair": .34, "cair2": .55}


def fonte(tam):
    for c in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(c):
            return ImageFont.truetype(c, tam)
    return ImageFont.load_default()


def tratar(im):
    """Espelho tratarPixelArt 0.21: contraste/saturacao, alfa
    duro, paleta 20 degraus/canal."""
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.08)
    rgb = ImageEnhance.Color(rgb).enhance(1.15)
    rgb = rgb.point(lambda v: round(v * 19 / 255) * 255 // 19)
    a = im.getchannel("A").point(lambda v: 255 if v >= 96 else 0)
    out = rgb.convert("RGBA"); out.putalpha(a)
    return out


_SPR_CACHE = {}


def sprite(lut, pose, altura=None, flip=False, skin=1):
    chave = (lut, pose, altura, flip, skin)
    if chave in _SPR_CACHE:
        return _SPR_CACHE[chave].copy()
    im = Image.open(os.path.join(SPR, lut, f"skin{skin}",
                                 pose + ".png")).convert("RGBA")
    im = tratar(im)
    h = altura or round(ALT * ESC[lut] * FATOR.get(pose, 1.0))
    w = max(8, round(im.width * h / im.height))
    im = im.resize((w, h), Image.LANCZOS)
    im = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    _SPR_CACHE[chave] = im
    return im.copy()


_FUNDO_CACHE = {}


def fundo(cenario="bar"):
    if cenario in _FUNDO_CACHE:
        return _FUNDO_CACHE[cenario].copy()
    """Espelho obterCenario+desenharCenario 0.21."""
    im = Image.open(os.path.join(CEN, cenario + ".png")).convert("RGB")
    pequeno = im.resize((im.width // 6, im.height // 6), Image.BILINEAR)
    im = pequeno.resize(im.size, Image.BILINEAR)
    im = ImageEnhance.Color(im).enhance(0.50)
    r, g, b = im.split()
    im = Image.merge("RGB", (r.point(lambda v: int(v * .64)),
                             g.point(lambda v: int(v * .64)),
                             b.point(lambda v: min(255, int(v * .74) + 8))))
    im = im.resize((VW + 116, VH + 65), Image.BILINEAR).crop(
        (58, 38, 58 + VW, 38 + VH)).convert("RGBA")
    # veu de palco radial + vinheta + faixa HUD
    veu = Image.new("L", (VW, VH), 0)
    d = ImageDraw.Draw(veu)
    for raio in range(470, 0, -10):
        alfa = int(18 + 78 * (1 - raio / 470))
        d.ellipse([480 - raio, 300 - raio * .72, 480 + raio,
                   300 + raio * .72], fill=alfa)
    veu = veu.filter(ImageFilter.GaussianBlur(30))
    escuro = Image.new("RGBA", (VW, VH), (5, 3, 14, 255))
    escuro.putalpha(veu); im.alpha_composite(escuro)
    faixa = Image.new("RGBA", (VW, 128), (4, 2, 12, 0))
    fd = ImageDraw.Draw(faixa)
    for y in range(128):
        fd.line([(0, y), (VW, y)], fill=(4, 2, 12, int(150 * (1 - y / 128))))
    im.alpha_composite(faixa, (0, 0))
    # brilho de piso abaixo do chao
    piso = Image.new("RGBA", (VW, VH - CHAO), (0, 0, 0, 0))
    pd = ImageDraw.Draw(piso)
    for y in range(VH - CHAO):
        k = y / (VH - CHAO)
        pd.line([(0, y), (VW, y)],
                fill=(255, 240, 210, int(34 * (1 - k))) if k < .3
                else (0, 0, 0, int(90 * k)))
    im.alpha_composite(piso, (0, CHAO))
    _FUNDO_CACHE[cenario] = im
    return im.copy()


def sombra_reflexo(base, im, cx, base_y, forca=1.0):
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada, "RGBA")
    larg = 84 * forca
    for esc, alfa in [(1.0, 104), (0.62, 58), (0.38, 148)]:
        d.ellipse([cx - larg * esc, base_y - 9, cx + larg * esc,
                   base_y + 11], fill=(0, 0, 0, alfa))
    base.alpha_composite(camada.filter(ImageFilter.GaussianBlur(4)))
    # reflexo espelhado achatado com fade (0.21)
    ref_h = max(4, int(im.height * 0.42))
    ref = im.transpose(Image.FLIP_TOP_BOTTOM).resize(
        (im.width, ref_h), Image.BILINEAR)
    a = ref.getchannel("A").point(lambda v: int(v * 0.24 * forca))
    fade = Image.linear_gradient("L").resize((1, ref_h))
    fade = fade.point(lambda v: 255 - v)
    a = Image.composite(a, Image.new("L", a.size, 0),
                        fade.resize(a.size))
    ref.putalpha(a)
    base.alpha_composite(ref, (round(cx - im.width / 2), round(base_y)))


def colar(base, im, cx, base_y, contorno=True):
    x, y = round(cx - im.width / 2), round(base_y - im.height)
    if contorno:
        sil = Image.new("RGBA", im.size, (8, 4, 18, 235))
        sil.putalpha(im.getchannel("A").point(lambda v: int(v * .92)))
        for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2),
                       (-2, -2), (2, -2), (-2, 2), (2, 2)]:
            base.alpha_composite(sil, (x + ox, y + oy))
    base.alpha_composite(im, (x, y))


def lutador(base, lut, pose, cx, base_y=CHAO, flip=False, dx=0):
    im = sprite(lut, pose, flip=flip)
    sombra_reflexo(base, im, cx + dx, base_y, ESC[lut])
    colar(base, im, cx + dx, base_y)
    return im


def estrela(base, x, y, dir=1, forca=1.0, cor=(250, 204, 21)):
    d = ImageDraw.Draw(base, "RGBA")
    raio = 30 * forca * 1.7
    for i in range(9):
        ang = (i - 4) * 0.21
        comp = raio * (1.25 if i % 2 == 0 else 0.8)
        d.line([(x, y), (x + dir * math.cos(ang) * comp,
                         y + math.sin(ang) * comp)],
               fill=cor + (235,), width=9 if i == 4 else 7)
    d.ellipse([x - raio * .34, y - raio * .34, x + raio * .34,
               y + raio * .34], fill=(255, 255, 255, 245))
    d.ellipse([x - raio * .2, y - raio * .2, x + raio * .2,
               y + raio * .2], fill=cor + (220,))
    # arcos quebrados do anel (sem virar alvo perfeito)
    for ini in (200, 320):
        d.arc([x - 58, y - 58, x + 58, y + 58], ini, ini + 70,
              fill=cor + (150,), width=5)


def hud(base, nome1, nome2, vida1=.82, vida2=.57, timer="87",
        energia1=.72, energia2=.41):
    d = ImageDraw.Draw(base, "RGBA")

    def barra(x0, frac, esquerda):
        larg, y0, y1, incl = 400, 16, 56, 24
        def caminho(m=0):
            if esquerda:
                return [(x0 - m, y0 - m), (x0 + larg + m, y0 - m),
                        (x0 + larg - incl + m, y1 + m), (x0 - m, y1 + m)]
            return [(x0 + incl - m, y0 - m), (x0 + larg + m, y0 - m),
                    (x0 + larg + m, y1 + m), (x0 - m, y1 + m)]
        d.polygon([(x, y + 4) for x, y in caminho(4)], fill=(0, 0, 0, 160))
        d.polygon(caminho(4), fill=(38, 40, 52, 255),
                  outline=(210, 216, 232, 255), width=3)
        d.polygon(caminho(0), fill=(74, 12, 18, 255))
        cor = (52, 220, 110) if frac > .5 else (250, 204, 21) \
            if frac > .25 else (239, 68, 68)
        pe = (16, 105, 52) if frac > .5 else (146, 96, 8) \
            if frac > .25 else (127, 20, 20)
        fx0 = x0 if esquerda else x0 + larg * (1 - frac)
        fx1 = x0 + larg * frac if esquerda else x0 + larg
        for y in range(y0, y1):
            k = (y - y0) / (y1 - y0)
            c = tuple(int(cor[i] + (pe[i] - cor[i]) * k) for i in range(3))
            d.line([(fx0, y), (fx1, y)], fill=c + (255,))
        d.rectangle([fx0, y0, fx1, y0 + 7], fill=(255, 255, 255, 70))
    barra(28, vida1, True); barra(532, vida2, False)
    d.rounded_rectangle([436, 8, 524, 82], 10, fill=(8, 6, 20, 235),
                        outline=(250, 204, 21, 255), width=3)
    d.text((480, 45), timer, font=fonte(50), fill=(255, 255, 255),
           anchor="mm", stroke_width=3, stroke_fill=(60, 30, 0))
    for nome, x, anc in [(nome1, 96, "la"), (nome2, 864, "ra")]:
        d.text((x, 72), nome, font=fonte(30), fill=(255, 255, 255),
               anchor=anc, stroke_width=3, stroke_fill=(0, 0, 0))

    def energia(x0, frac, esquerda):
        larg, y0, y1 = 240, 500, 528
        d.rounded_rectangle([x0 - 3, y0 - 3, x0 + larg + 3, y1 + 3], 6,
                            fill=(30, 34, 48, 255),
                            outline=(190, 220, 245, 255), width=2)
        fx0 = x0 if esquerda else x0 + larg * (1 - frac)
        fx1 = x0 + larg * frac if esquerda else x0 + larg
        d.rectangle([fx0, y0, fx1, y1], fill=(56, 150, 230, 255))
        d.rectangle([x0, y0, x0 + larg, y0 + 7],
                    fill=(255, 255, 255, 90))
        for s in (.3, .6, .9):
            sx = x0 + larg * (s if esquerda else 1 - s)
            d.rectangle([sx - 2, y0, sx + 2, y1], fill=(4, 10, 24, 220))
        rot = "ENERGIA  x2" if frac >= .6 else "ENERGIA  x1"
        d.text((x0 + 8 if esquerda else x0 + larg - 8, 506), rot,
               font=fonte(15), fill=(210, 240, 255),
               anchor="la" if esquerda else "ra",
               stroke_width=2, stroke_fill=(0, 0, 0))
    energia(28, energia1, True); energia(692, energia2, False)


def cena_luta(pose1="soco", pose2="hit2", x1=398, x2=640,
              impacto=True, vida2=.57):
    im = fundo("bar")
    lutador(im, "mushi", pose2, x2, flip=True)
    lutador(im, "alex", pose1, x1)
    if impacto:
        estrela(im, x2 - 78, CHAO - 248 * ESC["mushi"], 1, 0.9)
    hud(im, "ALEX", "MUSHI", .82, vida2)
    return im


def render68():
    cena_luta().convert("RGB").save(
        os.path.join(REND, "68-luta-palco-limpo-impacto.png"))


def render69():
    im = fundo("bar")
    elenco = [("guigo", "DARKNESS"), ("rodolpho", "BATUTA"),
              ("nuscas", "NUSCAS"), ("piu", "PIU"),
              ("mushi", "MUSHI"), ("alex", "ALEX")]
    d = ImageDraw.Draw(im, "RGBA")
    for i, (lut, nome) in enumerate(elenco):
        x = 92 + i * 150
        lutador(im, lut, "idle2", x)
        d.text((x, 508), nome, font=fonte(19), fill=(255, 255, 255),
               anchor="ma", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((480, 26), "ELENCO 0.21.0 - PRESENCA DE PALCO (348px)",
           font=fonte(27), fill=(250, 224, 130), anchor="ma",
           stroke_width=3, stroke_fill=(0, 0, 0))
    im.convert("RGB").save(
        os.path.join(REND, "69-elenco-presenca-palco.png"))


def render70():
    # Darkness (magrinho, sem raposa) x Batuta: contraste de porte
    im = fundo("terror")
    lutador(im, "rodolpho", "bloquear2", 650, flip=True)
    lutador(im, "guigo", "especial2", 320)
    hud(im, "DARKNESS", "BATUTA", .94, .88, "73", .9, .3)
    im.convert("RGB").save(
        os.path.join(REND, "70-darkness-batuta-palco.png"))


def quadros_video():
    """Sequencia espelho do motor: idle -> andar -> antecipa ->
    soco (estrela+hitstop) -> apanha -> recupera. 60fps ticks."""
    seq = []
    # (poseAlex, poseMushi, xAlex, xMushi, impacto, ticks)
    roteiro = [("idle", "idle3", 300, 660, False, 14),
               ("idle2", "idle2", 300, 660, False, 12),
               ("andar", "idle", 330, 655, False, 8),
               ("andar3", "idle2", 362, 650, False, 8),
               ("andar2", "idle3", 394, 646, False, 8),
               ("soco2", "idle2", 410, 644, False, 7),
               ("soco", "hit2", 438, 652, True, 9),   # hitstop
               ("soco", "hit", 436, 668, False, 8),
               ("idle2", "hit2", 420, 676, False, 10),
               ("idle", "idle2", 408, 672, False, 16)]
    for p1, p2, x1, x2, imp, ticks in roteiro:
        fr = cena_luta(p1, p2, x1, x2, imp,
                       .57 if not imp and x2 < 650 else .44)
        seq += [fr] * ticks
    return seq


def video():
    frames = quadros_video()
    tmp = "/tmp/frames-v21"; os.makedirs(tmp, exist_ok=True)
    for i, fr in enumerate(frames):
        fr.convert("RGB").save(f"{tmp}/{i:04d}.png")
    saida = os.path.join(OPC, "aquela-galera-movimento-v21.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", "30", "-i",
                    f"{tmp}/%04d.png", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "18", saida],
                   check=True, capture_output=True)
    print(saida, len(frames), "quadros")


if __name__ == "__main__":
    render68(); render69(); render70()
    print("renders 68-70 ok")
    if "--video" in sys.argv:
        video()
