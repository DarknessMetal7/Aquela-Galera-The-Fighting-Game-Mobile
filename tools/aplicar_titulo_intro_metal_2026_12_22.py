#!/usr/bin/env python3
"""Titulo forte + intro show de metal (2026-12-22, junto da
locomocao suave 0.164.0, sem bump novo).

Feedback: titulo meio apagado -> forte no centro com
"toque na tela ou aperte start"; intro com mais charme de
show de metal, turma curtindo e depois preocupada porque
o Alex agrediu o Mushi do nada.

So desenho/musica da intro: sem tocar gameplay/save/PvP.
START ja era mapeado (KEYCODE_BUTTON_START -> comecar).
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
    if "TOQUE NA TELA OU APERTE START" in src:
        print("ja aplicado; nada a fazer")
        return

    # 1) logo forte: halo maior + contraste/brilho no bitmap
    src = trocar(src, """        // Brilho roxo suave atras, sem deformar a logo aprovada
        val pulso = 0.5f + 0.5f * sin(tempoGlobal * 2f)
        p.style = Paint.Style.FILL
        p.color = Color.argb((26 + 18 * pulso).toInt(), 139, 92, 246)
        c.drawOval(RectF(centroX - largura * 0.52f,
            centroY - alt * 0.52f, centroX + largura * 0.52f,
            centroY + alt * 0.52f), p)
        p.isFilterBitmap = true
        p.colorFilter = null
        c.drawBitmap(bmp, null, RectF(centroX - largura / 2f,
            centroY - alt / 2f, centroX + largura / 2f,
            centroY + alt / 2f), p)""",
        """        // 2026-12-22 logo FORTE (feedback: titulo meio
        // apagado): halo roxo/dourado pulsante em duas
        // camadas + contraste/brilho no bitmap aprovado,
        // sem deformar nem redesenhar a logo
        val pulso = 0.5f + 0.5f * sin(tempoGlobal * 2.4f)
        p.style = Paint.Style.FILL
        p.color = Color.argb((52 + 34 * pulso).toInt(), 250, 204, 21)
        c.drawOval(RectF(centroX - largura * 0.56f,
            centroY - alt * 0.58f, centroX + largura * 0.56f,
            centroY + alt * 0.58f), p)
        p.color = Color.argb((86 + 44 * pulso).toInt(), 168, 85, 247)
        c.drawOval(RectF(centroX - largura * 0.52f,
            centroY - alt * 0.52f, centroX + largura * 0.52f,
            centroY + alt * 0.52f), p)
        p.isFilterBitmap = true
        p.alpha = 255
        p.colorFilter = ColorMatrixColorFilter(ColorMatrix(
            floatArrayOf(
                1.28f, 0f, 0f, 0f, 22f,
                0f, 1.28f, 0f, 0f, 18f,
                0f, 0f, 1.32f, 0f, 26f,
                0f, 0f, 0f, 1f, 0f)))
        c.drawBitmap(bmp, null, RectF(centroX - largura / 2f,
            centroY - alt / 2f, centroX + largura / 2f,
            centroY + alt / 2f), p)
        p.colorFilter = null""", "logo forte")

    # 2) intro toca o riff do show da praca (tema 4)
    src = trocar(src, """        tela == Tela.CUTSCENE_FINAL && cutsceneCena == 0 -> 2
        else -> 0""",
        """        tela == Tela.CUTSCENE_FINAL && cutsceneCena == 0 -> 2
        // 2026-12-22 intro e show de metal na praca:
        // riff melodico do show (tema 4), nao o do menu
        tela == Tela.INTRO -> 4
        else -> 0""", "musica intro")

    # 3) intro: festa -> soco -> preocupacao (tempos novos)
    src = trocar(src, "        val camY = suavizar((t - 3.9f) / 3.2f) * 400f",
                 "        val camY = suavizar((t - 4.8f) / 3.2f) * 400f",
                 "camera intro")
    src = trocar(src, """        desenharPracaNoite(c, camY)
        val chao = 468f + camY""",
        """        desenharPracaNoite(c, camY)
        val chao = 468f + camY
        // 2026-12-22 SHOW DE METAL: antes do soco (t<3,4) a
        // praca esta em festa -- feixes coloridos varrendo,
        // confete, notas musicais subindo e plateia de
        // chifrinho; no soco a festa CORTA (flash vermelho,
        // confete/notas somem) e a turma fica preocupada
        val festa = t < 3.4f
        if (camY < 330f && festa) {
            val coresShow = listOf(
                Color.argb(46, 168, 85, 247),
                Color.argb(42, 250, 204, 21),
                Color.argb(40, 239, 68, 68),
                Color.argb(40, 56, 189, 248))
            for (i in 0 until 4) {
                val fx = 240f + i * 160f
                val varre = sin(t * 2.1f + i * 1.9f) * 150f
                val feixe = Path()
                feixe.moveTo(fx - 10f, 138f + camY)
                feixe.lineTo(fx + 10f, 138f + camY)
                feixe.lineTo(fx + varre + 95f, chao)
                feixe.lineTo(fx + varre - 95f, chao)
                feixe.close()
                p.color = coresShow[i]
                c.drawPath(feixe, p)
            }
            for (i in 0 until 70) {
                val cx = (i * 137.5f + t * 18f) % VW
                val cy = -14f + (t * (46f + (i % 5) * 15f) +
                    i * 83f) % 470f + camY
                if (cy > chao - 8f) continue
                c.save()
                c.translate(cx + sin(t * 3f + i * 1.7f) * 12f, cy)
                c.rotate((t * 190f + i * 47f) % 360f)
                p.color = coresShow[i % coresShow.size]
                    .let { Color.argb(215, Color.red(it),
                        Color.green(it), Color.blue(it)) }
                c.drawRect(-5f, -2.5f, 5f, 2.5f, p)
                c.restore()
            }
            for (i in 0 until 10) {
                val nx = 120f + i * 82f +
                    sin(t * 1.8f + i * 2.3f) * 16f
                val ny = chao - 150f -
                    (t * 34f + i * 47f) % 190f + camY * 0.4f
                texto(c, if (i % 2 == 0) "\\u266A" else "\\u266B",
                    nx, ny, 30f,
                    Color.argb(205, 250, 204, 21))
            }
        }
        if (t in 3.4f..3.75f) {
            // corte da festa: flash vermelho do impacto
            val kFlash = 1f - (t - 3.4f) / 0.35f
            p.color = Color.argb((kFlash * 90f).toInt(),
                220, 38, 38)
            c.drawRect(0f, 0f, VW, VH, p)
        }""", "show intro")

    src = trocar(src, """            val falas = listOf("Alex, calma!", "Eita!",
                "Carregando...", "Qua?!")""",
        """            val falas = listOf("Alex, calma!", "Mushi!!",
                "Eita, Mushi!", "Qua?! Mushi!")""", "falas intro")
    src = trocar(src, """                val cicloIdle = listOf("idle", "idle2", "idle3",
                    "idle2")[(t * 3f + k).toInt() % 4]
                val poseAmigo = if (t <= 2.55f) cicloIdle else""",
        """                // curtindo o show: headbang/pulo no ritmo,
                // cada um com pose de festa propria; depois
                // do soco, recuo + pose preocupada
                val festaPoses = listOf(
                    listOf("taunt", "taunt2", "vitoria2", "idle3"),
                    listOf("vitoria2", "taunt2", "vitoria", "idle3"),
                    listOf("taunt2", "idle3", "taunt", "vitoria2"),
                    listOf("vitoria", "taunt", "vitoria2", "taunt2"))
                val cicloFesta = festaPoses[k][
                    (t * 3.2f + k * 1.7f).toInt() % 4]
                val poseAmigo = if (t <= 3.4f) cicloFesta else""",
        "amigos curtindo")
    src = trocar(src, """                desenharPoseIntro(c, amigos[k], poseAmigo,
                    ax, chao + 4f, 196f, ax > 480f)
                if (t > 2.7f && t < 5.6f)""",
        """                val pulaFesta = if (t <= 3.4f)
                    abs(sin(t * 6.4f + k * 1.6f)) * 13f else 0f
                val recuo = if (t > 3.4f)
                    suavizar((t - 3.4f) / 0.35f) *
                        (if (ax < 480f) -16f else 16f) else 0f
                desenharPoseIntro(c, amigos[k], poseAmigo,
                    ax + recuo, chao + 4f - pulaFesta, 196f,
                    ax > 480f)
                if (t > 3.6f && t < 6.4f)""", "pulo/recuo amigos")
    src = trocar(src, """            val alexX = 356f + suavizar((t - 1.1f) / 1.1f) * 62f
            val mushiX = 566f + suavizar((t - 2.55f) / 0.45f) * 46f""",
        """            val alexX = 356f + suavizar((t - 2.0f) / 1.1f) * 62f
            val mushiX = 566f + suavizar((t - 3.4f) / 0.45f) * 46f""",
        "tempos alex/mushi")
    src = trocar(src, """            val poseAlex = when {
                t < 1.1f -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
                t < 2.2f -> listOf("andar", "andar3", "andar2",
                    "andar3")[((t - 1.1f) * 7f).toInt() % 4]
                t < 2.5f -> "soco2"
                t < 2.95f -> "soco"
                t < 3.4f -> "idle2"
                else -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
            }
            val poseMushi = when {
                t < 2.5f -> listOf("idle3", "idle2", "idle")[(t * 3f).toInt() % 3]
                t < 2.8f -> "hit2"
                t < 3.4f -> "hit"
                t < 4.0f -> "idle2"
                else -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
            }""",
        """            val poseAlex = when {
                // curtindo junto, depois anda e agride do nada
                t < 2.0f -> listOf("taunt2", "idle3", "taunt",
                    "vitoria2")[(t * 3.2f).toInt() % 4]
                t < 3.1f -> listOf("andar", "andar3", "andar2",
                    "andar3")[((t - 2.0f) * 7f).toInt() % 4]
                t < 3.4f -> "soco2"
                t < 3.85f -> "soco"
                t < 4.3f -> "idle2"
                // dramatico posando, sem nem olhar pro Mushi
                else -> listOf("taunt2", "idle3")[
                    (t * 1.6f).toInt() % 2]
            }
            val poseMushi = when {
                t < 3.4f -> listOf("vitoria2", "taunt", "idle3",
                    "taunt2")[(t * 3.2f + 1f).toInt() % 4]
                t < 3.7f -> "hit2"
                t < 4.3f -> "hit"
                t < 4.9f -> "idle2"
                else -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
            }""", "poses alex/mushi")
    src = trocar(src, """            desenharPoseIntro(c, 5, poseAlex, alexX, chao + 4f,
                242f, false)
            desenharPoseIntro(c, 4, poseMushi, mushiX, chao + 4f,
                242f, true)
            if (t > 2.5f && t < 3.15f) {
                val k = 1f - (t - 2.5f) / 0.65f""",
        """            val pulaAlex = if (t < 2.0f)
                abs(sin(t * 6.4f + 0.8f)) * 12f else 0f
            val pulaMushi = if (t < 3.4f)
                abs(sin(t * 6.4f + 2.4f)) * 12f else 0f
            desenharPoseIntro(c, 5, poseAlex, alexX,
                chao + 4f - pulaAlex, 242f, false)
            desenharPoseIntro(c, 4, poseMushi, mushiX,
                chao + 4f - pulaMushi, 242f, true)
            if (t > 3.4f && t < 4.05f) {
                val k = 1f - (t - 3.4f) / 0.65f""", "pulo alex/mushi")
    src = trocar(src, """                val pula = sin(tempoGlobal * 5f + i * 1.3f) * 3f""",
        """                // plateia pula na festa e congela no soco
                val pula = if (festa)
                    abs(sin(t * 6.4f + i * 1.3f)) * 7f else 0f""",
        "plateia intro")
    src = trocar(src, """                if (i % 5 == 2) {""",
        """                if (i % 3 != 1) { // chifrinho de metal""",
        "chifrinho plateia")
    src = trocar(src, """        val pl = suavizar((t - 5.6f) / 1.5f)
        if (pl > 0f) {
            desenharLogo(c, 228f - (1f - pl) * 120f,
                340f * (0.6f + 0.4f * pl))
            texto(c, "By DarknessMetal7", 480f, 442f, 21f,
                Color.rgb(216, 180, 254), negrito = false)
        }
        if (t > 7.4f) {
            painelInclinado(c, 280f, 462f, 680f, 514f, true, 22f)
            val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
            textoInclinado(c, "TOQUE PARA COMEÇAR", 480f, 500f,
                33f, if (aceso) Color.rgb(250, 204, 21)
                else Color.rgb(255, 240, 190))
        }""",
        """        val pl = suavizar((t - 6.4f) / 1.5f)
        if (pl > 0f) {
            // logo FORTE no centro, igual a tela de titulo
            desenharLogo(c, 238f - (1f - pl) * 120f,
                350f * (0.6f + 0.4f * pl))
            texto(c, "By DarknessMetal7", 480f, 442f, 22f,
                Color.rgb(232, 210, 255), negrito = false)
        }
        if (t > 8.2f) {
            painelInclinado(c, 218f, 462f, 742f, 516f, true, 22f)
            val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
            textoInclinado(c, "TOQUE NA TELA OU APERTE START",
                480f, 501f, 29f,
                if (aceso) Color.rgb(250, 204, 21)
                else Color.WHITE)
        }""", "logo/prompt intro")

    # 4) titulo: veu escuro, logo maior no centro, prompt novo
    src = trocar(src, """        desenharPracaNoite(c, 400f)
        botoes["comecar"] = RectF(0f, 0f, VW, VH)
        desenharLogo(c, 178f, 300f)
        texto(c, "By DarknessMetal7", 480f, 366f, 20f,
            Color.rgb(216, 180, 254), negrito = false)""",
        """        desenharPracaNoite(c, 400f)
        botoes["comecar"] = RectF(0f, 0f, VW, VH)
        // 2026-12-22 titulo FORTE no centro (feedback: meio
        // apagado): veu escuro atras da logo, logo maior e
        // prompt de fliperama toque/START
        p.color = Color.argb(150, 4, 2, 12)
        c.drawRoundRect(RectF(52f, 18f, 908f, 386f), 26f, 26f, p)
        desenharLogo(c, 192f, 322f)
        texto(c, "By DarknessMetal7", 480f, 374f, 21f,
            Color.rgb(232, 210, 255), negrito = false)""", "titulo forte")
    src = trocar(src, """        painelInclinado(c, 330f, 392f, 630f, 444f, true, 22f)
        val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
        textoInclinado(c, "TOQUE PARA COMEÇAR", 480f, 428f, 30f,
            if (aceso) Color.rgb(250, 204, 21)
            else Color.rgb(255, 240, 190))""",
        """        painelInclinado(c, 218f, 392f, 742f, 446f, true, 22f)
        val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
        textoInclinado(c, "TOQUE NA TELA OU APERTE START",
            480f, 429f, 29f,
            if (aceso) Color.rgb(250, 204, 21)
            else Color.WHITE)""", "prompt titulo")
    src = trocar(src, 'Tela.TITULO -> "Tela de título. Toque para o menu"',
                 'Tela.TITULO -> "Tela de título. Toque na tela ou aperte start para o menu"',
                 "talkback titulo")

    KT_PATH.write_text(src, encoding="utf-8")

    readme = README.read_text(encoding="utf-8")
    ancora = "não captura de aparelho). Sem Java/Kotlin local: não "
    assert ancora in readme
    readme = readme.replace(ancora,
        "não captura de aparelho). Junto (mesma 0.164.0): título "
        "forte no centro (véu escuro, logo maior com halo/"
        "contraste) com \"TOQUE NA TELA OU APERTE START\" e intro "
        "show de metal — feixes/confete/notas/plateia de chifrinho, "
        "turma curtindo (headbang/pulo/poses de festa, riff do show "
        "da praça) até o Alex agredir o Mushi do nada aos 3,4s, "
        "quando a festa corta (flash vermelho) e todos recuam "
        "preocupados com balões (\"Alex, calma!\", \"Mushi!!\"). "
        "Sem Java/Kotlin local: não ", 1)
    README.write_text(readme, encoding="utf-8")
    print("aplicado: titulo forte + intro show de metal")


if __name__ == "__main__":
    main()
