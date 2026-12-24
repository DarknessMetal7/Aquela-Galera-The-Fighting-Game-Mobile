#!/usr/bin/env python3
"""Prova local 0.169.0 (render no host replicando o layout e
a matemática do giro do código, com os sprites reais;
NÃO é captura de aparelho — sem Android/emulador aqui):
- GIF: frente -> toque gira -> verso -> toque gira -> frente
- folha PNG: frente/verso do Darkness, do Kurtinho Gil
  (provisório, sem rosto inventado) e de um card bloqueado
Saída em capturas-reais/2026-12-22-cards-virar*.{gif,png}
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
OUT = os.path.join(RAIZ, "capturas-reais")
os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CW, CH = 336, 366  # card 312..648 x 124..490 do jogo


def fonte(tam, negrito=True):
    return ImageFont.truetype(FB if negrito else FR, int(tam))


def texto(d, s, x, y, tam, cor, ancora="ms", negrito=True):
    # ancora ms = centro na baseline, ls = esquerda baseline
    # (igual ao texto() do jogo, onde y e a baseline)
    d.text((x, y), s, font=fonte(tam, negrito), fill=cor,
           anchor=ancora, stroke_width=2, stroke_fill=(0, 0, 0))


def painel(d, destaque):
    d.rounded_rectangle([4, 6, CW - 2, CH - 2], 14,
                        fill=(0, 0, 0, 130))
    d.rounded_rectangle([0, 0, CW - 6, CH - 8], 14,
                        fill=(52, 20, 98) if destaque
                        else (16, 12, 34),
                        outline=(250, 204, 21) if destaque
                        else (139, 92, 246), width=3)
    d.polygon([(18, 0), (CW - 6, 0), (CW - 12, 150),
               (12, 150)], fill=(124, 58, 237, 90))
    d.polygon([(18, 0), (25, 0), (7, CH - 8), (0, CH - 8)],
              fill=(250, 204, 21) if destaque
              else (198, 44, 52))


def sprite(pasta, altura=266, silhueta=False):
    im = Image.open(os.path.join(
        SPR, pasta, "skin1", "idle.png")).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if silhueta:
        alfa = im.split()[3]
        im = Image.new("RGBA", im.size, (26, 14, 48, 255))
        im.putalpha(alfa)
    return im


def cadeado(d, cx, topo, tam):
    # corpo + arco do cadeado (prova; no jogo e o emoji 🔒)
    larg = tam * 0.78
    d.arc([cx - larg / 2 + 6, topo, cx + larg / 2 - 6,
           topo + tam * 0.72], 180, 360, fill=(255, 215, 90),
          width=7)
    d.rounded_rectangle([cx - larg / 2, topo + tam * 0.34,
                         cx + larg / 2, topo + tam], 6,
                        fill=(250, 204, 21),
                        outline=(120, 80, 0), width=2)
    d.ellipse([cx - 5, topo + tam * 0.52, cx + 5,
               topo + tam * 0.52 + 10], fill=(60, 40, 0))


def frente(pasta, nome, apelido, aura, liberado=True):
    card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(card, "RGBA")
    painel(d, liberado)
    d.ellipse([34, 30, CW - 40, CH - 100],
              fill=aura + (64 if liberado else 26,))
    sp = sprite(pasta, silhueta=not liberado)
    card.alpha_composite(sp, ((CW - 6 - sp.width) // 2,
                              CH - 86 - sp.height))
    d = ImageDraw.Draw(card, "RGBA")
    if not liberado:
        cadeado(d, CW // 2 - 3, 104, 44)
    d.rounded_rectangle([16, CH - 86, CW - 22, CH - 22], 10,
                        fill=(10, 6, 24, 215),
                        outline=(250, 204, 21) if liberado
                        else (139, 92, 246), width=3)
    texto(d, nome if liberado else "???", CW // 2 - 3,
          CH - 52, 24 if len(nome) > 15 else 29,
          (255, 255, 255) if liberado else (150, 140, 180))
    texto(d, apelido if liberado else "???", CW // 2 - 3,
          CH - 30, 15, (250, 204, 21))
    return card


def quebrar(d, s, tam, util, negrito=True):
    linhas, atual = [], ""
    for palavra in s.split(" "):
        teste = palavra if not atual else atual + " " + palavra
        if atual and d.textlength(
                teste, font=fonte(tam, negrito)) * 0.82 > util:
            linhas.append(atual)
            atual = palavra
        else:
            atual = teste
    if atual:
        linhas.append(atual)
    return linhas


def verso(nome, estilo, nome_real, apelido, golpes, super_,
          historia, liberado=True):
    card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(card, "RGBA")
    painel(d, liberado)
    if not liberado:
        cadeado(d, CW // 2 - 3, 88, 52)
        texto(d, "CARD BLOQUEADO", CW // 2 - 3, 168, 26,
              (255, 255, 255))
        for i, linha in enumerate([
                "Zere o Arcade jogando com",
                "este personagem pra liberar",
                "a ficha técnica dele."]):
            texto(d, linha, CW // 2 - 3, 212 + i * 26, 18,
                  (230, 220, 250), negrito=False)
        for i, linha in enumerate([
                "Sem spoiler: nome, golpes e",
                "história só depois da zerada."]):
            texto(d, linha, CW // 2 - 3, 300 + i * 22, 14,
                  (200, 180, 230), negrito=False)
        return card
    x, util = 30, CW - 66
    texto(d, nome, CW // 2 - 3, 34, 23 if len(nome) > 15 else 27,
          (255, 255, 255))
    y = 56
    for linha in quebrar(d, estilo, 15, util):
        texto(d, linha, CW // 2 - 3, y, 15, (250, 204, 21))
        y += 18
    d.rectangle([x, y - 8, CW - 36, y - 5], fill=(220, 38, 38))
    y += 8

    def rotulo(s):
        nonlocal y
        texto(d, s, x, y, 12, (250, 204, 21), ancora="ls")
        y += 20

    def valor(s, tam=19, cor=(255, 255, 255), negrito=True,
              passo=22):
        nonlocal y
        for linha in quebrar(d, s, tam, util, negrito):
            texto(d, linha, x, y, tam, cor, ancora="ls",
                  negrito=negrito)
            y += passo

    rotulo("NOME REAL")
    valor(nome_real)
    valor("APELIDO · " + apelido, 15, (230, 220, 250), passo=24)
    rotulo("GOLPES E ESPECIAIS")
    for g in golpes:
        valor("• " + g, 16, passo=19)
    valor("SUPER: " + super_, 17, (134, 239, 172), passo=24)
    rotulo("HISTÓRIA")
    for linha in historia:
        valor(linha, 13, (230, 220, 250), negrito=False, passo=15)
    return card


DARK_F = frente("guigo", "DARKNESS", "Of The Moon",
                (168, 85, 247))
DARK_V = verso(
    "DARKNESS", "Garras das trevas · rushdown sombrio",
    "Guilherme Ferreira (Guigo)", "Of The Moon",
    ["Garra Cruzada", "Garra Baixa", "Gancho Ascendente",
     "Teleporte Sombrio"], "GARRAS DO ECLIPSE",
    ["Darkness Of The Moon, garras das trevas,",
     "cabelão cacheado roxo ao vento da arena.",
     "Estalou os dedos, ansioso até o fim,",
     "e venceu pelo sonho de dez anos atrás:",
     "os amigos todos juntos, no mesmo jogo."])
GIL_F = frente("gil", "KURTINHO GIL", "Marvila Junior",
               (74, 222, 128))
GIL_V = verso(
    "KURTINHO GIL", "All-rounder de ritmo (provisório)",
    "Gil Marvila Junior", "Marvila Junior",
    ["Passo da Marvila", "Subida Limpa", "Virada de Ritmo"],
    "KURTINHO TOTAL",
    ["Kurtinho Gil entrou no ritmo da",
     "turma: passo rápido, subida limpa e a",
     "virada de ritmo na hora certa.",
     "A galera comemorou junto na praça:",
     "Kurtinho total, vitória de todo mundo."])
BLOQ_F = frente("rodolpho", "???", "???", (239, 68, 68),
                liberado=False)
BLOQ_V = verso("", "", "", "", [], "", [], liberado=False)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(27):
        f = i / 27
        onda = math.sin(f * math.pi)
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(13 + 16 * onda),
                          int(8 + 5 * onda),
                          int(38 - 18 * f)))
    for i in range(80):
        d.ellipse([(i * 173.3) % 960, (i * 97.7) % 320] * 1 +
                  [(i * 173.3) % 960 + 3, (i * 97.7) % 320 + 3],
                  fill=(200, 205, 235, 120))
    texto(d, "FICHA TÉCNICA", 54, 66, 44, (255, 255, 255),
          ancora="ls")
    d.polygon([(56, 82), (300, 82), (286, 92), (48, 92)],
              fill=(220, 38, 38))
    texto(d, "card liberado · zerou o Arcade com ele", 56, 120,
          16, (200, 180, 230), ancora="ls", negrito=False)
    # botão voltar
    d.rounded_rectangle([55, 477, 245, 523], 10,
                        fill=(16, 12, 34), outline=(139, 92, 246),
                        width=2)
    texto(d, "◀  VOLTAR", 150, 508, 22, (255, 255, 255))
    return im


def quadro(card, u, dica):
    im = fundo()
    d = ImageDraw.Draw(im, "RGBA")
    e = u * u * (3 - 2 * u)
    esc = max(0.03, abs(math.cos(math.pi * e))) if u < 1 else 1
    levanta = math.sin(math.pi * u) * 10 if u < 1 else 0
    meia = CW * esc / 2
    d.ellipse([480 - meia, 492, 480 + meia, 508],
              fill=(0, 0, 0, 110))
    larg = max(4, round(CW * esc))
    virado = card.resize((larg, CH), Image.LANCZOS)
    if 0 < u < 1:
        sombra = Image.new("RGBA", virado.size,
                           (0, 0, 0, int(70 * math.sin(
                               math.pi * u))))
        virado.alpha_composite(sombra)
    im.paste(virado, (480 - larg // 2, int(124 - levanta)),
             virado)
    d = ImageDraw.Draw(im, "RGBA")
    texto(d, dica, 480, 526, 15, (200, 180, 230), negrito=False)
    return im


DICA_F = "toque no card pra ver as informações ↻"
DICA_V = "toque no card pra voltar pra ilustração ↻"
quadros = [quadro(DARK_F, 1, DICA_F)] * 6
for i in range(15):  # giro 0,45s ~ 15 quadros a 33ms
    u = i / 14
    quadros.append(quadro(DARK_F if u < 0.5 else DARK_V, u,
                          DICA_V))
quadros += [quadro(DARK_V, 1, DICA_V)] * 10
for i in range(15):
    u = i / 14
    quadros.append(quadro(DARK_V if u < 0.5 else DARK_F, u,
                          DICA_F))
quadros += [quadro(DARK_F, 1, DICA_F)] * 6
gif = os.path.join(OUT, "2026-12-22-cards-virar.gif")
quadros[0].save(gif, save_all=True, append_images=quadros[1:],
                duration=66, loop=0, optimize=True)
print("GIF", gif, os.path.getsize(gif), "bytes,",
      len(quadros), "quadros")

# folha frente/verso
folha = Image.new("RGB", (760, 1264), (16, 10, 34))
d = ImageDraw.Draw(folha, "RGBA")
texto(d, "CARDS VIRÁVEIS — FRENTE / VERSO (0.169.0)", 380, 40,
      26, (255, 255, 255))
texto(d, "prova local no host com sprites reais · "
      "não é captura de aparelho", 380, 68, 15,
      (200, 180, 230), negrito=False)
linhas = [("DARKNESS (liberado)", DARK_F, DARK_V),
          ("KURTINHO GIL (provisório)", GIL_F, GIL_V),
          ("BLOQUEADO (sem spoiler)", BLOQ_F, BLOQ_V)]
for i, (rotulo, f, v) in enumerate(linhas):
    y0 = 96 + i * 392
    texto(d, rotulo, 380, y0, 18, (250, 204, 21))
    folha.paste(f, (36, y0 + 14), f)
    folha.paste(v, (388, y0 + 14), v)
png = os.path.join(OUT, "2026-12-22-cards-virar-folha.png")
folha.save(png, optimize=True)
print("PNG", png, os.path.getsize(png), "bytes")
