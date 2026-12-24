#!/usr/bin/env python3
"""Parte 2 do passe visual/fluidez Mobile 2026-12-21.

Camera/sombra/lutadores interpolados e suaves, combo grande
pt-BR, sprite com filtro+mipmap, faixas 18->10 sem alocacao,
rastros/ambiente/projeteis/HUD sem objeto novo por quadro e
vinheta de vida baixa em cache. Ver parte 1 pro contexto.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ALVO = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
src = ALVO.read_text(encoding="utf-8")


def trocar(velho: str, novo: str, n: int = 1) -> None:
    global src
    achou = src.count(velho)
    assert achou == n, f"esperado {n}, achou {achou}: {velho[:90]!r}"
    src = src.replace(velho, novo)


# ---------- luta: camera suave + sombra em cache + posicao visual ----------
trocar(
    """        val camOffX = ((cameraMeio - 480f) * 0.62f / 3f)
            .roundToInt() * 3f
""",
    """        // Camera subpixel interpolada (2026-12-21: sem o
        // degrau de 3px que fazia o palco pular atras da luta)
        val camOffX = (cameraVisual() - 480f) * 0.62f
""",
)
trocar(
    """        for (l in listOf(j1, j2)) {
            if (superSumido(l)) continue // 0.69.0 sumiu
            val alt = min(1f, l.y / 260f)
            val contato = if (l.puloPreT > 0f || l.pousoT > 0f) 1.12f else 1f
            val larg = 88f * (1f - alt * 0.52f) * contato *
                l.def.alturaEscala
            val alfaCentro = (168 - alt * 118).toInt()
            c.save()
            c.translate(l.x, CHAO + 3f)
            c.scale(1f, 0.16f)
            p.shader = android.graphics.RadialGradient(
                0f, 0f, larg,
                intArrayOf(
                    Color.argb(alfaCentro, 0, 0, 0),
                    Color.argb((alfaCentro * 0.55f).toInt(), 0, 0, 0),
                    Color.argb(0, 0, 0, 0)),
                floatArrayOf(0f, 0.55f, 1f),
                android.graphics.Shader.TileMode.CLAMP)
            c.drawCircle(0f, 0f, larg, p)
            c.restore()
            p.shader = null
            p.color = Color.argb((20 - alt * 14).toInt().coerceAtLeast(0),
                Color.red(l.def.aura), Color.green(l.def.aura),
                Color.blue(l.def.aura))
            c.drawOval(RectF(l.x - larg * 1.35f, CHAO - 10f,
                l.x + larg * 1.35f, CHAO + 16f), p)
        }
""",
    """        desenharSombraContato(c, j1)
        desenharSombraContato(c, j2)
""",
)
# helper da sombra antes de desenharLuta
trocar(
    """    private fun desenharLuta(c: Canvas) {
""",
    """    /** Sombra de contato que encolhe/clareia com a altura do
     *  pulo, gradiente unitario em cache escalado no desenho
     *  (2026-12-21: antes RadialGradient+RectF+listOf novos
     *  por lutador a cada quadro). Posicao visual interpolada. */
    private fun desenharSombraContato(c: Canvas, l: Lutador) {
        if (superSumido(l)) return // 0.69.0 sumiu
        val xv = xVisual(l)
        val alt = min(1f, yVisual(l) / 260f)
        val contato = if (l.puloPreT > 0f ||
            l.pousoT > 0f) 1.12f else 1f
        val larg = 88f * (1f - alt * 0.52f) * contato *
            l.def.alturaEscala
        if (gradSombraContato == null) gradSombraContato =
            android.graphics.RadialGradient(0f, 0f, 1f,
                intArrayOf(Color.argb(255, 0, 0, 0),
                    Color.argb(140, 0, 0, 0),
                    Color.argb(0, 0, 0, 0)),
                floatArrayOf(0f, 0.55f, 1f),
                android.graphics.Shader.TileMode.CLAMP)
        c.save()
        c.translate(xv, CHAO + 3f)
        c.scale(larg, larg * 0.16f)
        p.shader = gradSombraContato
        p.alpha = (168 - alt * 118).toInt().coerceIn(0, 255)
        c.drawCircle(0f, 0f, 1f, p)
        c.restore()
        p.shader = null
        p.alpha = 255
        p.color = Color.argb((20 - alt * 14).toInt()
            .coerceAtLeast(0), Color.red(l.def.aura),
            Color.green(l.def.aura), Color.blue(l.def.aura))
        retTemp.set(xv - larg * 1.35f, CHAO - 10f,
            xv + larg * 1.35f, CHAO + 16f)
        c.drawOval(retTemp, p)
    }

    private fun desenharLuta(c: Canvas) {
""",
)
trocar(
    """        desenharLutador(c, j2, j2.x, CHAO - j2.y, j2.virado, 1f,
            reflexo = true)
        desenharLutador(c, j1, j1.x, CHAO - j1.y, j1.virado, 1f,
            reflexo = true)
""",
    """        desenharLutador(c, j2, xVisual(j2),
            CHAO - yVisual(j2), j2.virado, 1f, reflexo = true)
        desenharLutador(c, j1, xVisual(j1),
            CHAO - yVisual(j1), j1.virado, 1f, reflexo = true)
""",
)
# marcador de espelho sem Path/RectF/listOf por quadro
trocar(
    """        for ((i, l) in listOf(j1, j2).withIndex()) {
            if (superSumido(l)) continue
            val cx = l.x.coerceIn(42f, 918f)
            val cor = if (i == 0) Color.rgb(56, 189, 248)
                else Color.rgb(248, 113, 113)
            val tri = Path()
            tri.moveTo(cx - 9f, CHAO + 6f)
            tri.lineTo(cx + 9f, CHAO + 6f)
            tri.lineTo(cx, CHAO - 4f)
            tri.close()
            p.style = Paint.Style.FILL; p.color = cor
            c.drawPath(tri, p)
            caixa(c, RectF(cx - 26f, CHAO + 6f,
                cx + 26f, CHAO + 32f),
                Color.argb(215, 8, 2, 20), cor, 8f)
            texto(c, if (i == 0) "J1" else "J2", cx,
                CHAO + 26f, 19f, cor)
        }
""",
    """        for (i in 0..1) {
            val l = if (i == 0) j1 else j2
            if (superSumido(l)) continue
            val cx = xVisual(l).coerceIn(42f, 918f)
            val cor = if (i == 0) Color.rgb(56, 189, 248)
                else Color.rgb(248, 113, 113)
            caminhoTemp.reset()
            caminhoTemp.moveTo(cx - 9f, CHAO + 6f)
            caminhoTemp.lineTo(cx + 9f, CHAO + 6f)
            caminhoTemp.lineTo(cx, CHAO - 4f)
            caminhoTemp.close()
            p.style = Paint.Style.FILL; p.color = cor
            c.drawPath(caminhoTemp, p)
            retTemp.set(cx - 26f, CHAO + 6f,
                cx + 26f, CHAO + 32f)
            caixa(c, retTemp, Color.argb(215, 8, 2, 20), cor, 8f)
            texto(c, if (i == 0) "J1" else "J2", cx,
                CHAO + 26f, 19f, cor)
        }
""",
)

# ---------- vinheta de vida baixa em cache ----------
trocar(
    """            val vinhetaVida = android.graphics.RadialGradient(
                480f, 270f, 540f, Color.argb(0, 180, 0, 0),
                Color.argb(((52 + pulsoVida * 46) *
                    if (acessFlash == 2) 0.45f else 1f)
                    .toInt(), 180, 0, 0),
                android.graphics.Shader.TileMode.CLAMP)
            p.shader = vinhetaVida
            c.drawRect(0f, 0f, VW, VH, p)
            p.shader = null
""",
    """            if (gradVinhetaVida == null) gradVinhetaVida =
                android.graphics.RadialGradient(
                    480f, 270f, 540f, Color.argb(0, 180, 0, 0),
                    Color.argb(255, 180, 0, 0),
                    android.graphics.Shader.TileMode.CLAMP)
            p.shader = gradVinhetaVida
            p.alpha = ((52 + pulsoVida * 46) *
                if (acessFlash == 2) 0.45f else 1f)
                .toInt().coerceIn(0, 255)
            c.drawRect(0f, 0f, VW, VH, p)
            p.shader = null
            p.alpha = 255
""",
)

# ---------- projeteis/ambiente/rastros sem alocacao por quadro ----------
trocar(
    """                p.color = Color.argb(90, 56, 189, 248)
                c.drawCircle(pr.x, cy, 39f, p)
                // Nota da rima/beat: cabeca oval, haste e bandeira
                p.color = Color.rgb(250, 204, 21)
                c.save(); c.rotate(-18f * dir, pr.x, cy)
                c.drawOval(RectF(pr.x - 20f, cy - 5f, pr.x + 17f, cy + 18f), p)
                c.restore()
                p.style = Paint.Style.STROKE; p.strokeWidth = 5f
                p.color = Color.rgb(56, 189, 248)
                c.drawLine(pr.x + dir * 11f, cy + 2f, pr.x + dir * 11f, cy - 34f, p)
                val bandeira = Path()
                bandeira.moveTo(pr.x + dir * 11f, cy - 34f)
                bandeira.quadTo(pr.x + dir * 30f, cy - 28f, pr.x + dir * 26f, cy - 12f)
                bandeira.quadTo(pr.x + dir * 20f, cy - 20f, pr.x + dir * 11f, cy - 20f)
                p.style = Paint.Style.FILL
                c.drawPath(bandeira, p)
""",
    """                p.color = Color.argb(90, 56, 189, 248)
                c.drawCircle(pr.x, cy, 39f, p)
                // Nota da rima/beat: cabeca oval, haste e bandeira
                p.color = Color.rgb(250, 204, 21)
                c.save(); c.rotate(-18f * dir, pr.x, cy)
                retTemp.set(pr.x - 20f, cy - 5f,
                    pr.x + 17f, cy + 18f)
                c.drawOval(retTemp, p)
                c.restore()
                p.style = Paint.Style.STROKE; p.strokeWidth = 5f
                p.color = Color.rgb(56, 189, 248)
                c.drawLine(pr.x + dir * 11f, cy + 2f, pr.x + dir * 11f, cy - 34f, p)
                caminhoTemp.reset()
                caminhoTemp.moveTo(pr.x + dir * 11f, cy - 34f)
                caminhoTemp.quadTo(pr.x + dir * 30f, cy - 28f, pr.x + dir * 26f, cy - 12f)
                caminhoTemp.quadTo(pr.x + dir * 20f, cy - 20f, pr.x + dir * 11f, cy - 20f)
                p.style = Paint.Style.FILL
                c.drawPath(caminhoTemp, p)
""",
)
trocar(
    """                val raio = Path()
                raio.moveTo(pr.x - dir * 38f, cy + 14f + tremula)
                raio.lineTo(pr.x - dir * 12f, cy - 6f - tremula)
                raio.lineTo(pr.x + dir * 2f, cy + 8f)
                raio.lineTo(pr.x + dir * 20f, cy - 18f + tremula)
                raio.lineTo(pr.x + dir * 40f, cy - 2f)
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                p.strokeWidth = 11f; p.color = Color.rgb(37, 99, 235)
                c.drawPath(raio, p)
                p.strokeWidth = 6f; p.color = Color.rgb(34, 211, 238)
                c.drawPath(raio, p)
                p.strokeWidth = 2.5f; p.color = Color.WHITE
                c.drawPath(raio, p)
""",
    """                caminhoTemp.reset()
                caminhoTemp.moveTo(pr.x - dir * 38f, cy + 14f + tremula)
                caminhoTemp.lineTo(pr.x - dir * 12f, cy - 6f - tremula)
                caminhoTemp.lineTo(pr.x + dir * 2f, cy + 8f)
                caminhoTemp.lineTo(pr.x + dir * 20f, cy - 18f + tremula)
                caminhoTemp.lineTo(pr.x + dir * 40f, cy - 2f)
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                p.strokeWidth = 11f; p.color = Color.rgb(37, 99, 235)
                c.drawPath(caminhoTemp, p)
                p.strokeWidth = 6f; p.color = Color.rgb(34, 211, 238)
                c.drawPath(caminhoTemp, p)
                p.strokeWidth = 2.5f; p.color = Color.WHITE
                c.drawPath(caminhoTemp, p)
""",
)
trocar(
    """                    val comp = 17f
                    val folha = Path()
                    folha.moveTo(comp, 0f)
                    folha.quadTo(0f, -comp * 0.42f,
                        -comp, 0f)
                    folha.quadTo(0f, comp * 0.42f,
                        comp, 0f)
                    folha.close()
                    p.style = Paint.Style.FILL
                    p.color = if (i % 2 == 0)
                        Color.rgb(74, 222, 128)
                        else Color.rgb(34, 197, 94)
                    c.drawPath(folha, p)
""",
    """                    val comp = 17f
                    caminhoTemp.reset()
                    caminhoTemp.moveTo(comp, 0f)
                    caminhoTemp.quadTo(0f, -comp * 0.42f,
                        -comp, 0f)
                    caminhoTemp.quadTo(0f, comp * 0.42f,
                        comp, 0f)
                    caminhoTemp.close()
                    p.style = Paint.Style.FILL
                    p.color = if (i % 2 == 0)
                        Color.rgb(74, 222, 128)
                        else Color.rgb(34, 197, 94)
                    c.drawPath(caminhoTemp, p)
""",
)
trocar(
    """                p.color = Color.rgb(20, 90, 92)
                c.drawRoundRect(RectF(-22f * esc,
                    -14f * esc, 22f * esc, 14f * esc),
                    4f, 4f, p)
""",
    """                p.color = Color.rgb(20, 90, 92)
                retTemp.set(-22f * esc, -14f * esc,
                    22f * esc, 14f * esc)
                c.drawRoundRect(retTemp, 4f, 4f, p)
""",
)
trocar(
    """                    val arco = RectF(pr.x - raio,
                        CHAO - raio, pr.x + raio,
                        CHAO + raio)
                    c.drawArc(arco,
""",
    """                    retTemp.set(pr.x - raio, CHAO - raio,
                        pr.x + raio, CHAO + raio)
                    c.drawArc(retTemp,
""",
)
trocar(
    """                p.color = Color.rgb(255, 220, 130)
                c.drawOval(RectF(pr.x - 16f * esc,
                    CHAO - 12f * esc, pr.x + 16f * esc,
                    CHAO - 2f), p)
""",
    """                p.color = Color.rgb(255, 220, 130)
                retTemp.set(pr.x - 16f * esc, CHAO - 12f * esc,
                    pr.x + 16f * esc, CHAO - 2f)
                c.drawOval(retTemp, p)
""",
)
trocar(
    """                    val arco = RectF(pr.x - raio, cy - raio,
                        pr.x + raio, cy + raio)
                    c.drawArc(arco, if (dir > 0) -58f else 122f,
""",
    """                    retTemp.set(pr.x - raio, cy - raio,
                        pr.x + raio, cy + raio)
                    c.drawArc(retTemp, if (dir > 0) -58f else 122f,
""",
)
trocar(
    """                p.color = Color.rgb(255, 220, 130)
                c.drawOval(RectF(pr.x - 13f * escProj,
                    cy - 7f * escProj, pr.x + 13f * escProj,
                    cy + 7f * escProj), p)
""",
    """                p.color = Color.rgb(255, 220, 130)
                retTemp.set(pr.x - 13f * escProj,
                    cy - 7f * escProj, pr.x + 13f * escProj,
                    cy + 7f * escProj)
                c.drawOval(retTemp, p)
""",
)
# ambiente: retTemp
trocar(
    """                p.color = Color.argb(26, 180, 200, 230)
                c.drawOval(RectF(x, CHAO - 30f - (i % 3) * 12f,
                    x + 300f, CHAO + 26f), p)
""",
    """                p.color = Color.argb(26, 180, 200, 230)
                retTemp.set(x, CHAO - 30f - (i % 3) * 12f,
                    x + 300f, CHAO + 26f)
                c.drawOval(retTemp, p)
""",
)
trocar(
    """                c.drawOval(RectF(x - 34f - ciclo * 30f,
                    CHAO - 60f - ciclo * 300f,
                    x + 34f + ciclo * 30f,
                    CHAO - ciclo * 300f), p)
""",
    """                retTemp.set(x - 34f - ciclo * 30f,
                    CHAO - 60f - ciclo * 300f,
                    x + 34f + ciclo * 30f,
                    CHAO - ciclo * 300f)
                c.drawOval(retTemp, p)
""",
)
# rastros: filtro em cache + retTemp + filtro suave
trocar(
    """            p.isFilterBitmap = false
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, Color.red(r.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.green(r.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.blue(r.def.aura).toFloat(),
                0f, 0f, 0f, movimentoPers(r.def).rastroAlfa * frac, 0f)))
            c.save()
            c.translate(r.x, r.baseY)
            c.scale(r.virado.toFloat(), 1f)
            c.rotate(8f) // tronco inclinado pra frente, igual corrida
            c.drawBitmap(bmp, null,
                RectF(-largura / 2f, -altura, largura / 2f, 0f), p)
            c.restore()
""",
    """            p.isFilterBitmap = true
            // Filtro do rastro em cache por cor+alfa em degraus
            // (2026-12-21: ColorMatrix novo por rastro/quadro)
            val alfaRastro = movimentoPers(r.def).rastroAlfa * frac
            val chaveRastro = (r.def.aura.toLong() shl 8) +
                (alfaRastro * 32f).toInt().coerceIn(0, 32)
            if (filtroRastroCache == null ||
                    filtroRastroChave != chaveRastro) {
                filtroRastroChave = chaveRastro
                filtroRastroCache = ColorMatrixColorFilter(
                    ColorMatrix(floatArrayOf(
                        0f, 0f, 0f, 0f,
                        Color.red(r.def.aura).toFloat(),
                        0f, 0f, 0f, 0f,
                        Color.green(r.def.aura).toFloat(),
                        0f, 0f, 0f, 0f,
                        Color.blue(r.def.aura).toFloat(),
                        0f, 0f, 0f, alfaRastro, 0f)))
            }
            p.colorFilter = filtroRastroCache
            c.save()
            c.translate(r.x, r.baseY)
            c.scale(r.virado.toFloat(), 1f)
            c.rotate(8f) // tronco inclinado pra frente, igual corrida
            retTemp.set(-largura / 2f, -altura, largura / 2f, 0f)
            c.drawBitmap(bmp, null, retTemp, p)
            c.restore()
""",
)

# ---------- HUD: combo grande + menos alocacao ----------
trocar(
    """        if (comboHits >= 2 && comboT > 0f) textoContornoSelecao(c,
            textoNarradorCombo(),
            // 0.73.0 nos Desafios o painel ocupa a
            // esquerda: contador vai pra direita
            if (comboLado == 0 && !desafiosAtivo)
                200f else 760f,
            if (ehEliminacao()) 216f else 172f,
            28f + 8f * (comboPopT / 0.18f).coerceIn(0f, 1f),
            Color.rgb(250, 204, 21), Color.rgb(120, 40, 0))
""",
    """        if (comboHits >= 2 && comboT > 0f) desenharComboGrande(c)
""",
)
trocar(
    """    private fun desenharHud(c: Canvas) {
""",
    """    /** Combo GRANDE em pt-BR (2026-12-21, direcao do video:
     *  contador enorme inclinado com pop a cada acerto, sem
     *  cobrir retrato/nome/timer; nos Desafios vai pra direita
     *  e no formato de times desce abaixo dos chips). A frase
     *  falada continua "Combinação de N golpes!". */
    private fun desenharComboGrande(c: Canvas) {
        val cx = if (comboLado == 0 && !desafiosAtivo)
            196f else 764f
        val topo = if (ehEliminacao()) 238f else 196f
        val pop = (comboPopT / 0.18f).coerceIn(0f, 1f)
        val escalaPop = 1f + 0.22f * pop * pop
        c.save()
        c.translate(cx, topo)
        c.skew(-0.16f, 0f) // inclinacao de arcade
        c.scale(escalaPop, escalaPop)
        textoContornoSelecao(c, "COMBINAÇÃO DE", 0f, 0f, 30f,
            Color.WHITE, Color.rgb(120, 40, 0))
        textoContornoSelecao(c, "$comboHits GOLPES!", 0f, 52f,
            54f, Color.rgb(250, 204, 21), Color.rgb(153, 27, 27))
        c.restore()
    }

    private fun desenharHud(c: Canvas) {
""",
)
trocar(
    """        val rTimer = RectF(436f, 8f, 524f, 82f)
        p.color = Color.argb(150, 0, 0, 0)
        c.drawRoundRect(RectF(rTimer.left + 3f, rTimer.top + 4f,
            rTimer.right + 3f, rTimer.bottom + 4f), 10f, 10f, p)
        caixa(c, rTimer, Color.argb(235, 8, 6, 20),
            Color.rgb(250, 204, 21), 10f)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2f
        p.color = Color.rgb(120, 90, 30)
        c.drawRoundRect(RectF(rTimer.left + 5f, rTimer.top + 5f,
            rTimer.right - 5f, rTimer.bottom - 5f), 7f, 7f, p)
""",
    """        p.color = Color.argb(150, 0, 0, 0)
        retTemp2.set(439f, 12f, 527f, 86f)
        c.drawRoundRect(retTemp2, 10f, 10f, p)
        retTemp.set(436f, 8f, 524f, 82f)
        caixa(c, retTemp, Color.argb(235, 8, 6, 20),
            Color.rgb(250, 204, 21), 10f)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2f
        p.color = Color.rgb(120, 90, 30)
        retTemp2.set(441f, 13f, 519f, 77f)
        c.drawRoundRect(retTemp2, 7f, 7f, p)
""",
)
trocar(
    """        for ((dx, dy) in listOf(-2f to 0f, 2f to 0f, 0f to -2f,
                0f to 2f, -2f to -2f, 2f to 2f)) {
            texto(c, nomeExibido(j1), 114f + dx, 100f + dy, 30f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2), 846f + dx, 100f + dy, 30f,
                Color.BLACK, Paint.Align.RIGHT)
        }
""",
    """        for (k in deslocContornoX.indices) {
            texto(c, nomeExibido(j1),
                114f + deslocContornoX[k],
                100f + deslocContornoY[k], 30f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2),
                846f + deslocContornoX[k],
                100f + deslocContornoY[k], 30f,
                Color.BLACK, Paint.Align.RIGHT)
        }
""",
)
trocar(
    """                val losango = Path()
                losango.moveTo(cx, 76f); losango.lineTo(cx + 11f, 88f)
                losango.lineTo(cx, 100f); losango.lineTo(cx - 11f, 88f)
                losango.close()
                p.color = if (venceu) Color.rgb(250, 204, 21)
                    else Color.argb(90, 20, 16, 36)
                c.drawPath(losango, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 2f
                p.color = if (venceu) Color.WHITE
                    else Color.argb(160, 255, 255, 255)
                c.drawPath(losango, p)
""",
    """                caminhoTemp.reset()
                caminhoTemp.moveTo(cx, 76f)
                caminhoTemp.lineTo(cx + 11f, 88f)
                caminhoTemp.lineTo(cx, 100f)
                caminhoTemp.lineTo(cx - 11f, 88f)
                caminhoTemp.close()
                p.color = if (venceu) Color.rgb(250, 204, 21)
                    else Color.argb(90, 20, 16, 36)
                c.drawPath(caminhoTemp, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 2f
                p.color = if (venceu) Color.WHITE
                    else Color.argb(160, 255, 255, 255)
                c.drawPath(caminhoTemp, p)
""",
)
trocar(
    """        for ((dx, dy) in listOf(-2f to 0f, 2f to 0f, 0f to -2f, 0f to 2f,
                -2f to -2f, 2f to -2f, -2f to 2f, 2f to 2f)) {
            texto(c, s, x + dx, y + dy, tam, contorno)
        }
""",
    """        for (k in deslocContornoX.indices)
            texto(c, s, x + deslocContornoX[k],
                y + deslocContornoY[k], tam, contorno)
""",
)

# ---------- sprite: filtro suave, mipmap, faixas leves ----------
trocar(
    """        val tratado = Bitmap.createBitmap(larguraAlvo, alturaAlvo, Bitmap.Config.ARGB_8888)
        tratado.setPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        return tratado
""",
    """        val tratado = Bitmap.createBitmap(larguraAlvo, alturaAlvo, Bitmap.Config.ARGB_8888)
        tratado.setPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        // Mipmap: sprite 440px desenhado a ~355px sem serrilha
        // nem tremida em movimento (2026-12-21)
        tratado.setHasMipMap(true)
        return tratado
""",
)
trocar(
    "        p.isFilterBitmap = false // nearest (como na v22 aprovada)\n"
    "val destino = RectF(-largura / 2f, -altura, largura / 2f, 0f)\n",
    "        // Filtro suave + mipmap (2026-12-21): o nearest fazia\n"
    "        // o lutador serrilhar/tremeluzir andando; a arte e a\n"
    "        // mesma, so a reducao fica limpa igual a referencia\n"
    "        p.isFilterBitmap = true\n"
    "        retDestinoSprite.set(-largura / 2f, -altura,\n"
    "            largura / 2f, 0f)\n"
    "        val destino = retDestinoSprite\n",
)
trocar(
    """                val faixas = 18
                val altSrc = bmp.height / faixas
                val altDst = (destino.bottom - destino.top) / faixas
                for (f in 0 until faixas) {
                    // f=0..4 topo/rosto TRAVADO (peso 0),
                    // meio com atraso maximo, ultima faixa
                    // (pes) ancorada pelo seno chegando a 0
                    val peso = if (f < 5) 0f else
                        sin(3.14159f * (f - 4).toFloat() /
                            (faixas - 5))
                    val dxFaixa = sin(faseFaixa -
                        f * 0.26f) * ampFaixa * peso * peso
                    val srcTopo = max(0, f * altSrc - 1)
                    val srcBase = min(bmp.height,
                        (f + 1) * altSrc + 1)
                    val dstTopo = destino.top + f * altDst -
                        altDst / altSrc
                    val dstBase = destino.top + (f + 1) * altDst +
                        altDst / altSrc
                    c.drawBitmap(bmp,
                        Rect(0, srcTopo, bmp.width, srcBase),
                        RectF(destino.left + dxFaixa, dstTopo,
                            destino.right + dxFaixa, dstBase), p)
                }
""",
    """                // 10 faixas (antes 18 desenhos por lutador a
                // cada quadro) com retangulos reutilizados:
                // mesmo balanco de cabelo/roupa, metade do
                // custo de desenho no aparelho fraco
                val faixas = 10
                val altSrc = bmp.height / faixas
                val altDst = (destino.bottom - destino.top) / faixas
                for (f in 0 until faixas) {
                    // topo/rosto TRAVADO (peso 0), meio com
                    // atraso maximo, pes ancorados (seno -> 0)
                    val peso = if (f < 2) 0f else
                        sin(3.14159f * (f - 1).toFloat() /
                            (faixas - 2))
                    val dxFaixa = sin(faseFaixa -
                        f * 0.42f) * ampFaixa * peso * peso
                    val srcTopo = max(0, f * altSrc - 1)
                    val srcBase = min(bmp.height,
                        (f + 1) * altSrc + 1)
                    val dstTopo = destino.top + f * altDst -
                        altDst / altSrc
                    val dstBase = destino.top + (f + 1) * altDst +
                        altDst / altSrc
                    srcTemp.set(0, srcTopo, bmp.width, srcBase)
                    retTemp.set(destino.left + dxFaixa, dstTopo,
                        destino.right + dxFaixa, dstBase)
                    c.drawBitmap(bmp, srcTemp, retTemp, p)
                }
""",
)
# fundo estendido suave tambem
trocar(
    """                    if (bmpFundo != null) {
                        p.isFilterBitmap = false // cenario pixel: nearest
""",
    """                    if (bmpFundo != null) {
                        p.isFilterBitmap = true // cenario suave
""",
)
trocar(
    """                        canvas.drawBitmap(bmpFundo, null,
                            RectF(0f, 0f, VW, VH), p)
""",
    """                        retTemp.set(0f, 0f, VW, VH)
                        canvas.drawBitmap(bmpFundo, null,
                            retTemp, p)
""",
)

ALVO.write_text(src, encoding="utf-8")
print("parte 2 ok", len(src))
