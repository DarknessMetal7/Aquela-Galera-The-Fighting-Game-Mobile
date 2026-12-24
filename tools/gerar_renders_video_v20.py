#!/usr/bin/env python3
"""Renders + video de movimento real 0.20.0 (espelho do motor
com os sprites/quadros desenhados reais do jogo, nao captura
do aparelho): renders 64-67 Mobile, 57-59 3DS e video
opcoes/aquela-galera-movimento-v20.mp4 (intro da praca
animada quadro a quadro + luta Mushi x Alex na Usina)."""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SPR = os.path.join(RAIZ, "mobile/app/src/main/assets/sprites")
CEN = os.path.join(RAIZ, "mobile/app/src/main/assets/cenarios")
REND = os.path.join(RAIZ, "mobile/renders")
REND3 = os.path.join(RAIZ, "3ds/renders")
OPC = os.path.join(RAIZ, "opcoes")
LUT = [("guigo", "DARKNESS"), ("rodolpho", "BATUTA"),
       ("nuscas", "NUSCAS"), ("piu", "PIU"),
       ("mushi", "MUSHI"), ("alex", "ALEX")]
QUADROS = ["idle2", "idle3", "andar2", "andar3", "correr2",
           "correr3", "pular2", "soco2", "chute2", "especial2",
           "hit2", "bloquear2", "agachar2", "cair2", "taunt2",
           "vitoria2"]


def fonte(tam, negrito=True):
    for caminho in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def sprite(lut, pose, altura, flip=False, skin=1):
    im = Image.open(os.path.join(SPR, lut, f"skin{skin}",
                                 pose + ".png")).convert("RGBA")
    larg = max(8, round(im.width * altura / im.height))
    im = im.resize((larg, altura), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def colar(base, im, cx, base_y):
    base.alpha_composite(im, (round(cx - im.width / 2),
                              round(base_y - im.height)))


def fundo_noite(w, h, cam=0):
    im = Image.new("RGBA", (w, h), (16, 8, 38, 255))
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(h):
        k = y / h
        d.line([(0, y), (w, y)],
               fill=(int(14 + 26 * k), int(6 + 8 * k),
                     int(40 + 30 * (1 - k)), 255))
    for i in range(90):
        x = (i * 137) % w; y = (i * 89) % int(h * 0.55) - cam // 3
        d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, 170))
    lua_x, lua_y, lua_r = int(w * 0.82), int(h * 0.20) - cam // 2, int(h * 0.11)
    d.ellipse([lua_x - lua_r - 18, lua_y - lua_r - 18,
               lua_x + lua_r + 18, lua_y + lua_r + 18],
              fill=(150, 110, 255, 60))
    d.ellipse([lua_x - lua_r, lua_y - lua_r, lua_x + lua_r,
               lua_y + lua_r], fill=(238, 232, 255, 255))
    return im


def praca(w, h, cam=0):
    im = fundo_noite(w, h, cam)
    d = ImageDraw.Draw(im, "RGBA")
    chao = int(h * 0.87) + cam
    # palco show de metal
    px0, px1 = int(w * 0.24), int(w * 0.76)
    py0, py1 = int(h * 0.30) + cam, chao
    d.rectangle([px0, py0, px1, py1], fill=(38, 16, 66, 255))
    d.rectangle([px0, py0, px1, py0 + int(h * 0.13)],
                fill=(88, 28, 140, 255))
    d.rectangle([px0, py0 + int(h * 0.13), px1,
                 py0 + int(h * 0.145)], fill=(220, 40, 60, 255))
    txt = "SHOW DE METAL"
    f = fonte(max(14, int(h * 0.075)))
    tw = d.textlength(txt, font=f)
    d.text(((w - tw) / 2, py0 + int(h * 0.025)), txt, font=f,
           fill=(255, 214, 64, 255))
    for i in range(7):
        x = px0 + (px1 - px0) * i / 6
        d.ellipse([x - 5, py0 - 12, x + 5, py0 - 2],
                  fill=(255, 240, 190, 255))
        d.polygon([(x, py0), (x - 46, py1), (x + 46, py1)],
                  fill=(255, 220, 130, 26))
    for sx in (int(w * 0.13), int(w * 0.87)):
        for j in range(3):
            y = int(h * 0.48) + cam + j * int(h * 0.13)
            d.rounded_rectangle([sx - 34, y, sx + 34, y + int(h * 0.12)],
                                8, fill=(24, 18, 40, 255),
                                outline=(110, 80, 170, 255))
            d.ellipse([sx - 17, y + 8, sx + 17, y + int(h * 0.12) - 8],
                      outline=(150, 120, 210, 255), width=3)
    d.rectangle([0, chao, w, h + cam], fill=(22, 12, 44, 255))
    d.line([(0, chao), (w, chao)], fill=(170, 90, 255, 255), width=3)
    return im, chao


def cena_intro(t, w=960, h=540):
    """Espelho da intro do motor (tempos/poses iguais)."""
    u = min(1, max(0, (t - 3.9) / 3.2))
    cam = round((1 - (1 - u) ** 3) * 400 * h / 540)
    im, chao = praca(w, h, cam)
    d = ImageDraw.Draw(im, "RGBA")
    esc = h / 540
    if cam < 330 * esc:
        amigos = [0, 1, 2, 3]
        pos = [118, 232, 730, 848]
        falas = ["Alex, calma!", "Eita!", "Carregando...", "Qua?!"]
        cyc = ["idle", "idle2", "idle3", "idle2"]
        for k in range(4):
            ax = pos[k] * w / 960
            d.ellipse([ax - 52 * esc, chao - 5 * esc,
                       ax + 52 * esc, chao + 9 * esc],
                      fill=(0, 0, 0, 130))
            if t <= 2.55:
                pose = cyc[(int(t * 3) + k) % 4]
            elif k == 0:
                pose = "idle2" if int(t * 2) % 2 == 0 else "idle3"
            elif k == 1:
                pose = "bloquear2" if int(t * 3) % 2 == 0 else "bloquear"
            elif k == 2:
                pose = "taunt2" if int(t * 1.5) % 2 == 0 else "idle2"
            else:
                pose = "hit2" if int(t * 4) % 2 == 0 else "taunt2"
            colar(im, sprite(LUT[amigos[k]][0], pose,
                             round(196 * esc), flip=ax > w / 2),
                  ax, chao + 4 * esc)
            if 2.7 < t < 5.6:
                bx, by = ax, chao - (238 + (k % 2) * 34) * esc
                f = fonte(max(11, round(17 * esc)))
                tw = d.textlength(falas[k], font=f)
                d.rounded_rectangle([bx - tw / 2 - 12, by - 24 * esc,
                                     bx + tw / 2 + 12, by + 8 * esc],
                                    10, fill=(245, 245, 250, 235))
                d.text((bx - tw / 2, by - 20 * esc), falas[k],
                       font=f, fill=(30, 27, 45, 255))
        av = min(1, max(0, (t - 1.1) / 1.1)); av = 1 - (1 - av) ** 3
        alex_x = (356 + av * 62) * w / 960
        rec = min(1, max(0, (t - 2.55) / 0.45)); rec = (1 - (1 - rec) ** 3) * 46
        mushi_x = (566 + rec) * w / 960
        cyc3 = ["idle", "idle2", "idle3"]
        andar = ["andar", "andar3", "andar2", "andar3"]
        pose_alex = (cyc3[int(t * 3) % 3] if t < 1.1 else
                     andar[int((t - 1.1) * 7) % 4] if t < 2.2 else
                     "soco2" if t < 2.5 else "soco" if t < 2.95 else
                     "idle2" if t < 3.4 else cyc3[int(t * 3) % 3])
        pose_mushi = (cyc3[(2 + int(t * 3)) % 3] if t < 2.5 else
                      "hit2" if t < 2.8 else "hit" if t < 3.4 else
                      "idle2" if t < 4.0 else cyc3[int(t * 3) % 3])
        for cx in (alex_x, mushi_x):
            d.ellipse([cx - 62 * esc, chao - 6 * esc,
                       cx + 62 * esc, chao + 11 * esc],
                      fill=(0, 0, 0, 145))
        colar(im, sprite("alex", pose_alex, round(242 * esc)),
              alex_x, chao + 4 * esc)
        colar(im, sprite("mushi", pose_mushi, round(242 * esc),
                         flip=True), mushi_x, chao + 4 * esc)
        if 2.5 < t < 3.15:
            k = 1 - (t - 2.5) / 0.65
            ix, iy = mushi_x - 58 * esc, chao - 218 * esc
            for i in range(8):
                ang = i * 0.7854 + 0.4
                d.line([(ix + math.cos(ang) * 14 * esc,
                         iy + math.sin(ang) * 14 * esc),
                        (ix + math.cos(ang) * (14 + 44 * k) * esc,
                         iy + math.sin(ang) * (14 + 44 * k) * esc)],
                       fill=(255, 236, 150, int(k * 255)), width=4)
            f = fonte(round(34 * esc))
            d.text((ix - 120 * esc, iy - 44 * esc), "POW!",
                   font=f, fill=(250, 204, 21, 255))
        # plateia silhueta
        for i in range(22):
            cx = (16 + i * 44 + (i % 3) * 6) * w / 960
            cy = (530 + (i % 4) * 3) * esc + cam
            if cy > h + 40:
                continue
            pula = math.sin(t * 5 + i * 1.3) * 3 * esc
            d.ellipse([cx - 17 * esc, cy - 26 * esc + pula,
                       cx + 17 * esc, cy + 8 * esc + pula],
                      fill=(5, 4, 14, 255))
            d.ellipse([cx - 26 * esc, cy + 2 * esc + pula,
                       cx + 26 * esc, cy + 38 * esc + pula],
                      fill=(5, 4, 14, 255))
    pl = min(1, max(0, (t - 5.6) / 1.5)); pl = 1 - (1 - pl) ** 3
    if pl > 0:
        logo = Image.open(os.path.join(
            RAIZ, "mobile/app/src/main/assets/logo.png")).convert("RGBA")
        larg = round(340 * (0.6 + 0.4 * pl) * w / 960)
        logo = logo.resize((larg, round(logo.height * larg / logo.width)),
                           Image.LANCZOS)
        im.alpha_composite(logo, (round(w / 2 - larg / 2),
                                  round((228 - (1 - pl) * 120) * esc
                                        - logo.height / 2)))
        f = fonte(round(21 * esc))
        txt = "By DarknessMetal7"
        d.text(((w - d.textlength(txt, font=f)) / 2, 442 * esc),
               txt, font=f, fill=(216, 180, 254, 255))
    if t > 7.4 and (t * 1.4) % 1 < 0.72:
        f = fonte(round(33 * esc))
        txt = "TOQUE PARA COMEÇAR"
        d.rounded_rectangle([280 * w / 960, 462 * esc,
                             680 * w / 960, 514 * esc], 12,
                            fill=(88, 28, 140, 240),
                            outline=(250, 204, 21, 255), width=3)
        d.text(((w - d.textlength(txt, font=f)) / 2, 474 * esc),
               txt, font=f, fill=(250, 204, 21, 255))
    return im.convert("RGB")


def cena_luta(t, w=960, h=540):
    """Mushi x Alex na Usina com clips desenhados (loop 6s)."""
    bg = Image.open(os.path.join(CEN, "bar.png")).convert("RGBA")
    bg = bg.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(bg, "RGBA")
    esc = h / 540; chao = 468 * esc
    tt = t % 6.0
    # roteiro: andar, soco ant/ativo, hit, chute, especial, idle
    if tt < 1.2:
        pa = ["andar", "andar3", "andar2", "andar3"][int(tt * 7) % 4]
        pm = ["idle", "idle2", "idle3"][int(tt * 3) % 3]
        ax, mx = 300 + tt * 60, 660
    elif tt < 1.5:
        pa, pm, ax, mx = "soco2", "idle2", 372, 660
    elif tt < 1.9:
        pa, pm, ax, mx = "soco", "hit2", 388, 676
    elif tt < 2.4:
        pa, pm, ax, mx = "idle2", "hit", 380, 684
    elif tt < 3.0:
        pm = ["andar", "andar3", "andar2", "andar3"][int(tt * 7) % 4]
        pa, ax, mx = "bloquear2", 380, 684 - (tt - 2.4) * 90
    elif tt < 3.3:
        pa, pm, ax, mx = "bloquear", "chute2", 380, 630
    elif tt < 3.7:
        pa, pm, ax, mx = "hit2", "chute", 362, 622
    elif tt < 4.4:
        pa = ["correr", "correr3", "correr2", "correr3"][int(tt * 9) % 4]
        pm, ax, mx = "idle3", 362 + (tt - 3.7) * 120, 640
    elif tt < 4.9:
        pa, pm, ax, mx = "especial2", "idle2", 446, 640
    elif tt < 5.4:
        pa, pm, ax, mx = "especial", "hit2", 462, 668
    else:
        pa = ["vitoria2", "vitoria"][int(tt * 2) % 2]
        pm, ax, mx = "cair2", 462, 680
    for cx in (ax, mx):
        d.ellipse([(cx - 70) * w / 960, chao - 6 * esc,
                   (cx + 70) * w / 960, chao + 12 * esc],
                  fill=(0, 0, 0, 150))
    colar(bg, sprite("alex", pa, round(300 * esc)), ax * w / 960, chao)
    colar(bg, sprite("mushi", pm, round(300 * esc), flip=True),
          mx * w / 960, chao)
    # HUD arcade
    for x0, nome, vida in [(36, "ALEX FREIRE", 0.82),
                           (w - 396, "MUSHI DANIEL SALES", 0.57)]:
        d.rounded_rectangle([x0, 26, x0 + 360, 52], 6,
                            fill=(20, 10, 38, 220),
                            outline=(250, 204, 21, 255), width=2)
        d.rounded_rectangle([x0 + 3, 29, x0 + 3 + 354 * vida, 49], 5,
                            fill=(250, 204, 21, 255))
        f = fonte(19)
        d.text((x0 + 4, 56), nome, font=f, fill=(255, 255, 255, 255))
    d.ellipse([w / 2 - 30, 18, w / 2 + 30, 78],
              fill=(24, 10, 44, 255), outline=(250, 204, 21, 255), width=3)
    f = fonte(34); txt = "87"
    d.text(((w - d.textlength(txt, font=f)) / 2, 30), txt,
           font=f, fill=(255, 255, 255, 255))
    return bg.convert("RGB")


def render_folha_quadros():
    cel_w, cel_h = 240, 300
    im = Image.new("RGB", (cel_w * 8, cel_h * 4 + 64), (22, 10, 44))
    d = ImageDraw.Draw(im)
    d.text((24, 14), "AQUELA GALERA 0.20.0 - 16 QUADROS DESENHADOS NOVOS (Alex + Mushi)",
           font=fonte(30), fill=(255, 220, 120))
    for bloco, lut in enumerate(["alex", "mushi"]):
        for i, q in enumerate(QUADROS):
            linha = bloco * 2 + i // 8
            cx = (i % 8) * cel_w + cel_w // 2
            base = 64 + linha * cel_h + cel_h - 34
            colar(im.convert("RGBA") if False else im, sprite(lut, q, 240),
                  cx, base) if False else None
            sp = sprite(lut, q, 240)
            im.paste(sp, (round(cx - sp.width / 2), base - sp.height), sp)
            d.text(((i % 8) * cel_w + 12, 64 + linha * cel_h + 6), q,
                   font=fonte(19), fill=(216, 180, 254))
    im.save(os.path.join(REND, "64-quadros-desenhados.png"))


def render_elenco_idle():
    im = Image.new("RGB", (1440, 560), (22, 10, 44))
    d = ImageDraw.Draw(im)
    d.text((24, 16), "ELENCO FIEL - IDLE DESENHADO (idle2/idle3 novos)",
           font=fonte(32), fill=(255, 220, 120))
    for i, (lut, nome) in enumerate(LUT):
        cx = 120 + i * 240
        for j, pose in enumerate(["idle", "idle2", "idle3"]):
            sp = sprite(lut, pose, 300 if j == 1 else 260)
            x = cx - 90 + j * 70
            im.paste(sp, (round(x - sp.width / 2), 500 - sp.height), sp)
        tw = d.textlength(nome, font=fonte(24))
        d.text((cx - tw / 2, 512), nome, font=fonte(24),
               fill=(255, 255, 255))
    im.save(os.path.join(REND, "65-elenco-idle-desenhado.png"))


def main():
    os.makedirs(REND, exist_ok=True); os.makedirs(REND3, exist_ok=True)
    render_folha_quadros(); render_elenco_idle()
    cena_intro(2.85).save(os.path.join(REND, "66-intro-soco-quadros.png"))
    cena_luta(1.7).save(os.path.join(REND, "67-luta-quadros-novos.png"))
    cena_intro(2.85, 400, 240).save(os.path.join(REND3, "57-intro-soco-quadros.png"))
    cena_luta(1.7, 400, 240).save(os.path.join(REND3, "58-luta-quadros-novos.png"))
    cena_intro(8.2, 400, 240).save(os.path.join(REND3, "59-intro-luar-start.png"))
    if os.environ.get("SEM_VIDEO"):
        print("renders 64-67 + 3DS 57-59 (sem video)"); return
    # video movimento real: intro 8.6s + luta 6s, 30fps 1280x720
    tmp = "/tmp/frames-v20"; os.makedirs(tmp, exist_ok=True)
    fps, n = 30, 0
    for i in range(int(8.6 * fps)):
        cena_intro(i / fps, 1280, 720).save(f"{tmp}/f{n:04d}.png"); n += 1
    for i in range(int(6.0 * fps)):
        cena_luta(i / fps, 1280, 720).save(f"{tmp}/f{n:04d}.png"); n += 1
    saida = os.path.join(OPC, "aquela-galera-movimento-v20.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(fps),
                    "-i", f"{tmp}/f%04d.png", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "20",
                    "-movflags", "+faststart", saida],
                   check=True, capture_output=True)
    gif = os.path.join(OPC, "aquela-galera-movimento-v20.gif")
    subprocess.run(["ffmpeg", "-y", "-i", saida, "-vf",
                    "fps=12,scale=640:-1:flags=lanczos", gif],
                   check=True, capture_output=True)
    print("renders 64-67 + 3DS 57-59 + video", n, "frames",
          round(os.path.getsize(saida) / 1048576, 2), "MiB")


if __name__ == "__main__":
    main()
