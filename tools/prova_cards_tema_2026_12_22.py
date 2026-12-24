#!/usr/bin/env python3
"""Prova local 0.170.0 (render no host replicando o layout
novo dos cards com os sprites reais; NÃO é captura de
aparelho): frente SÓ com o personagem na cor do tema e
verso com as informações, pra Darkness (opção D), Jão,
Rafael Magrão (bêbado), Gil Kurtinho e PV Pvoi (Muay Thai).
Saída: capturas-reais/2026-12-22-cards-tema-folha.png
"""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
OUT = os.path.join(RAIZ, "capturas-reais")
os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CW, CH = 300, 327  # card do jogo 336x366, reduzido


def fonte(tam, negrito=True):
    return ImageFont.truetype(FB if negrito else FR, int(tam))


def texto(d, s, x, y, tam, cor, ancora="ms", negrito=True):
    d.text((x, y), s, font=fonte(tam, negrito), fill=cor,
           anchor=ancora, stroke_width=2, stroke_fill=(0, 0, 0))


def fundo(d, tema):
    tr, tg, tb = tema
    d.rounded_rectangle([0, 0, CW - 1, CH - 1], 14,
                        fill=(10 + tr // 14, 8 + tg // 18,
                              22 + tb // 12),
                        outline=tema, width=3)
    d.ellipse([CW * 0.10, CH * 0.06, CW * 0.90, CH * 0.90],
              fill=tema + (52,))
    d.ellipse([CW * 0.24, CH * 0.16, CW * 0.76, CH * 0.76],
              fill=(255, 220, 170, 34))
    d.rounded_rectangle([7, 7, CW - 8, CH - 8], 10,
                        outline=tema + (150,), width=2)


def frente(pasta, pose, tema):
    card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(card, "RGBA")
    fundo(d, tema)
    im = Image.open(os.path.join(
        SPR, pasta, "skin1", pose + ".png")).convert("RGBA")
    alt = CH - 24
    larg = round(im.width * alt / im.height)
    if larg > CW - 28:
        larg = CW - 28
        alt = round(im.height * larg / im.width)
    im = im.resize((larg, alt), Image.LANCZOS)
    d.ellipse([CW // 2 - larg * 0.36, CH - 20,
               CW // 2 + larg * 0.36, CH - 8],
              fill=(0, 0, 0, 120))
    card.alpha_composite(im, ((CW - larg) // 2, CH - 12 - alt))
    return card


def verso(nome, estilo, nome_real, apelido, stats, golpes,
          super_, historia, tema):
    card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(card, "RGBA")
    fundo(d, tema)
    x = 26
    texto(d, nome, CW // 2, 32, 22 if len(nome) > 13 else 25,
          (255, 255, 255))
    y = 54
    for linha in estilo:
        texto(d, linha, CW // 2, y, 13, tema)
        y += 16
    d.rectangle([x, y - 6, CW - 26, y - 3], fill=tema)
    y += 8

    def rotulo(s):
        nonlocal y
        texto(d, s, x, y, 11, tema, ancora="ls")
        y += 18

    def valor(s, tam=16, cor=(255, 255, 255), passo=20,
              negrito=True):
        nonlocal y
        texto(d, s, x, y, tam, cor, ancora="ls",
              negrito=negrito)
        y += passo

    rotulo("NOME REAL")
    valor(nome_real, 17)
    valor("APELIDO · " + apelido, 13, (230, 220, 250), 20)
    valor(stats, 12, (190, 242, 200), 22)
    rotulo("GOLPES E ESPECIAIS")
    for g in golpes:
        valor("• " + g, 14, passo=17)
    valor("SUPER: " + super_, 15, tema, 22)
    rotulo("HISTÓRIA")
    for linha in historia:
        valor(linha, 11, (230, 220, 250), 14, negrito=False)
    return card


PERSONAGENS = [
    ("DARKNESS — opção D", "guigo", "idle2", (168, 85, 247),
     verso("DARKNESS",
           ["Opção D · garras das trevas,",
            "cabelão roxo"],
           "Guilherme Ferreira (Guigo)", "Of The Moon",
           "VIDA 110 · SOCO 5 · CHUTE 8 · ESP 12",
           ["Garra Cruzada", "Garra Baixa",
            "Gancho Ascendente", "Teleporte Sombrio"],
           "GARRAS DO ECLIPSE",
           ["Darkness Of The Moon, garras das trevas,",
            "cabelão cacheado roxo ao vento da arena."],
           (168, 85, 247))),
    ("JÃO SEQUELA", "joao", "idle", (125, 160, 200),
     verso("JÃO SEQUELA",
           ["Agente Seco · touca xadrez,",
            "camiseta branca e jeans"],
           "João Monteiro", "O Agente Seco",
           "VIDA 104 · SOCO 5 · CHUTE 8 · ESP 11",
           ["Diagnóstico Seco", "Upgrade Forçado",
            "Sem Mimimi Técnico"],
           "FORMATAÇÃO GERAL",
           ["Chato, esnobe e jogando na cara — mas foi",
            "quem mais ajudou a turma a chegar aqui."],
           (125, 160, 200))),
    ("RAFAEL MAGRÃO — bêbado", "rafael", "idle",
     (244, 63, 94),
     verso("RAFAEL MAGRÃO",
           ["Kung fu bêbado falante ·",
            "cambaleia e cutuca de longe"],
           "Rafael Nazário", "O Magrão Chato",
           "VIDA 100 · SOCO 4 · CHUTE 7 · ESP 11",
           ["Cutucada Cambaleante",
            "Perna Torta de Compasso",
            "Fala Mais (esquiva bêbada)"],
           "NÃO PARA DE FALAR",
           ["Rafael Magrão cambaleou de longe, com os",
            "membros compridos, falando sem parar."],
           (244, 63, 94))),
    ("GIL KURTINHO", "gil", "idle", (45, 212, 191),
     verso("GIL KURTINHO",
           ["All-rounder · cabelão, corrente",
            "e camiseta branca"],
           "Gil Marvila", "Kurtinho",
           "VIDA 108 · SOCO 6 · CHUTE 8 · ESP 12",
           ["Passo da Marvila", "Subida Limpa",
            "Virada de Ritmo"],
           "GIL KURTINHO TOTAL",
           ["Gil Kurtinho entrou no ritmo da turma:",
            "passo rápido, subida limpa e virada."],
           (45, 212, 191))),
    ("PV PVOI — Muay Thai", "pv", "idle", (249, 115, 22),
     verso("PV PVOI",
           ["Muay Thai veloz · joelho,",
            "tornado e cotovelo"],
           "Paulo Vitor", "Pvoi",
           "VIDA 96 · SOCO 5 · CHUTE 7 · ESP 11",
           ["Rush de Joelho", "Chute Tornado",
            "Mergulho de Cotovelo"],
           "PV NO TALO",
           ["PV Pvoi entrou de joelho, Muay Thai",
            "ao fim: chute tornado, cotovelo rápido."],
           (249, 115, 22))),
]

W = 5 * CW + 6 * 16
H = 110 + 2 * (CH + 44) + 16
folha = Image.new("RGB", (W, H), (14, 8, 30))
d = ImageDraw.Draw(folha, "RGBA")
texto(d, "CARDS — FRENTE SÓ PERSONAGEM / VERSO INFO "
      "(Mobile 0.170.0 = 3DS 0.166.0)", W // 2, 44, 30,
      (255, 255, 255))
texto(d, "prova local no host com os sprites reais · "
      "não é captura de aparelho", W // 2, 78, 17,
      (200, 180, 230), negrito=False)
for i, (rotulo, pasta, pose, tema, card_verso) in \
        enumerate(PERSONAGENS):
    x = 16 + i * (CW + 16)
    texto(d, rotulo, x + CW // 2, 122, 17, tema)
    folha.paste(frente(pasta, pose, tema), (x, 134),
                frente(pasta, pose, tema))
    folha.paste(card_verso, (x, 134 + CH + 44), card_verso)
    d = ImageDraw.Draw(folha, "RGBA")
    texto(d, "verso", x + CW // 2, 134 + CH + 34, 14,
          (200, 180, 230), negrito=False)

saida = os.path.join(OUT, "2026-12-22-cards-tema-folha.png")
folha.save(saida)
print(saida, folha.size)
