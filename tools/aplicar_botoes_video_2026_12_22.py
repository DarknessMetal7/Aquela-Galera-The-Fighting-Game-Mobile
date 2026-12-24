#!/usr/bin/env python3
"""Botoes igual ao video (2026-12-22, junto da 0.164.0).

Feedback comparando o video: botoes mapeados nao estavam
assim. No video: SOCO vermelho, CHUTE azul, ESPECIAL roxo
em fileira no canto direito e TAUNT dourado no canto
direito (nao no meio embaixo); direcional de 4 quadrados
roxos + bola central. Pedido dele: direcional mais acima
e mais pra direita, ainda na parte esquerda.
Centro (120,404) -> (168,372); toque acompanha o desenho.
Efeito de impacto ganha estrela amarela igual ao video.
Sem tocar gameplay/save/PvP (so posicao/visual do toque).
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT_PATH = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
           "guigofighters/MainActivity.kt")
README = RAIZ / "README.md"


def trocar(src, velho, novo, nome):
    assert velho in src, nome
    return src.replace(velho, novo, 1)


def main():
    src = KT_PATH.read_text(encoding="utf-8")
    if "floatArrayOf(906f, 440f, 32f)" in src:
        print("ja aplicado; nada a fazer")
        return

    src = trocar(src, '''    private val nomesPosicoesToque = arrayOf(
        "1ª da fileira", "2ª da fileira",
        "3ª da fileira", "centro embaixo")''',
        '''    private val nomesPosicoesToque = arrayOf(
        "1ª da fileira", "2ª da fileira",
        "3ª da fileira", "4ª da fileira (canto direito)")''',
        "nomes posicoes")

    src = trocar(src, """        val posicoes = arrayOf(
            floatArrayOf(706f, 438f, 32f),
            floatArrayOf(802f, 438f, 32f),
            floatArrayOf(898f, 438f, 32f),
            floatArrayOf(480f, 468f, 28f))""",
        """        // 2026-12-22 fileira igual ao video: SOCO/CHUTE/
        // ESPECIAL/TAUNT no canto direito (TAUNT dourado
        // saiu do meio embaixo, onde nao estava no video)
        val posicoes = arrayOf(
            floatArrayOf(664f, 440f, 34f),
            floatArrayOf(748f, 440f, 34f),
            floatArrayOf(832f, 440f, 34f),
            floatArrayOf(906f, 440f, 32f))""", "posicoes botoes")
    src = trocar(src, """            // Margem de toque compensa o desenho menor:
            // acao 32+17=49, taunt 28+15=43 (iguais a antes)
            val margem = if (pos[2] < 32f) 15f else 17f""",
        """            // Margem curta: fileira de 4 sem sobrepor o
            // toque do vizinho (alvo de ~80px, intuitivo)
            val margem = 6f""", "margem botoes")

    # direcional mais acima e mais pra direita (parte esquerda)
    src = trocar(src, """        // Cruz desenhada a 82% e mais transparente
        // (2026-12-22, video), centro (120,404); a area de
        // toque (botoes/pontoNoDirecional/atualizarDirecional)
        // segue EXATAMENTE a antiga.
        botoes["direcional"] = RectF(21f, 295f, 219f, 493f)
        c.save()
        c.translate(120f, 404f)
        c.scale(0.82f, 0.82f)
        c.translate(-120f, -404f)
        // 2026-12-22 quatro quadrados separados + miolo
        // redondo, igual ao video (area de toque intacta)
        val casas = arrayOf(
            floatArrayOf(91f, 319f), floatArrayOf(91f, 431f),
            floatArrayOf(35f, 375f), floatArrayOf(147f, 375f))""",
        """        // 2026-12-22 centro (168,372): mais acima e mais
        // pra direita que o antigo (120,404), ainda na
        // parte esquerda, igual ao pedido comparando o
        // video; desenho E area de toque andam juntos
        botoes["direcional"] = RectF(69f, 263f, 267f, 461f)
        c.save()
        c.translate(168f, 372f)
        c.scale(0.82f, 0.82f)
        c.translate(-168f, -372f)
        // quatro quadrados roxos separados + bola central,
        // igual ao video
        val casas = arrayOf(
            floatArrayOf(139f, 287f), floatArrayOf(139f, 399f),
            floatArrayOf(83f, 343f), floatArrayOf(195f, 343f))""",
        "direcional centro")
    src = trocar(src, """            p.color = if (apertados.contains(dirsCasa[i]))
                Color.argb(190, 109, 40, 217)
            else Color.argb(52, 16, 8, 34)""",
        """            p.color = if (apertados.contains(dirsCasa[i]))
                Color.argb(225, 124, 58, 237)
            else Color.argb(66, 16, 8, 34)""", "casa apertada")
    src = trocar(src, """        p.color = Color.argb(120, 46, 16, 101)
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
        texto(c, "▶", 176f, 416f, 26f, seta)""",
        """        // Bola central roxa que ACOMPANHA a direcao
        // segurada (retorno visual intuitivo, igual ao
        // video onde a bola roxa anda com o dedo)
        val bolaX = 168f + (if (apertados.contains("dir")) 11f
            else if (apertados.contains("esq")) -11f else 0f)
        val bolaY = 372f + (if (apertados.contains("baixo")) 11f
            else if (apertados.contains("cima")) -11f else 0f)
        p.color = Color.argb(200, 109, 40, 217)
        c.drawCircle(bolaX, bolaY, 23f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(230, 216, 180, 254)
        c.drawCircle(bolaX, bolaY, 23f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(150, 255, 255, 255)
        c.drawCircle(bolaX - 8f, bolaY - 8f, 6f, p)
        val seta = Color.argb(235, 255, 255, 255)
        texto(c, "▲", 168f, 328f, 26f, seta)
        texto(c, "▼", 168f, 440f, 26f, seta)
        texto(c, "◀", 112f, 384f, 26f, seta)
        texto(c, "▶", 224f, 384f, 26f, seta)""", "bola direcional")
    src = trocar(src, """    private fun pontoNoDirecional(x: Float, y: Float): Boolean =
        (x in 87f..153f && y in 295f..493f) || (x in 21f..219f && y in 361f..427f)""",
        """    private fun pontoNoDirecional(x: Float, y: Float): Boolean =
        (x in 135f..201f && y in 263f..461f) || (x in 69f..267f && y in 329f..395f)""",
        "ponto direcional")
    src = trocar(src, """        if (x in -10f..250f && y in 264f..524f) {
            val dx = x - 120f
            val dy = y - 404f""",
        """        if (x in 38f..298f && y in 232f..492f) {
            val dx = x - 168f
            val dy = y - 372f""", "atualizar direcional")

    # botao redondo igual ao video: aro colorido forte,
    # miolo escuro translucido, apertado acende + onda
    src = trocar(src, """        val ativo = apertados.contains(nome) || ponteiros.containsValue(nome)
        // Sombra, aro colorido e miolo translucido (apertado acende)
        p.style = Paint.Style.FILL; p.color = Color.argb(100, 0, 0, 0)
        c.drawCircle(cx, cy + 4f, raio, p)
        p.color = if (ativo) cor else Color.argb(46, 10, 6, 24)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f
        p.color = Color.argb(215, Color.red(cor), Color.green(cor),
            Color.blue(cor))
        c.drawCircle(cx, cy, raio - 2f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(if (ativo) 60 else 22, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.30f, p)
        // Rotulo EMBAIXO do circulo, igual ao video
        texto(c, rotulo, cx, cy + raio + 16f,
            if (rotulo.length > 5) 12.5f else 14f, Color.WHITE)""",
        """        val ativo = apertados.contains(nome) || ponteiros.containsValue(nome)
        // Igual ao video: miolo escuro translucido, aro
        // colorido forte; apertado acende na cor e solta
        // uma onda (retorno intuitivo do toque)
        p.style = Paint.Style.FILL; p.color = Color.argb(110, 0, 0, 0)
        c.drawCircle(cx, cy + 4f, raio, p)
        if (ativo) {
            val onda = (tempoGlobal * 2.2f) % 1f
            p.style = Paint.Style.STROKE
            p.strokeWidth = 3f * (1f - onda) + 0.5f
            p.color = Color.argb(((1f - onda) * 190f).toInt(),
                Color.red(cor), Color.green(cor), Color.blue(cor))
            c.drawCircle(cx, cy, raio + 3f + onda * 13f, p)
            p.style = Paint.Style.FILL
        }
        p.color = if (ativo) Color.argb(215, Color.red(cor),
            Color.green(cor), Color.blue(cor))
            else Color.argb(88, 10, 6, 24)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 4.5f
        p.color = cor
        c.drawCircle(cx, cy, raio - 2f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(if (ativo) 70 else 26, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.30f, p)
        // Rotulo EMBAIXO do circulo com sombra, igual ao video
        val tamRotulo = if (rotulo.length > 5) 13f else 14.5f
        texto(c, rotulo, cx + 1.5f, cy + raio + 17.5f,
            tamRotulo, Color.BLACK)
        texto(c, rotulo, cx, cy + raio + 16f,
            tamRotulo, Color.WHITE)""", "botao video")

    # impacto: estrela amarela de raios igual ao video
    src = trocar(src, """                    // Lente branca alongada (nucleo quente)""",
        """                    // Estrela amarela de impacto igual ao
                    // video: raios afilados atras da lente
                    for (i in 0 until 8) {
                        val angR = i * 0.7854f +
                            sin(semente + i * 1.93f) * 0.22f
                        val compR = esc * (1.5f +
                            0.7f * abs(sin(semente + i * 2.71f))) *
                            (0.5f + prog * 0.8f)
                        val largR = esc * 0.10f
                        val pxR = cos(angR); val pyR = sin(angR)
                        val raioE = caminhoTemp; raioE.reset()
                        raioE.moveTo(e.x + pxR * compR,
                            e.y + pyR * compR)
                        raioE.lineTo(e.x - pyR * largR,
                            e.y + pxR * largR)
                        raioE.lineTo(e.x + pyR * largR,
                            e.y - pxR * largR)
                        raioE.close()
                        p.color = Color.argb((215 * frac).toInt(),
                            250, 204, 21)
                        c.drawPath(raioE, p)
                    }
                    // Lente branca alongada (nucleo quente)""",
        "estrela impacto")

    KT_PATH.write_text(src, encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    ancora = "Sem Java/Kotlin local: não "
    assert ancora in readme
    readme = readme.replace(ancora,
        "Botões igual ao vídeo (mesma 0.164.0): fileira "
        "SOCO/GARRA vermelho · CHUTE azul · ESPECIAL roxo · "
        "TAUNT dourado no canto direito (saiu do meio embaixo), "
        "aro colorido forte, apertado acende com onda; "
        "direcional de 4 quadrados roxos + bola central que "
        "acompanha a direção, centro (120,404)→(168,372), mais "
        "acima e mais pra direita ainda na parte esquerda, "
        "toque acompanhando o desenho; impacto ganha estrela "
        "amarela de raios igual ao vídeo. Sem Java/Kotlin local: não ",
        1)
    README.write_text(readme, encoding="utf-8")
    print("aplicado: botoes do video + direcional + estrela")


if __name__ == "__main__":
    main()
