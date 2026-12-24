#!/usr/bin/env python3
"""Passe visual/fluidez Mobile 2026-12-21 (sem bump, sem upload).

Aplica substituicoes exatas e conferidas no MainActivity.kt:
loop em nanossegundos + interpolacao visual so em tela >60Hz,
neon roxo procedural nos cenarios aprovados, combo grande pt-BR,
narrador TTS pt-BR preguicoso nos marcos e corte de alocacoes
por quadro no caminho da luta. Nao toca frame data/dano/caixas/
save/PvP/replay. Backup em tools/backup-visual-fluido-2026-12-21/.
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


# ---------- imports TTS ----------
trocar(
    "import android.media.ToneGenerator\n",
    "import android.media.ToneGenerator\n"
    "import android.speech.tts.TextToSpeech\n",
)
# Locale ja vem do passe de log/abertura; so inserir se faltar,
# pra nao duplicar import quando os dois passes se juntam.
if "import java.util.Locale\n" not in src:
    trocar(
        "import kotlin.math.abs\n",
        "import kotlin.math.abs\nimport java.util.Locale\n",
    )

# ---------- campos: caches e interpolacao visual ----------
trocar(
    """    private var gradVidaCache: android.graphics.LinearGradient? = null
    private var gradVidaChave = 0
""",
    """    private var gradVidaCache: android.graphics.LinearGradient? = null
    private var gradVidaChave = 0
    // Passe visual/fluidez 2026-12-21 (sem bump): gradientes
    // unitarios em cache (sombra de contato e vinheta de vida
    // baixa eram recriados a cada quadro), retangulo-fonte e
    // destino reutilizados e deslocamentos de contorno fixos
    // (antes listOf/Pair novos a cada texto com contorno).
    private var gradSombraContato: android.graphics.RadialGradient? = null
    private var gradVinhetaVida: android.graphics.RadialGradient? = null
    private val retTemp2 = RectF()
    private val retDestinoSprite = RectF()
    private val srcTemp = Rect()
    private val deslocContornoX = floatArrayOf(
        -2f, 2f, 0f, 0f, -2f, -2f, 2f, 2f)
    private val deslocContornoY = floatArrayOf(
        0f, 0f, -2f, 2f, -2f, 2f, -2f, 2f)
    private var filtroRastroCache: ColorMatrixColorFilter? = null
    private var filtroRastroChave = Long.MIN_VALUE
    // Interpolacao VISUAL entre passos de 60Hz, so em tela
    // mais rapida que 60Hz (90/120): em 60Hz ela so somaria
    // 1 quadro de atraso, entao fica desligada (alpha=1).
    private var alphaVisual = 1f
    private var interpolacaoAtiva = false
    private var quadrosRapidosSeguidos = 0
    private var quadrosLentosSeguidos = 0
    private var posAntValida = false
    private var posAntX1 = 0f; private var posAntY1 = 0f
    private var posAntX2 = 0f; private var posAntY2 = 0f
    private var camAnt = 480f
    // Narrador TTS pt-BR (preguicoso, so no 1o marco de combo;
    // nunca na abertura). Sem voz pt-BR no aparelho, desliga
    // sozinho e o anuncio de acessibilidade continua valendo.
    private var ttsNarrador: TextToSpeech? = null
    private var ttsPronto = false
    private var ttsTentou = false
""",
)

# ---------- narrador: TTS pt-BR nos marcos ----------
trocar(
    """    private fun textoNarradorCombo(): String =
        "Combinação de $comboHits golpes!"
    private fun narrarCombo() {
        if (comboHits < 5 || comboHits % 5 != 0) return
        if (!acessLeitura || attractAtivo) return
        try {
            announceForAccessibility(textoNarradorCombo())
        } catch (e: Throwable) { }
    }
""",
    """    private fun textoNarradorCombo(): String =
        "Combinação de $comboHits golpes!"
    private fun narrarCombo() {
        if (comboHits < 5 || comboHits % 5 != 0) return
        if (!acessLeitura || attractAtivo) return
        // Voz do narrador (TTS pt-BR do proprio Android) so
        // nos marcos 5/10/15..., respeitando som e leitura de
        // acessibilidade; sem TTS pronto, o anuncio do
        // TalkBack continua (nunca os dois juntos). Nao e voz
        // gravada: e a voz do aparelho, se ele tiver pt-BR.
        if (somLigado && falarComboTts()) return
        try {
            announceForAccessibility(textoNarradorCombo())
        } catch (e: Throwable) { }
    }
    private fun falarComboTts(): Boolean {
        try {
            if (!ttsTentou) {
                ttsTentou = true
                ttsNarrador = TextToSpeech(context) { status ->
                    try {
                        if (status == TextToSpeech.SUCCESS) {
                            val r = ttsNarrador?.setLanguage(
                                Locale("pt", "BR"))
                            ttsPronto = r != null &&
                                r != TextToSpeech.LANG_MISSING_DATA &&
                                r != TextToSpeech.LANG_NOT_SUPPORTED
                            if (ttsPronto) {
                                ttsNarrador?.setPitch(0.82f)
                                ttsNarrador?.setSpeechRate(1.04f)
                            } else LogJogo.registrar("AVISO",
                                "tts_sem_ptbr", "r=$r")
                        } else LogJogo.registrar("AVISO",
                            "tts_falhou", "status=$status")
                    } catch (e: Throwable) {
                        ttsPronto = false
                        LogJogo.erro("tts_iniciar_falhou", e)
                    }
                }
                return false // 1o marco so arma o motor
            }
            if (!ttsPronto) return false
            val r = ttsNarrador?.speak(textoNarradorCombo(),
                TextToSpeech.QUEUE_FLUSH, null,
                "combo" + comboHits)
            return r == TextToSpeech.SUCCESS
        } catch (e: Throwable) {
            ttsPronto = false
            LogJogo.erro("tts_falar_falhou", e)
            return false
        }
    }
    // Posicao VISUAL interpolada (so desenho): delta grande
    // (teleporte, round novo, snapshot do PvP) nao interpola.
    private fun xVisual(l: Lutador): Float {
        if (!interpolacaoAtiva || !posAntValida) return l.x
        val ant = when {
            this::j1.isInitialized && l === j1 -> posAntX1
            this::j2.isInitialized && l === j2 -> posAntX2
            else -> return l.x
        }
        if (abs(l.x - ant) > 48f) return l.x
        return ant + (l.x - ant) * alphaVisual
    }
    private fun yVisual(l: Lutador): Float {
        if (!interpolacaoAtiva || !posAntValida) return l.y
        val ant = when {
            this::j1.isInitialized && l === j1 -> posAntY1
            this::j2.isInitialized && l === j2 -> posAntY2
            else -> return l.y
        }
        if (abs(l.y - ant) > 64f) return l.y
        return ant + (l.y - ant) * alphaVisual
    }
    private fun cameraVisual(): Float =
        if (!interpolacaoAtiva || !posAntValida ||
            abs(cameraMeio - camAnt) > 48f) cameraMeio
        else camAnt + (cameraMeio - camAnt) * alphaVisual
    private fun capturarPosicoesVisuais() {
        if (this::j1.isInitialized && this::j2.isInitialized) {
            posAntX1 = j1.x; posAntY1 = j1.y
            posAntX2 = j2.x; posAntY2 = j2.y
            camAnt = cameraMeio
            posAntValida = true
        }
    }
""",
)

# ---------- loop: nanossegundos, sem espiral, sem redesenho igual ----------
trocar(
    """        if (!rodando) {
            rodando = true
            ultimoMs = 0L
            acumulador = 0f
""",
    """        if (!rodando) {
            rodando = true
            ultimoMs = 0L
            ultimoNs = 0L
            acumulador = 0f
            acumuladorNs = 0L
            alphaVisual = 1f
            posAntValida = false
""",
)
trocar(
    """    // 0.10.0: loop no vsync (Choreographer) + simulacao em
    // timestep FIXO de 60Hz com acumulador: a luta roda igual
    // em tela de 60/90/120Hz, sem acelerar nem engasgar, e o
    // host do PvP simula sempre no mesmo ritmo. No maximo 4
    // passos por frame; atraso maior e descartado (sem espiral).
    private var acumulador = 0f
""",
    """    // 0.10.0: loop no vsync (Choreographer) + simulacao em
    // timestep FIXO de 60Hz com acumulador: a luta roda igual
    // em tela de 60/90/120Hz, sem acelerar nem engasgar, e o
    // host do PvP simula sempre no mesmo ritmo. No maximo 4
    // passos por frame; atraso maior e descartado (sem espiral).
    // 2026-12-21: acumulador em NANOSSEGUNDOS (antes o tempo
    // era truncado pra ms e o passo de 16,666ms virava 16/17ms
    // alternando = judder); interpolacao visual so em tela
    // >60Hz; quadro sem passo e sem interpolacao nao redesenha
    // a mesma imagem (economia real no Redmi fraco).
    private var acumulador = 0f
    private var acumuladorNs = 0L
    private var ultimoNs = 0L
""",
)
trocar(
    """            val agoraMs = frameTimeNanos / 1_000_000L
            if (ultimoMs == 0L) ultimoMs = agoraMs
            var dt = (agoraMs - ultimoMs) / 1000f
            ultimoMs = agoraMs
            if (dt > 0.10f) dt = 0.10f
            acumulador += dt
            val passo = 1f / 60f
            var passos = 0
            while (acumulador >= passo && passos < 4) {
                // 0.28.1: um quadro com erro nao fecha o jogo;
                // registra e segue (rede de seguranca pos-crash).
                try {
                    atualizar(passo); gravarReplayTick()
                    errosAtualizarSeguidos = 0 // 0.81.0
                } catch (e: Throwable) {
                    registrarErroQuadro(e, 0)
                }
                acumulador -= passo
                passos++
            }
            if (passos == 4) acumulador = 0f
            invalidate()
""",
    """            val agoraMs = frameTimeNanos / 1_000_000L
            ultimoMs = agoraMs
            if (ultimoNs == 0L) ultimoNs = frameTimeNanos
            var dtNs = frameTimeNanos - ultimoNs
            ultimoNs = frameTimeNanos
            if (dtNs < 0L) dtNs = 0L
            // Tela >60Hz? Histerese de 10 quadros pra nao
            // ligar/desligar a interpolacao num engasgo solto.
            if (dtNs in 1L..15_000_000L) {
                quadrosLentosSeguidos = 0
                if (++quadrosRapidosSeguidos >= 10)
                    interpolacaoAtiva = true
            } else if (dtNs > 15_000_000L) {
                quadrosRapidosSeguidos = 0
                if (++quadrosLentosSeguidos >= 10)
                    interpolacaoAtiva = false
            }
            if (dtNs > 100_000_000L)
                dtNs = 100_000_000L // teto anti-espiral
            acumuladorNs += dtNs
            val passoNs = 16_666_667L // 60Hz exato
            val passo = 1f / 60f
            var passos = 0
            while (acumuladorNs >= passoNs && passos < 4) {
                capturarPosicoesVisuais()
                // 0.28.1: um quadro com erro nao fecha o jogo;
                // registra e segue (rede de seguranca pos-crash).
                try {
                    atualizar(passo); gravarReplayTick()
                    errosAtualizarSeguidos = 0 // 0.81.0
                } catch (e: Throwable) {
                    registrarErroQuadro(e, 0)
                }
                acumuladorNs -= passoNs
                passos++
            }
            if (passos == 4) acumuladorNs = 0L
            acumulador = acumuladorNs / 1_000_000_000f
            alphaVisual = if (interpolacaoAtiva)
                (acumuladorNs.toFloat() / passoNs.toFloat())
                    .coerceIn(0f, 1f) else 1f
            // Sem passo novo a imagem e a MESMA (o relogio do
            // jogo so anda no atualizar): nao redesenha, salvo
            // interpolando a luta numa tela rapida.
            if (passos > 0 || (interpolacaoAtiva &&
                    (tela == Tela.LUTA ||
                        tela == Tela.ATTRACT))) invalidate()
""",
)

# TTS para ao sair/destruir (sem segurar o motor)
trocar(
    """        limparEntradaAoSair()
        rodando = false
""",
    """        limparEntradaAoSair()
        try { ttsNarrador?.stop() } catch (e: Throwable) { }
        rodando = false
""",
)
trocar(
    """        encerrarRede()
        limparCacheSprites()
""",
    """        encerrarRede()
        try {
            ttsNarrador?.stop(); ttsNarrador?.shutdown()
        } catch (e: Throwable) { }
        ttsNarrador = null; ttsPronto = false; ttsTentou = false
        limparCacheSprites()
""",
)

# ---------- cenario: cor viva roxa/neon + parallax suave ----------
trocar(
    """            val pincel = Paint()
            pincel.isFilterBitmap = false // nearest, sem borrar
            val matriz = android.graphics.ColorMatrix()
            matriz.setSaturation(0.85f)
            val escurece = android.graphics.ColorMatrix(floatArrayOf(
                0.84f, 0f, 0f, 0f, 0f, 0f, 0.84f, 0f, 0f, 0f,
                0f, 0f, 0.92f, 0f, 6f, 0f, 0f, 0f, 1f, 0f))
""",
    """            val pincel = Paint()
            pincel.isFilterBitmap = true // suave, sem serrilha
            val matriz = android.graphics.ColorMatrix()
            // 2026-12-21 direcao do video de referencia: bar de
            // metal vivo com luz roxa/neon (antes dessaturado e
            // escurecido, o palco ficava murcho atras da luta).
            // So cor assada 1x no carregamento; arte intacta.
            matriz.setSaturation(1.14f)
            val escurece = android.graphics.ColorMatrix(floatArrayOf(
                0.97f, 0f, 0f, 0f, 7f, 0f, 0.93f, 0f, 0f, 0f,
                0f, 0f, 1.10f, 0f, 15f, 0f, 0f, 0f, 1f, 0f))
""",
)
trocar(
    "            original.recycle() // 0.28.1\n            saida\n",
    "            original.recycle() // 0.28.1\n"
    "            saida.setHasMipMap(true) // reducao limpa no piso\n"
    "            saida\n",
)
# parallax sem degrau de 3px (judder) nos dois ramos
trocar(
    """            // Parallax base quantizado em 3px (pixel firme);
            // cada camada da Usina multiplica este dx (0.23.0)
            val dx = (((480f - meio) * 0.10f).coerceIn(-34f, 34f)
                / 3f).roundToInt() * 3f
""",
    """            // Parallax base suave subpixel (2026-12-21: o
            // degrau de 3px fazia o fundo andar aos trancos
            // atras dos lutadores); camadas multiplicam o dx
            val dx = ((480f - meio) * 0.10f).coerceIn(-34f, 34f)
""",
)
trocar(
    """            val dx = (((480f - meio) * 0.10f)
                .coerceIn(-34f, 34f) / 3f).roundToInt() * 3f
""",
    """            val dx = ((480f - meio) * 0.10f)
                .coerceIn(-34f, 34f)
""",
)
# neblina do terror sem RectF novo por quadro
trocar(
    """                    p.color = Color.argb(30, 180, 200, 230)
                    c.drawOval(RectF(x, CHAO - 52f - (i % 3) * 16f, x + 240f, CHAO + 8f), p)
""",
    """                    p.color = Color.argb(30, 180, 200, 230)
                    retTemp.set(x, CHAO - 52f - (i % 3) * 16f,
                        x + 240f, CHAO + 8f)
                    c.drawOval(retTemp, p)
""",
)
# camada neon roxa sobre os cenarios aprovados (antes da vinheta)
trocar(
    """        // Vinheta: bordas escurecem, centro da luta acende
""",
    """        desenharLuzNeonPalco(c)
        // Vinheta: bordas escurecem, centro da luta acende
""",
)
# funcao nova logo antes de desenharCenario
trocar(
    """    // tipo video de luta 2D. (0.9.32: parallax leve, zoom 3%.)
    private fun desenharCenario(c: Canvas) {
""",
    """    /**
     * Luz de palco da referencia (2026-12-21), so codigo sobre
     * os cenarios aprovados (nenhum ID novo, plateia da Usina
     * intacta): tubos de neon roxo/magenta nas laterais com
     * halo em camadas, luminarias quentes penduradas, reflexo
     * vertical das luzes no piso molhado e moldura escura de
     * primeiro plano nas bordas (profundidade de bar). Terror
     * vai pro frio azul, Pratica pro roxo de treino, Praca pro
     * quente de lampada com filete roxo. Sem alocacao por
     * quadro (retTemp/caminhoTemp) e respeita flash reduzido.
     */
    private fun desenharLuzNeonPalco(c: Canvas) {
        val t = tempoGlobal
        val pulso = if (acessFlash == 0)
            0.82f + 0.18f * sin(t * 2.6f) else 0.9f
        var nr = 168; var ng = 85; var nb = 247 // roxo neon
        var mr = 236; var mg = 72; var mb = 180 // magenta
        when (cenario) {
            3 -> { nr = 96; ng = 165; nb = 250
                   mr = 150; mg = 120; mb = 255 }
            4 -> { nr = 255; ng = 176; nb = 92
                   mr = 190; mg = 110; mb = 255 }
        }
        p.style = Paint.Style.FILL
        // Tubos verticais de neon nas duas laterais + halo
        for (lado in 0..1) {
            val x = if (lado == 0) 46f else VW - 46f
            for (camada in 0..2) {
                val larg = 26f - camada * 8f
                p.color = Color.argb(
                    ((34 - camada * 8) * pulso).toInt()
                        .coerceIn(0, 255),
                    if (lado == 0) nr else mr,
                    if (lado == 0) ng else mg,
                    if (lado == 0) nb else mb)
                retTemp.set(x - larg / 2f, 96f,
                    x + larg / 2f, CHAO - 18f)
                c.drawRoundRect(retTemp, larg / 2f,
                    larg / 2f, p)
            }
            p.color = Color.argb((210 * pulso).toInt()
                .coerceIn(0, 255), 245, 240, 255)
            retTemp.set(x - 2.5f, 104f, x + 2.5f, CHAO - 26f)
            c.drawRoundRect(retTemp, 2.5f, 2.5f, p)
            // Reflexo do tubo no piso (faixa vertical apagando)
            for (k in 0..3) {
                p.color = Color.argb(
                    ((52 - k * 12) * pulso).toInt()
                        .coerceIn(0, 255),
                    if (lado == 0) nr else mr,
                    if (lado == 0) ng else mg,
                    if (lado == 0) nb else mb)
                retTemp.set(x - 13f + k * 2f,
                    CHAO + 8f + k * 13f,
                    x + 13f - k * 2f, CHAO + 20f + k * 13f)
                c.drawOval(retTemp, p)
            }
        }
        // Luminarias quentes penduradas (cone de luz do bar)
        for (i in 0..2) {
            val x = 240f + i * 240f
            val balanco = sin(t * 0.9f + i * 2.1f) * 5f
            p.style = Paint.Style.STROKE; p.strokeWidth = 2.5f
            p.color = Color.argb(150, 20, 14, 30)
            c.drawLine(x, 0f, x + balanco, 66f, p)
            p.style = Paint.Style.FILL
            caminhoTemp.reset()
            caminhoTemp.moveTo(x + balanco - 30f, 92f)
            caminhoTemp.lineTo(x + balanco + 30f, 92f)
            caminhoTemp.lineTo(x + balanco + 92f, CHAO - 60f)
            caminhoTemp.lineTo(x + balanco - 92f, CHAO - 60f)
            caminhoTemp.close()
            p.color = Color.argb((20 * pulso).toInt()
                .coerceIn(0, 255), 255, 205, 130)
            c.drawPath(caminhoTemp, p)
            p.color = Color.rgb(38, 28, 52)
            caminhoTemp.reset()
            caminhoTemp.moveTo(x + balanco - 24f, 92f)
            caminhoTemp.lineTo(x + balanco + 24f, 92f)
            caminhoTemp.lineTo(x + balanco + 12f, 64f)
            caminhoTemp.lineTo(x + balanco - 12f, 64f)
            caminhoTemp.close()
            c.drawPath(caminhoTemp, p)
            p.color = Color.argb((225 * pulso).toInt()
                .coerceIn(0, 255), 255, 224, 160)
            c.drawCircle(x + balanco, 94f, 7f, p)
            p.color = Color.argb((60 * pulso).toInt()
                .coerceIn(0, 255), 255, 205, 130)
            c.drawCircle(x + balanco, 94f, 17f, p)
        }
        // Filete de neon roxo rente ao piso (linha do palco)
        p.color = Color.argb((120 * pulso).toInt()
            .coerceIn(0, 255), nr, ng, nb)
        c.drawRect(0f, CHAO + 13f, VW, CHAO + 16f, p)
        p.color = Color.argb((46 * pulso).toInt()
            .coerceIn(0, 255), mr, mg, mb)
        c.drawRect(0f, CHAO + 16f, VW, CHAO + 24f, p)
        // Moldura de primeiro plano: pilares escuros nas
        // bordas (quem assiste de dentro do bar)
        for (lado in 0..1) {
            val x0 = if (lado == 0) 0f else VW - 26f
            p.color = Color.argb(168, 6, 3, 14)
            c.drawRect(x0, 0f, x0 + 26f, VH, p)
            p.color = Color.argb((90 * pulso).toInt()
                .coerceIn(0, 255),
                if (lado == 0) nr else mr,
                if (lado == 0) ng else mg,
                if (lado == 0) nb else mb)
            c.drawRect(if (lado == 0) 26f else VW - 29f, 0f,
                if (lado == 0) 29f else VW - 26f, VH, p)
        }
    }

    // tipo video de luta 2D. (0.9.32: parallax leve, zoom 3%.)
    private fun desenharCenario(c: Canvas) {
""",
)

ALVO.write_text(src, encoding="utf-8")
print("parte 1 ok", len(src))
