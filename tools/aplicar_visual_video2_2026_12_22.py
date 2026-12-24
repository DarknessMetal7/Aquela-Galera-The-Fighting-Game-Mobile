#!/usr/bin/env python3
"""Passe visual profundo 2026-12-22 (2a rodada): aproximar o
Mobile do video de referencia Darkness x Batuta depois do
"Nada haver com o jogo do video" do Guigo. So desenho:
mecanicas, frame data, sprites aprovados e areas de toque
intactos. Fundo escuro com profundidade (sem veu rosa),
HUD fino estilo video, controles translucidos com rotulo
embaixo, combo com corte vermelho, efeitos menores,
fonte condensada de arcade."""
from pathlib import Path
import sys

KT = Path(__file__).resolve().parent.parent / \
    "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
s = KT.read_text()
falhas = []

def troca(velho, novo, nome, vezes=1):
    global s
    n = s.count(velho)
    if n != vezes:
        falhas.append(f"{nome}: achei {n}, esperava {vezes}")
        return
    s = s.replace(velho, novo)

# ---------- fonte de arcade (menus + HUD) ----------
troca("""        p.typeface = if (negrito) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
        p.setShadowLayer(4f, 2f, 2f, Color.BLACK)""",
"""        // 2026-12-22 fonte condensada de arcade (video/menus):
        // letras altas e estreitas, sombra curta e firme
        p.typeface = if (negrito) FONTE_ARCADE else Typeface.DEFAULT
        p.setShadowLayer(3f, 1.5f, 1.5f, Color.BLACK)""", "fonte texto")
troca("""    private val VW = 960f""",
"""    private val FONTE_ARCADE: Typeface =
        Typeface.create("sans-serif-condensed", Typeface.BOLD)
    private val VW = 960f""", "fonte arcade val")

# ---------- fundo: cor assada escura/profunda ----------
troca("""            matriz.setSaturation(1.14f)
            val escurece = android.graphics.ColorMatrix(floatArrayOf(
                0.97f, 0f, 0f, 0f, 7f, 0f, 0.93f, 0f, 0f, 0f,
                0f, 0f, 1.10f, 0f, 15f, 0f, 0f, 0f, 1f, 0f))""",
"""            // 2026-12-22 (2a rodada): o video e ESCURO com
            // profundidade -- nada de veu rosa lavando o
            // palco. Usina escurece de verdade e o roxo
            // fica no acento; lutador le opaco por cima.
            matriz.setSaturation(if (cenario == 2) 1.06f else 1.10f)
            val escurece = if (cenario == 2)
                android.graphics.ColorMatrix(floatArrayOf(
                    0.74f, 0f, 0f, 0f, -6f, 0f, 0.68f, 0f, 0f, -8f,
                    0f, 0f, 0.92f, 0f, 2f, 0f, 0f, 0f, 1f, 0f))
            else android.graphics.ColorMatrix(floatArrayOf(
                0.90f, 0f, 0f, 0f, 0f, 0f, 0.87f, 0f, 0f, -2f,
                0f, 0f, 1.02f, 0f, 6f, 0f, 0f, 0f, 1f, 0f))""", "cor cenario")

# veu/feixe/pocao/piso bem mais contidos
troca("Color.argb(46, 6, 3, 16), Color.argb(6, 6, 3, 16),",
      "Color.argb(88, 4, 2, 12), Color.argb(18, 4, 2, 12),", "veu usina")
troca("Color.argb(34, corLuz[0], corLuz[1], corLuz[2]),",
      "Color.argb(15, corLuz[0], corLuz[1], corLuz[2]),", "feixe")
troca("p.color = Color.argb(22, corLuz[0], corLuz[1], corLuz[2])",
      "p.color = Color.argb(10, corLuz[0], corLuz[1], corLuz[2])", "pocao")
troca("Color.argb(46, 255, 255, 255),",
      "Color.argb(16, 255, 255, 255),", "brilho piso")
troca("""                Color.argb(150, 4, 2, 12), Color.argb(0, 4, 2, 12),""",
      """                Color.argb(96, 4, 2, 12), Color.argb(0, 4, 2, 12),""", "faixa hud")
troca("c.drawRect(0f, 0f, VW, 104f, p)", "c.drawRect(0f, 0f, VW, 84f, p)", "faixa hud alt")
# halo atras do lutador contido
troca("p.color = Color.argb(20, 255, 196, 120)",
      "p.color = Color.argb(11, 255, 196, 120)", "halo quente")
troca("p.color = Color.argb(14, 216, 140, 255)",
      "p.color = Color.argb(8, 216, 140, 255)", "halo roxo")

# ---------- luz neon do palco: sem lavar ----------
troca("else -> Color.argb(30, 124, 42, 205)",
      "else -> Color.argb(10, 124, 42, 205)", "veu neon")
troca("p.color = Color.argb(16 - k * 3,",
      "p.color = Color.argb(8 - k * 2,", "brilho lateral")
troca("""                p.color = Color.argb(
                    ((34 - camada * 8) * pulso).toInt()""",
"""                p.color = Color.argb(
                    ((18 - camada * 5) * pulso).toInt()""", "tubo neon halo")
troca("""            p.color = Color.argb((210 * pulso).toInt()
                .coerceIn(0, 255), 245, 240, 255)
            retTemp.set(x - 2.5f, 104f, x + 2.5f, CHAO - 26f)""",
"""            p.color = Color.argb((150 * pulso).toInt()
                .coerceIn(0, 255), 245, 240, 255)
            retTemp.set(x - 1.6f, 104f, x + 1.6f, CHAO - 26f)""", "tubo neon nucleo")
troca("p.color = Color.argb((20 * pulso).toInt()",
      "p.color = Color.argb((9 * pulso).toInt()", "cone luminaria")
troca("""        p.color = Color.argb((120 * pulso).toInt()
            .coerceIn(0, 255), nr, ng, nb)
        c.drawRect(0f, CHAO + 13f, VW, CHAO + 16f, p)
        p.color = Color.argb((46 * pulso).toInt()""",
"""        p.color = Color.argb((70 * pulso).toInt()
            .coerceIn(0, 255), nr, ng, nb)
        c.drawRect(0f, CHAO + 13f, VW, CHAO + 15f, p)
        p.color = Color.argb((26 * pulso).toInt()""", "filete piso")
troca("""            val x0 = if (lado == 0) 0f else VW - 26f
            p.color = Color.argb(168, 6, 3, 14)
            c.drawRect(x0, 0f, x0 + 26f, VH, p)""",
"""            val x0 = if (lado == 0) 0f else VW - 34f
            p.color = Color.argb(205, 5, 2, 12)
            c.drawRect(x0, 0f, x0 + 34f, VH, p)""", "pilar frente")
troca("c.drawRect(if (lado == 0) 26f else VW - 29f, 0f,\n                if (lado == 0) 29f else VW - 26f, VH, p)",
      "c.drawRect(if (lado == 0) 34f else VW - 36f, 0f,\n                if (lado == 0) 36f else VW - 34f, VH, p)", "pilar filete")

# ---------- Usina viva: menos cartoon, plateia baixa ----------
troca("""        for (lado in 0..1) {
            val bx = (if (lado == 0) 152f else VW - 152f) + dx * 1.8f
            desenharBarrilUsina(c, bx, CHAO, 56f, 78f, t, lado * 2.9f)
            desenharBarrilUsina(c, bx + if (lado == 0) 44f else -44f,
                CHAO, 42f, 58f, t, lado * 1.7f + 1f)
        }""",
"""        // Barris so nas bordas, menores e escuros: detalhe
        // de usina sem competir com quem luta no miolo
        for (lado in 0..1) {
            val bx = (if (lado == 0) 84f else VW - 84f) + dx * 1.8f
            desenharBarrilUsina(c, bx, CHAO, 44f, 62f, t, lado * 2.9f)
        }""", "barris bordas")
troca("desenharReflexoUsina(c, bx, 46f, 250, 204, 21, t,",
      "desenharReflexoUsina(c, bx, 34f, 250, 204, 21, t,", "reflexo barril")
troca("""            val bx = (if (lado == 0) 152f else VW - 152f) + dx * 1.8f
            desenharReflexoUsina""",
"""            val bx = (if (lado == 0) 84f else VW - 84f) + dx * 1.8f
            desenharReflexoUsina""", "reflexo barril x")
troca("desenharReflexoUsina(c, 600f + dx * 1.3f, 300f, 190, 110, 255,",
      "desenharReflexoUsina(c, 600f + dx * 1.3f, 220f, 190, 110, 255,", "reflexo centro")
troca("p.color = Color.argb((150f * (1f - k / 8f)).toInt(), r, g, b)",
      "p.color = Color.argb((72f * (1f - k / 8f)).toInt(), r, g, b)", "reflexo alfa")
# faixa neon listrada do piso fora (video: piso limpo reflexivo)
import re
m = re.search(r"        // Faixa neon do piso.*?            fx \+= 72f\n        \}\n", s, re.S)
if not m:
    falhas.append("faixa neon piso: nao achei")
else:
    s = s[:m.start()] + \
        "        // 2026-12-22 sem faixa listrada no piso:\n" \
        "        // o video tem piso limpo e reflexivo.\n" + s[m.end():]
# plateia mais baixa/menor
troca("""            val n = if (fileira == 0) 11 else 9
            val r = if (fileira == 0) 15f else 20f
            val base = if (fileira == 0) VH + 38f else VH + 62f""",
"""            val n = if (fileira == 0) 11 else 9
            val r = if (fileira == 0) 12f else 16f
            val base = if (fileira == 0) VH + 52f else VH + 78f""", "plateia baixa")
troca("""                p.color = if (i % 2 == 0)
                    Color.argb(150, 190, 110, 255)
                else Color.argb(150, 250, 204, 21)""",
"""                p.color = if (i % 2 == 0)
                    Color.argb(90, 190, 110, 255)
                else Color.argb(90, 250, 204, 21)""", "plateia contorno")
# barril mais escuro, trevo gasto menor
troca("p.color = Color.rgb(26, 52, 38)", "p.color = Color.rgb(18, 34, 28)", "barril corpo")
troca("p.color = Color.rgb(44, 84, 56)", "p.color = Color.rgb(30, 56, 42)", "barril luz")
troca("""        desenharTrevoRadiacao(c, cx, y0 + alt * 0.52f, larg * 0.22f,
            Color.argb(205, 250, 204, 21), Color.rgb(18, 18, 14))""",
"""        desenharTrevoRadiacao(c, cx, y0 + alt * 0.52f, larg * 0.17f,
            Color.argb(150, 214, 172, 40), Color.rgb(18, 18, 14))""", "barril trevo")
# guindaste: zebrado gasto, barril pendurado menor/alto
troca("p.color = Color.argb(230, 250, 204, 21) // zebrado",
      "p.color = Color.argb(88, 196, 158, 44) // zebrado gasto", "guindaste zebrado")
troca("val ganchoY = 158f + abs(bal) * 0.25f",
      "val ganchoY = 110f + abs(bal) * 0.25f", "guindaste alto")
troca("desenharBarrilUsina(c, ganchoX, ganchoY + 66f, 46f, 52f, t, 2.2f)",
      "desenharBarrilUsina(c, ganchoX, ganchoY + 46f, 32f, 38f, t, 2.2f)", "guindaste barril")
troca("coresFeixeUsina = listOf(\n        Color.argb(15, 190, 110, 255), Color.argb(13, 255, 180, 90))",
      "coresFeixeUsina = listOf(\n        Color.argb(8, 190, 110, 255), Color.argb(7, 255, 180, 90))", "feixes usina")
troca("desenharFaiscasUsina(c, ganchoUsinaX, ganchoUsinaY + 8f,\n            t, 0.31f, 16)",
      "desenharFaiscasUsina(c, ganchoUsinaX, ganchoUsinaY + 8f,\n            t, 0.31f, 9)", "faiscas usina")

# ---------- HUD fino estilo video ----------
# indicadores de forma/% desligados por padrao (opcao continua)
troca("private var acessIndicadores = true",
      "private var acessIndicadores = false // 2026-12-22 HUD limpo do video; opcao liga", "indicadores padrao")
# vida mais fina e chapada
troca("val y0 = 10f; val y1 = 32f; val incl = 18f",
      "val y0 = 10f; val y1 = 29f; val incl = 18f", "vida fina")
troca("""        p.color = Color.argb(80, 255, 255, 255)
        if (esquerda) c.drawRect(x0, y0, x0 + larg * fracAtraso, y0 + 7f, p)
        else c.drawRect(x0 + larg * (1f - fracAtraso), y0, x0 + larg, y0 + 7f, p)
        p.color = Color.argb(60, 0, 0, 0)""",
"""        p.color = Color.argb(46, 255, 255, 255)
        if (esquerda) c.drawRect(x0, y0, x0 + larg * fracAtraso, y0 + 5f, p)
        else c.drawRect(x0 + larg * (1f - fracAtraso), y0, x0 + larg, y0 + 5f, p)
        p.color = Color.argb(42, 0, 0, 0)""", "vida brilho")
# guarda/tontura: filetes sem rotulo (medidor continua)
troca("""        // Rotulo discreto na ponta externa, com sombra
        val rx = if (esquerda) x0 + 5f else x0 + larg - 5f
        val alinh = if (esquerda) Paint.Align.LEFT
            else Paint.Align.RIGHT
        texto(c, "GUARDA", rx + 1f, y1 - 1.5f, 9.5f,
            Color.BLACK, alinh)
        texto(c, "GUARDA", rx, y1 - 2.5f, 9.5f,
            Color.WHITE, alinh)""",
"""        // 2026-12-22 sem rotulo GUARDA na tela (video nao
        // tem); o filete azul sob a vida e o medidor""", "guarda sem rotulo")
troca("""        // rotulo na ponta INTERNA (GUARDA fica na externa:
        // os dois nao se sobrepoem mais)
        val rx = if (esquerda) x0 + larg - 5f else x0 + 5f
        val alinh = if (esquerda) Paint.Align.RIGHT
            else Paint.Align.LEFT
        texto(c, "TONTURA", rx + 1f, y1 - 0.5f, 8f,
            Color.BLACK, alinh)
        texto(c, "TONTURA", rx, y1 - 1.5f, 8f,
            Color.WHITE, alinh)""",
"""        // 2026-12-22 sem rotulo TONTURA na tela (video);
        // filete amarelo sob a guarda e o medidor""", "tontura sem rotulo")
troca("val y0 = 38f; val y1 = 43f", "val y0 = 35f; val y1 = 39f", "guarda pos")
troca("val y0 = 45f; val y1 = 50f", "val y0 = 41f; val y1 = 45f", "tontura pos")
# retrato/nome/arcade como no video
troca("""        desenharRetrato(c, j1.def, j1.skin,
            RectF(24f, 56f, 72f, 104f), chefe = j1.assombrado,
            corMoldura = Color.rgb(250, 204, 21))
        desenharRetrato(c, j2.def, j2.skin,
            RectF(888f, 56f, 936f, 104f),""",
"""        desenharRetrato(c, j1.def, j1.skin,
            RectF(24f, 50f, 68f, 94f), chefe = j1.assombrado,
            corMoldura = Color.rgb(168, 85, 247))
        desenharRetrato(c, j2.def, j2.skin,
            RectF(892f, 50f, 936f, 94f),""", "retrato video")
troca("""            texto(c, nomeExibido(j1),
                80f + deslocContornoX[k],
                84f + deslocContornoY[k], 20f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2),
                880f + deslocContornoX[k],
                84f + deslocContornoY[k], 20f,
                Color.BLACK, Paint.Align.RIGHT)""",
"""            texto(c, nomeExibido(j1),
                76f + deslocContornoX[k],
                74f + deslocContornoY[k], 21f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2),
                884f + deslocContornoX[k],
                74f + deslocContornoY[k], 21f,
                Color.BLACK, Paint.Align.RIGHT)""", "nome contorno")
troca("""        texto(c, nomeExibido(j1), 80f, 84f, 20f, Color.WHITE,
            Paint.Align.LEFT)
        texto(c, nomeExibido(j2),
            880f, 84f, 20f, Color.WHITE, Paint.Align.RIGHT)""",
"""        texto(c, nomeExibido(j1), 76f, 74f, 21f, Color.WHITE,
            Paint.Align.LEFT)
        texto(c, nomeExibido(j2),
            884f, 74f, 21f, Color.WHITE, Paint.Align.RIGHT)""", "nome video")
troca("""            92f, 116f, 15f, Color.rgb(250,204,21), Paint.Align.LEFT)""",
"""            76f, 94f, 14f, Color.rgb(250,204,21), Paint.Align.LEFT)""", "arcade sob nome")
troca("""        if (ehEliminacao() && !attractAtivo) texto(c,
            rotuloFormato() + " · LUTA $round",
            480f, 122f, 15f, Color.rgb(250, 204, 21))""",
"""        // Formato/luta discreto sob o timer (video nao
        // polui o centro da luta com texto grande)
        if (ehEliminacao() && !attractAtivo && fase != 1) texto(c,
            rotuloFormato() + " · LUTA $round",
            480f, 104f, 13f, Color.argb(200, 250, 204, 21))""", "formato discreto")
# pausa sob o retrato direito, igual ao video
troca("""        if (!attractAtivo) {
            val r = RectF(464f, 60f, 496f, 90f)
            botoes["pausa"] = r
            caixa(c, r, Color.argb(150, 20, 10, 38),
                Color.rgb(139, 92, 246), 9f)
            texto(c, "II", 480f, 82f, 16f, Color.WHITE)
        }""",
"""        if (!attractAtivo) {
            // Pausa sob o retrato direito, igual ao video
            val r = RectF(896f, 100f, 932f, 130f)
            botoes["pausa"] = r
            caixa(c, r, Color.argb(150, 20, 10, 38),
                Color.rgb(139, 92, 246), 8f)
            texto(c, "II", 914f, 122f, 16f, Color.WHITE)
        }""", "pausa video")
# energia fina com rotulo fora da barra
troca("val y0 = 504f; val y1 = 528f; val incl = 12f",
      "val y0 = 510f; val y1 = 528f; val incl = 12f", "energia fina")
troca("""        p.color = Color.argb(110, 255, 255, 255)
        c.drawRect(x0, y0, x0 + larg, y0 + 7f, p)""",
"""        p.color = Color.argb(64, 255, 255, 255)
        c.drawRect(x0, y0, x0 + larg, y0 + 5f, p)""", "energia brilho")
troca("""        val stocks = (l.energia / 30f).toInt().coerceIn(0, 3)
        val rotulo = "ENERGIA" + if (stocks > 0) "  x$stocks" else ""
        val rx = if (esquerda) x0 + 8f else x0 + larg - 8f
        val alinh = if (esquerda) Paint.Align.LEFT else Paint.Align.RIGHT
        texto(c, rotulo, rx + 1.5f, 521.5f, 15f, Color.BLACK, alinh)
        texto(c, rotulo, rx, 520f, 15f,
            Color.rgb(210, 240, 255), alinh)""",
"""        val stocks = (l.energia / 30f).toInt().coerceIn(0, 3)
        val rotulo = "ENERGIA" + if (stocks > 0) " x$stocks" else ""
        // Rotulo fora/acima da barra fina, igual ao video
        val rx = if (esquerda) x0 else x0 + larg
        val alinh = if (esquerda) Paint.Align.LEFT else Paint.Align.RIGHT
        texto(c, rotulo, rx + 1.5f, 506.5f, 13f, Color.BLACK, alinh)
        texto(c, rotulo, rx, 505f, 13f,
            Color.rgb(210, 240, 255), alinh)""", "energia rotulo")

# ---------- combo estilo video: corte vermelho ----------
troca("""        val cx = if (comboLado == 0 && !desafiosAtivo)
            196f else 764f
        val topo = if (ehEliminacao()) 214f else 188f""",
"""        val cx = if (comboLado == 0 && !desafiosAtivo)
            168f else 792f
        val topo = if (ehEliminacao()) 196f else 176f""", "combo pos")
troca("""        c.translate(cx, topo)
        c.skew(-0.16f, 0f) // inclinacao de arcade
        c.scale(escalaPop, escalaPop)
        textoContornoSelecao(c, "COMBINAÇÃO DE", 0f, 0f, 30f,
            Color.WHITE, Color.rgb(120, 40, 0))
        textoContornoSelecao(c, "$comboHits GOLPES!", 0f, 52f,
            54f, Color.rgb(250, 204, 21), Color.rgb(153, 27, 27))""",
"""        c.translate(cx, topo)
        c.skew(-0.16f, 0f) // inclinacao de arcade
        c.scale(escalaPop, escalaPop)
        // Corte vermelho atras, igual ao "5 HITS!" do video
        caminhoTemp.reset()
        caminhoTemp.moveTo(-118f, 18f)
        caminhoTemp.lineTo(96f, 10f)
        caminhoTemp.lineTo(132f, 26f)
        caminhoTemp.lineTo(88f, 34f)
        caminhoTemp.lineTo(-96f, 44f)
        caminhoTemp.lineTo(-132f, 32f)
        caminhoTemp.close()
        p.style = Paint.Style.FILL
        p.color = Color.argb(215, 185, 18, 18)
        c.drawPath(caminhoTemp, p)
        textoContornoSelecao(c, "COMBINAÇÃO DE", 0f, 0f, 24f,
            Color.WHITE, Color.rgb(120, 40, 0))
        textoContornoSelecao(c, "$comboHits GOLPES!", 0f, 46f,
            52f, Color.rgb(250, 204, 21), Color.rgb(153, 27, 27))""", "combo corte")

# avisos menores, sem dominar o centro
s = s.replace("34f + 8f * (", "26f + 6f * (")
# (contagem conferida no teste)

# ---------- controles estilo video ----------
troca("""        texto(c, rotulo, cx, cy + 5f, if (rotulo.length > 5) 12.5f else 14f, Color.WHITE)""",
"""        // Rotulo EMBAIXO do circulo, igual ao video
        texto(c, rotulo, cx, cy + raio + 16f,
            if (rotulo.length > 5) 12.5f else 14f, Color.WHITE)""", "botao rotulo embaixo")
troca("""        p.color = if (ativo) cor else Color.argb(62, 20, 10, 38)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(165, Color.red(cor), Color.green(cor),
            Color.blue(cor))""",
"""        p.color = if (ativo) cor else Color.argb(46, 10, 6, 24)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f
        p.color = Color.argb(215, Color.red(cor), Color.green(cor),
            Color.blue(cor))""", "botao translucido")
troca("""        p.color = Color.argb(if (ativo) 80 else 38, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.34f, p)""",
"""        p.color = Color.argb(if (ativo) 60 else 22, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.30f, p)""", "botao brilho")
# direcional: 4 quadrados separados + miolo (video), toque igual
m = re.search(r"        val cruz = Path\(\)\.apply \{.*?        c\.restore\(\)\n    \}\n\n    private fun botaoRedondo", s, re.S)
if not m:
    falhas.append("direcional: nao achei bloco")
else:
    novo = """        // 2026-12-22 quatro quadrados separados + miolo
        // redondo, igual ao video (area de toque intacta)
        val casas = arrayOf(
            floatArrayOf(91f, 319f), floatArrayOf(91f, 431f),
            floatArrayOf(35f, 375f), floatArrayOf(147f, 375f))
        val dirsCasa = arrayOf("cima", "baixo", "esq", "dir")
        for (i in 0..3) {
            val hx = casas[i][0]; val hy = casas[i][1]
            retTemp.set(hx, hy + 4f, hx + 58f, hy + 62f)
            p.style = Paint.Style.FILL
            p.color = Color.argb(90, 0, 0, 0)
            c.drawRoundRect(retTemp, 9f, 9f, p)
            retTemp.set(hx, hy, hx + 58f, hy + 58f)
            p.color = if (apertados.contains(dirsCasa[i]))
                Color.argb(190, 109, 40, 217)
            else Color.argb(52, 16, 8, 34)
            c.drawRoundRect(retTemp, 9f, 9f, p)
            p.style = Paint.Style.STROKE; p.strokeWidth = 3f
            p.color = Color.argb(200, 168, 85, 247)
            c.drawRoundRect(retTemp, 9f, 9f, p)
            p.style = Paint.Style.FILL
        }
        p.color = Color.argb(120, 46, 16, 101)
        c.drawCircle(120f, 404f, 23f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(210, 190, 130, 255)
        c.drawCircle(120f, 404f, 23f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(90, 255, 255, 255)
        c.drawCircle(112f, 396f, 6f, p)
        val seta = Color.argb(225, 255, 255, 255)
        texto(c, "▲", 120f, 360f, 26f, seta)
        texto(c, "▼", 120f, 472f, 26f, seta)
        texto(c, "◀", 64f, 416f, 26f, seta)
        texto(c, "▶", 176f, 416f, 26f, seta)
        c.restore()
    }

    private fun botaoRedondo"""
    s = s[:m.start()] + novo + s[m.end():]

# ---------- efeitos profissionais contidos ----------
troca("""                    val comp = (abs(e.vx) * 0.11f).coerceIn(34f, 118f)""",
      """                    val comp = (abs(e.vx) * 0.08f).coerceIn(26f, 84f)""", "speedline comp")
troca("""                    p.color = Color.argb((150 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.drawPath(cunha, p)""",
"""                    p.color = Color.argb((92 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.drawPath(cunha, p)""", "speedline alfa")
troca("for (i in 0 until 7) {\n                        val ang = -0.95f + i * 0.30f +",
      "for (i in 0 until 5) {\n                        val ang = -0.72f + i * 0.34f +", "lascas qtd")
troca("""                        val comp = esc * (1.5f +
                            0.9f * abs(sin(semente * 1.7f + i * 1.31f))) *
                            (0.55f + prog * 0.85f)
                        val larg = esc * 0.16f *
                            (1f - abs(i - 3) * 0.13f)""",
"""                        val comp = esc * (1.05f +
                            0.55f * abs(sin(semente * 1.7f + i * 1.31f))) *
                            (0.55f + prog * 0.70f)
                        val larg = esc * 0.11f *
                            (1f - abs(i - 2) * 0.13f)""", "lascas tam")
troca("""                        p.color = Color.argb((225 * frac).toInt(),
                            Color.red(e.cor), Color.green(e.cor),
                            Color.blue(e.cor))
                        c.drawPath(lasca, p)""",
"""                        p.color = Color.argb((190 * frac).toInt(),
                            Color.red(e.cor), Color.green(e.cor),
                            Color.blue(e.cor))
                        c.drawPath(lasca, p)""", "lascas alfa")
troca("""                    p.color = Color.argb((130 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.save()""",
"""                    p.color = Color.argb((86 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.save()""", "anel choque alfa")
# particulas mais finas
troca("p.strokeWidth = 3.4f * (0.45f + 0.55f * fracP)",
      "p.strokeWidth = 2.4f * (0.45f + 0.55f * fracP)", "particula grossura")
# ambiente frente discreto
troca("val alfa = (if (frente) 26 else 70) +",
      "val alfa = (if (frente) 14 else 44) +", "ambiente alfa")
troca("p.color = Color.argb((40 * (1f - ciclo)).toInt(),",
      "p.color = Color.argb((20 * (1f - ciclo)).toInt(),", "fumaca bordas")
# reflexo do lutador mais presente (piso do video), fantasma menor
troca("val forcaRef = 0.15f * (1f - l.y / 130f) // sutil (0.25.0)",
      "val forcaRef = 0.30f * (1f - l.y / 130f) // 2026-12-22 piso reflexivo do video", "reflexo lutador")
troca("0f, 0f, 0f, 0.35f * min(1f, reacaoInt), 0f)))",
      "0f, 0f, 0f, 0.17f * min(1f, reacaoInt), 0f)))", "fantasma reacao")

# ---------- ajustes depois da 1a captura video2 ----------
troca('"op_acess_indicadores", true)',
      '"op_acess_indicadores", false) // HUD limpo do video',
      "indicadores pref padrao")
troca("acessIndicadores = true\n                                acessContraste = false",
      "acessIndicadores = false\n                                acessContraste = false",
      "indicadores restaurar")
troca("if ((i + fileira) % 4 == 1) { // chifrinho pro alto",
      "if (false) { // 2026-12-22 sem bracinhos soltos na plateia",
      "plateia sem bracinhos")
troca("""        p.color = corGuarda
        if (esquerda) c.drawRect(x0, y0, x0 + larg * frac, y1, p)""",
"""        p.color = (170 shl 24) or (corGuarda and 0x00FFFFFF)
        if (esquerda) c.drawRect(x0, y0, x0 + larg * frac, y1, p)""",
      "guarda translucida")


if falhas:
    print("FALHAS:")
    for f in falhas: print(" -", f)
    sys.exit(1)
KT.write_text(s)
print("OK visual video2 aplicado")
