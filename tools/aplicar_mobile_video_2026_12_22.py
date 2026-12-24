#!/usr/bin/env python3
"""Aplica correcoes Mobile 2026-12-22 (pegada do video sobre a base
atual, sem mexer em mecanica/animacao quadro a quadro):
preload intercalado por prioridade que cabe no cache + teto
adaptativo + LUT quantizar pixel-identica, HUD fino sem chip
duplicado, controles menores/transparentes com toque preservado,
narrador TTS pt-BR armado no inicio da luta valendo com som ligado
(TalkBack separado), desafios total 60, menos poluicao de efeitos.
Substituicoes exatas com contagem conferida; falha se algo mudou."""
import pathlib, re, sys

F = pathlib.Path(__file__).resolve().parent.parent / (
    "app/src/main/java/br/com/darknessmetal7/guigofighters/"
    "MainActivity.kt")
s = F.read_text(encoding="utf-8")
orig = s

def troca(velho, novo, n=1):
    global s
    c = s.count(velho)
    if c != n:
        sys.exit(f"FALHOU contagem {c}!={n}: {velho[:90]!r}")
    s = s.replace(velho, novo)

# ---------- import ActivityManager (teto adaptativo) ----------
troca("import android.app.Activity\n",
      "import android.app.Activity\nimport android.app.ActivityManager\n")

# ---------- narrador TTS: som ligado manda, TalkBack separado ----------
troca("""    // Narrador TTS pt-BR (preguicoso, so no 1o marco de combo;
    // nunca na abertura). Sem voz pt-BR no aparelho, desliga
    // sozinho e o anuncio de acessibilidade continua valendo.""",
"""    // Narrador TTS pt-BR armado no INICIO da luta (2026-12-22,
    // pegada do video: o primeiro marco de 5 ja fala), valendo
    // com o som ligado; a leitura de acessibilidade cuida so
    // dos anuncios TalkBack, separados. Sem voz pt-BR no
    // aparelho, desliga sozinho e o TalkBack continua valendo.""")

troca("""    /** 0.160.0 narrador do combo em pt-BR: texto do
     *  HUD e anuncio falado (TalkBack, se a leitura
     *  de acessibilidade estiver ligada) nos marcos
     *  5/10/15... -- 1x por marco, sem spam. Vale
     *  pros dois lados, treino/desafios e pro
     *  convidado do PvP/replay (snapshot). Attract
     *  (demo) nao anuncia. Sem TTS/voz imitada. */
    private fun textoNarradorCombo(): String =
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
                ttsNarrador = TextToSpeech(context) { status ->""",
"""    /** Narrador do combo em pt-BR (0.160.0; 2026-12-22
     *  pegada do video): marcos 5/10/15..., 1x por marco,
     *  sem spam, pros dois lados, treino/desafios e pro
     *  convidado do PvP/replay (snapshot). A VOZ (TTS
     *  pt-BR do Android, nao e voz gravada) vale com o
     *  som ligado, sem depender da leitura de
     *  acessibilidade; o anuncio TalkBack e separado e
     *  so sai se a leitura estiver ligada e a voz nao
     *  falar (nunca os dois juntos). Attract nao anuncia.
     *  O motor e armado no inicio da luta
     *  (armarNarradorCombo, chamado do preload) pra o
     *  primeiro marco de 5 falar de verdade. */
    private fun textoNarradorCombo(): String =
        "Combinação de $comboHits golpes!"
    private fun narrarCombo() {
        if (comboHits < 5 || comboHits % 5 != 0) return
        if (attractAtivo) return
        if (somLigado && falarComboTts()) return
        if (!acessLeitura) return
        try {
            announceForAccessibility(textoNarradorCombo())
        } catch (e: Throwable) { }
    }
    /** Arma o motor TTS pt-BR (uma vez) sem falar nada. */
    private fun armarNarradorCombo() {
        if (ttsTentou || attractAtivo) return
        ttsTentou = true
        try {
            ttsNarrador = TextToSpeech(context) { status ->""")

# fecha o bloco extraido: o corpo antigo do callback continua;
# ajustar indentacao/fechamento do trecho seguinte
troca("""                        ttsPronto = false
                        LogJogo.erro("tts_iniciar_falhou", e)
                    }
                }
                return false // 1o marco so arma o motor
            }
            if (!ttsPronto) return false""",
"""                        ttsPronto = false
                        LogJogo.erro("tts_iniciar_falhou", e)
                    }
            }
        } catch (e: Throwable) {
            ttsPronto = false
            LogJogo.erro("tts_armar_falhou", e)
        }
    }
    private fun falarComboTts(): Boolean {
        try {
            if (!ttsTentou) {
                // Reserva: luta comecou sem armar (ex.: som
                // ligado no meio); este marco so arma o motor
                armarNarradorCombo()
                return false
            }
            if (!ttsPronto) return false""")

# ---------- teto adaptativo + LUT ----------
troca("""    private val TETO_CACHE_SPRITES = 28L * 1024L * 1024L""",
"""    // 2026-12-22 teto ADAPTATIVO (fluidez/memoria): 28MiB no
    // aparelho fraco/low-RAM (igual ao teto historico seguro),
    // mais onde ha folga de heap pra o nucleo+assinatura dos
    // dois lutadores caber sem pingue-pongue de LRU. Teto
    // medido: nucleo 30+30 = 30,9-39,2MiB; 44-48MiB segura
    // nucleo+assinatura com folga. largeHeap ja ligado.
    private val TETO_CACHE_SPRITES: Long by lazy {
        tetoCacheAdaptativo()
    }
    private fun tetoCacheAdaptativo(): Long {
        val mib = 1024L * 1024L
        return try {
            val am = context.getSystemService(
                Context.ACTIVITY_SERVICE) as? ActivityManager
            if (am == null || am.isLowRamDevice) 28L * mib
            else when {
                am.largeMemoryClass >= 512 -> 48L * mib
                am.largeMemoryClass >= 384 -> 44L * mib
                am.largeMemoryClass >= 256 -> 40L * mib
                am.largeMemoryClass >= 192 -> 36L * mib
                else -> 28L * mib
            }
        } catch (e: Throwable) { 28L * mib }
    }
    // LUT da quantizacao de paleta (2026-12-22): quantizar(v)
    // so depende de um byte 0..255, entao a tabela de 256
    // entradas e PIXEL A PIXEL IDENTICA a formula antiga
    // ((v*19+127)/255)*255/19, sem divisao por pixel.
    private val LUT_QUANTIZAR = IntArray(256) { v ->
        ((v * 19 + 127) / 255) * 255 / 19
    }""")

# ---------- preload intercalado por prioridade ----------
ini = s.index("    /** 0.56.0: pre-carrega em segundo plano")
fim = s.index("    /** 0.56.0: pressao de memoria", ini)
novo_preload = '''    /** Poses de assinatura (prioridade alta no preload):
     *  as 3 poses proprias de cada lutador original + as
     *  dos novos. So ordem de carga; nenhuma pose nova. */
    private val POSES_ASSINATURA = setOf(
        "d_guarda2", "d_garra", "d_cruzado2",
        "b_carga", "b_punho", "b_retorno",
        "n_chama", "n_giro_baixo", "n_giro_alto",
        "a_aponta", "a_sumico", "a_corte",
        "p_aponta", "p_soco", "p_rastro",
        "m_judo", "m_agarra", "m_palma",
        "js_placa", "js_upgrade", "js_diagnostico",
        "jc_abraco", "jc_turno", "jc_pisada",
        "rn_fala", "rn_compasso", "rn_cutucada",
        "gm_ritmo", "gm_passo", "gm_subida",
        "pv_acelerado", "pv_marcha", "pv_corte")

    /** Prioridade de carga de uma pose (menor = antes):
     *  0 nucleo de luta (30 poses base) + assinatura,
     *  1 resto do corpo base, 2 intermediarios proprios,
     *  3 variantes v15, 4 variantes v25 (movimento
     *  secundario por ultimo). Estavel dentro do nivel. */
    private fun prioridadePreload(pose: String): Int = when {
        pose.endsWith("v25") -> 4
        pose.endsWith("v15") -> 3
        pose in POSES_ASSINATURA -> 0
        else -> {
            val i = POSES_PRELOAD.indexOf(pose)
            when {
                i in 0 until 30 -> 0
                i >= 30 -> 1
                else -> 2
            }
        }
    }

    /** Bytes residentes no cache das pastas dos lutadores
     *  em campo (quem chama nao segura travaSprites). */
    private fun bytesSpritesEmCampo(
            defs: List<LutadorDef>): Long {
        val pastas = defs.map { it.pasta + "/" }
        synchronized(travaSprites) {
            var total = 0L
            for ((chave, bmp) in sprites)
                if (pastas.any { chave.startsWith(it) })
                    total += bmp.allocationByteCount.toLong()
            return total
        }
    }

    /** Pre-carrega em segundo plano as poses dos lutadores
     *  em campo + o cenario (0.56.0; 2026-12-22 refeito o
     *  ORDENAMENTO, sem mudar pose/mecanica/animacao):
     *  antes decodificava o personagem inteiro de um e
     *  depois o do outro (~320MiB) num cache de 28MiB, e
     *  no fim sobravam so poses do SEGUNDO lutador -- o
     *  primeiro decodificava na thread de desenho no meio
     *  da luta. Agora: prioridade (nucleo+assinatura
     *  primeiro, variantes v15/v25 por ultimo), INTERCALADO
     *  pose a pose entre os lutadores em campo, e PARA ao
     *  atingir o orcamento (92% do teto adaptativo) em vez
     *  de expulsar o essencial ja carregado. O que ficar
     *  fora carrega sob demanda igual a antes. Tambem arma
     *  o narrador TTS no inicio da luta (som ligado). */
    private fun precarregarSpritesLuta() {
        if (!this::j1.isInitialized ||
            !this::j2.isInitialized) return
        if (somLigado) armarNarradorCombo()
        val defs = (listOf(j1.def, j2.def) +
            if (j1.assombrado || j2.assombrado)
                listOf(LUTADORES[ASSOMBRADO_IDX])
            else emptyList())
            .distinctBy { it.pasta }
        val geracao = ++geracaoPreload
        Thread {
            try { obterCenario() } catch (e: Throwable) { }
            val listas = defs.map { def ->
                val todas = when (def.pasta) {
                    "guigo" -> POSES_PRELOAD +
                        POSES_PRELOAD_DARKNESS + POSES_PRELOAD_VAR_DARKNESS +
                        POSES_PRELOAD_VAR_GENERICO
                    "rodolpho" -> POSES_PRELOAD +
                        POSES_PRELOAD_BATUTA + POSES_PRELOAD_VAR_BATUTA +
                        POSES_PRELOAD_VAR_GENERICO
                    "nuscas" -> POSES_PRELOAD +
                        POSES_PRELOAD_NUSCAS + POSES_PRELOAD_VAR_NUSCAS +
                        POSES_PRELOAD_VAR_GENERICO
                    "alex" -> POSES_PRELOAD +
                        POSES_PRELOAD_ALEX + POSES_PRELOAD_VAR_ALEX +
                        POSES_PRELOAD_VAR_GENERICO
                    "piu" -> POSES_PRELOAD +
                        POSES_PRELOAD_PIU + POSES_PRELOAD_VAR_PIU +
                        POSES_PRELOAD_VAR_GENERICO
                    "mushi" -> POSES_PRELOAD +
                        POSES_PRELOAD_MUSHI + POSES_PRELOAD_VAR_MUSHI +
                        POSES_PRELOAD_VAR_GENERICO
                    "sombra" -> POSES_PRELOAD +
                        POSES_PRELOAD_SOMBRA + POSES_PRELOAD_VAR_SOMBRA +
                        POSES_PRELOAD_VAR_GENERICO
                    else -> POSES_PRELOAD +
                        (POSES_PRELOAD_NOVOS[def.pasta]
                            ?: emptyList()) + POSES_PRELOAD_VAR_GENERICO
                }
                def to todas.distinct()
                    .withIndex()
                    .sortedWith(compareBy(
                        { prioridadePreload(it.value) },
                        { it.index }))
                    .map { it.value }
            }
            val orcamento = TETO_CACHE_SPRITES * 92L / 100L
            val maior = listas.maxOfOrNull {
                it.second.size } ?: 0
            for (i in 0 until maior) {
                for ((def, poses) in listas) {
                    if (geracao != geracaoPreload)
                        return@Thread
                    if (i >= poses.size) continue
                    // Para ao encostar no orcamento: nao
                    // expulsa o nucleo ja residente de
                    // nenhum dos dois lutadores. Confere
                    // a cada carga (cache pequeno; conferir
                    // de 8 em 8 passava do teto e expulsava
                    // pose do nucleo, medido em simulacao).
                    if (bytesSpritesEmCampo(defs) >=
                            orcamento) return@Thread
                    try { obterSprite(def, 1, poses[i]) }
                    catch (e: Throwable) { }
                }
            }
        }.apply { isDaemon = true }.start()
    }

'''
s = s[:ini] + novo_preload + s[fim:]

# ---------- LUT no tratarPixelArt ----------
troca("""        fun quantizar(v: Int): Int =
            ((v * 19 + 127) / 255) * 255 / 19
""", "")
troca("""            // 0.22.0: quantizar() de verdade (antes era funcao
            // morta: paleta prometida nao era aplicada)
            pixels[i] = Color.argb(alfa,
                quantizar(canal(media + (r - media) * 1.15f)),
                quantizar(canal(media + (g - media) * 1.15f)),
                quantizar(canal(media + (b - media) * 1.15f)))""",
"""            // 0.22.0: quantizacao de verdade; 2026-12-22 via
            // LUT_QUANTIZAR (pixel identico, sem divisao)
            pixels[i] = Color.argb(alfa,
                LUT_QUANTIZAR[canal(media + (r - media) * 1.15f)],
                LUT_QUANTIZAR[canal(media + (g - media) * 1.15f)],
                LUT_QUANTIZAR[canal(media + (b - media) * 1.15f)])""")
troca("""            pixels[i] = Color.argb(255, quantizar(Color.red(px)),
                quantizar(Color.green(px)), quantizar(Color.blue(px)))""",
"""            pixels[i] = Color.argb(255,
                LUT_QUANTIZAR[Color.red(px)],
                LUT_QUANTIZAR[Color.green(px)],
                LUT_QUANTIZAR[Color.blue(px)])""")

# ---------- desafios total 60 ----------
troca('''            "${desafiosFeitos.size}/35", 344f, 172f,''',
'''            "${min(desafiosFeitos.size, 60)}/60", 344f, 172f,''')

# ---------- HUD fino ----------
troca("        val topo = if (ehEliminacao()) 238f else 196f",
      "        val topo = if (ehEliminacao()) 214f else 188f")
troca("""        // HUD estilo KOF 2002 (0.9.32): barras inclinadas com
        // moldura metalica frente a frente, timer grande no meio,
        // rounds em losango e barra de energia com stocks
        // embaixo. Retrato do rosto Opcao A (0.30.4, escolha do
        // Guigo): foto fixa quadrada de 80px abaixo da ponta
        // externa da barra, nome ao lado. A faixa escura atras
        // vem do desenharCenario.""",
"""        // HUD fino na pegada do video (2026-12-22, sobre a
        // base KOF 2002 0.9.32): barra de vida mais fina,
        // retrato pequeno no canto com nome ao lado, timer
        // central menor, energia embaixo e SEM chip
        // duplicado do lutador em campo (chips so dos
        // companheiros fora de campo, menores). Mecanicas,
        // medidores GUARDA/TONTURA e energia intactos.""")
# timer menor
troca("""        p.color = Color.argb(150, 0, 0, 0)
        retTemp2.set(439f, 12f, 527f, 86f)
        c.drawRoundRect(retTemp2, 10f, 10f, p)
        retTemp.set(436f, 8f, 524f, 82f)
        caixa(c, retTemp, Color.argb(235, 8, 6, 20),
            Color.rgb(250, 204, 21), 10f)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2f
        p.color = Color.rgb(120, 90, 30)
        retTemp2.set(441f, 13f, 519f, 77f)
        c.drawRoundRect(retTemp2, 7f, 7f, p)""",
"""        p.color = Color.argb(150, 0, 0, 0)
        retTemp2.set(447f, 10f, 519f, 72f)
        c.drawRoundRect(retTemp2, 9f, 9f, p)
        retTemp.set(444f, 6f, 516f, 68f)
        caixa(c, retTemp, Color.argb(235, 8, 6, 20),
            Color.rgb(250, 204, 21), 9f)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2f
        p.color = Color.rgb(120, 90, 30)
        retTemp2.set(449f, 11f, 511f, 63f)
        c.drawRoundRect(retTemp2, 6f, 6f, p)""")
troca('''        textoContornoSelecao(c, tempoTxt, 480f, 66f, 50f,''',
      '''        textoContornoSelecao(c, tempoTxt, 480f, 54f, 42f,''')
# rotulos laterais acompanham o retrato menor
s = s.replace('114f, 124f, 17f, Color.rgb(250,204,21), Paint.Align.LEFT)',
              '92f, 116f, 15f, Color.rgb(250,204,21), Paint.Align.LEFT)')
s = s.replace('"estilo ${j1.def.nome}", 114f, 124f, 16f,',
              '"estilo ${j1.def.nome}", 92f, 116f, 15f,')
troca('''            rotuloFormato() + " · LUTA $round",
            480f, 96f, 17f, Color.rgb(250, 204, 21))''',
'''            rotuloFormato() + " · LUTA $round",
            480f, 122f, 15f, Color.rgb(250, 204, 21))''')
s = s.replace('114f, 124f, 18f,', '92f, 116f, 15f,')
# retrato 60px + nome 24
troca("""        // Retrato Opcao A (0.30.4): foto fixa quadrada de 80px
        // abaixo da ponta externa da barra (KOF classico),
        // moldura amarela a esquerda e vermelha a direita,
        // nome ao lado do rosto
        desenharRetrato(c, j1.def, j1.skin,
            RectF(24f, 62f, 104f, 142f), chefe = j1.assombrado,
            corMoldura = Color.rgb(250, 204, 21))
        desenharRetrato(c, j2.def, j2.skin,
            RectF(856f, 62f, 936f, 142f),
            silhueta = j2.assombrado, chefe = j2.assombrado,
            corMoldura = Color.rgb(248, 113, 113))""",
"""        // Retrato pequeno no canto (2026-12-22, video):
        // foto fixa quadrada de 60px abaixo da ponta
        // externa da barra, moldura amarela a esquerda e
        // vermelha a direita, nome ao lado do rosto
        desenharRetrato(c, j1.def, j1.skin,
            RectF(24f, 64f, 84f, 124f), chefe = j1.assombrado,
            corMoldura = Color.rgb(250, 204, 21))
        desenharRetrato(c, j2.def, j2.skin,
            RectF(876f, 64f, 936f, 124f),
            silhueta = j2.assombrado, chefe = j2.assombrado,
            corMoldura = Color.rgb(248, 113, 113))""")
troca("""            texto(c, nomeExibido(j1),
                114f + deslocContornoX[k],
                100f + deslocContornoY[k], 30f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2),
                846f + deslocContornoX[k],
                100f + deslocContornoY[k], 30f,
                Color.BLACK, Paint.Align.RIGHT)
        }
        texto(c, nomeExibido(j1), 114f, 100f, 30f, Color.WHITE,
            Paint.Align.LEFT)
        texto(c, nomeExibido(j2),
            846f, 100f, 30f, Color.WHITE, Paint.Align.RIGHT)""",
"""            texto(c, nomeExibido(j1),
                92f + deslocContornoX[k],
                92f + deslocContornoY[k], 24f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2),
                868f + deslocContornoX[k],
                92f + deslocContornoY[k], 24f,
                Color.BLACK, Paint.Align.RIGHT)
        }
        texto(c, nomeExibido(j1), 92f, 92f, 24f, Color.WHITE,
            Paint.Align.LEFT)
        texto(c, nomeExibido(j2),
            868f, 92f, 24f, Color.WHITE, Paint.Align.RIGHT)""")
troca('''            else "estilo ${j2.def.nome}", 846f, 124f, 16f,''',
      '''            else "estilo ${j2.def.nome}", 868f, 116f, 15f,''')
# losangos de round mais altos/menores
troca("""                caminhoTemp.moveTo(cx, 76f)
                caminhoTemp.lineTo(cx + 11f, 88f)
                caminhoTemp.lineTo(cx, 100f)
                caminhoTemp.lineTo(cx - 11f, 88f)""",
"""                caminhoTemp.moveTo(cx, 62f)
                caminhoTemp.lineTo(cx + 9f, 72f)
                caminhoTemp.lineTo(cx, 82f)
                caminhoTemp.lineTo(cx - 9f, 72f)""")
# pausa menor, logo sob o timer fino
troca("""            val r = RectF(456f, 104f, 504f, 140f)
            botoes["pausa"] = r
            caixa(c, r, Color.argb(170, 20, 10, 38),
                Color.rgb(139, 92, 246), 10f)
            texto(c, "II", 480f, 131f, 24f, Color.WHITE)""",
"""            val r = RectF(458f, 76f, 502f, 108f)
            botoes["pausa"] = r
            caixa(c, r, Color.argb(150, 20, 10, 38),
                Color.rgb(139, 92, 246), 9f)
            texto(c, "II", 480f, 101f, 20f, Color.WHITE)""")
# chips: menores e sem o lutador em campo (duplicado)
troca("""    /**
     * HUD dos times (formatos): retrato + nome dos N de cada
     * lado embaixo do nome de quem esta lutando. Quem ja caiu
     * fica apagado, riscado e com X; quem esta em campo tem a
     * borda acesa (amarela voce, vermelha CPU).
     */""",
"""    /**
     * HUD dos times (formatos): chips MENORES so dos
     * companheiros FORA de campo (2026-12-22, video: sem
     * chip duplicado -- quem esta lutando ja tem retrato
     * + nome no HUD principal; no 1v1 solo nao sobra chip
     * nenhum). Quem ja caiu fica apagado, riscado e com X.
     */""")
troca("""            val r = RectF(x, 148f, x + 104f, 190f)
            caixa(c, r, Color.argb(205, 12, 6, 28),
                if (emCampo) corBorda else Color.rgb(90, 70, 130), 7f)
            desenharRetrato(c, LUTADORES[indice], skin,
                RectF(x + 3f, 151f, x + 37f, 187f))""",
"""            val r = RectF(x, 128f, x + 92f, 164f)
            caixa(c, r, Color.argb(190, 12, 6, 28),
                if (emCampo) corBorda else Color.rgb(90, 70, 130), 7f)
            desenharRetrato(c, LUTADORES[indice], skin,
                RectF(x + 3f, 131f, x + 31f, 161f))""")
troca("""            texto(c, nomeVisivelIdx(indice), x + 40f, 174f,""",
      """            texto(c, nomeVisivelIdx(indice), x + 34f, 150f,""")
troca("""                c.drawLine(x + 39f, 169f, x + 101f, 169f, p)
                p.style = Paint.Style.FILL
                texto(c, "✕", x + 20f, 178f, 26f,""",
"""                c.drawLine(x + 33f, 146f, x + 89f, 146f, p)
                p.style = Paint.Style.FILL
                texto(c, "✕", x + 17f, 154f, 20f,""")
troca("""        for ((i, indice) in equipeJogador.withIndex())
            chip(indice, equipeSkinsJogador
                .getOrElse(i) { 1 }, 28f + i * 108f,
                caiuJogador(i), i == idxEquipeJogador,
                Color.rgb(250, 204, 21))
        // Direita alinhada na borda, qualquer que seja o N
        val xDir0 = 932f - equipeCpu.size * 108f + 4f
        for ((i, indice) in equipeCpu.withIndex())
            chip(indice, equipeSkinsCpu.getOrElse(i) { 1 },
                xDir0 + i * 108f,
                caiuCpu(i), i == idxEquipeCpu,
                Color.rgb(248, 113, 113))""",
"""        var slotEsq = 0
        for ((i, indice) in equipeJogador.withIndex()) {
            if (i == idxEquipeJogador) continue // em campo: sem chip
            chip(indice, equipeSkinsJogador
                .getOrElse(i) { 1 }, 24f + slotEsq * 96f,
                caiuJogador(i), false,
                Color.rgb(250, 204, 21))
            slotEsq++
        }
        // Direita alinhada na borda, sem o em campo
        val foraCpu = equipeCpu.indices
            .count { it != idxEquipeCpu }
        var slotDir = 0
        for ((i, indice) in equipeCpu.withIndex()) {
            if (i == idxEquipeCpu) continue
            chip(indice, equipeSkinsCpu.getOrElse(i) { 1 },
                936f - foraCpu * 96f + 4f + slotDir * 96f,
                caiuCpu(i), false,
                Color.rgb(248, 113, 113))
            slotDir++
        }""")
# barra de vida mais fina + % menor
troca("        val y0 = 16f; val y1 = 56f; val incl = 24f",
      "        val y0 = 12f; val y1 = 44f; val incl = 20f")
troca("""            texto(c, rotulo, rx + 1.5f, y0 + 27f,
                19f, Color.BLACK, alinh)
            texto(c, rotulo, rx, y0 + 25.5f, 19f,
                Color.WHITE, alinh)""",
"""            texto(c, rotulo, rx + 1.5f, y0 + 22f,
                16f, Color.BLACK, alinh)
            texto(c, rotulo, rx, y0 + 20.5f, 16f,
                Color.WHITE, alinh)""")
# guarda/tontura acompanham (47-53 / 55-61, x a partir do nome)
troca("""        val x0 = if (esquerda) 114f else 556f
        val larg = 290f
        // 0.57.0 guarda 60-67 e tontura 69-76 empilhadas
        val y0 = 60f; val y1 = 67f""",
"""        val x0 = if (esquerda) 92f else 578f
        val larg = 290f
        // 2026-12-22 guarda 47-53 e tontura 55-61 sob a
        // barra de vida fina, sem cobrir retrato/nome
        val y0 = 47f; val y1 = 53f""")
troca("""        val x0 = if (esquerda) 114f else 556f
        val larg = 290f
        val y0 = 69f; val y1 = 76f""",
"""        val x0 = if (esquerda) 92f else 578f
        val larg = 290f
        val y0 = 55f; val y1 = 61f""")
s = s.replace("chips (148+): mora em 69-76, x114-404/556-846.",
              "chips (128+): mora em 55-61, x92-382/578-868.")

# ---------- controles menores/transparentes, toque igual ----------
troca("""        // 0.9.33: mesmo layout aprovado (D-pad esquerda, SOCO/
        // CHUTE/ESPECIAL em linha, TAUNT no meio), so menores e
        // mais translucidos pra nao cobrir o lutador grande.
        // A area de toque continua generosa (raio + 9).""",
"""        // Mesmo layout aprovado (D-pad esquerda, SOCO/CHUTE/
        // ESPECIAL em linha, TAUNT no meio); 2026-12-22
        // desenho menor e mais transparente na pegada do
        // video, sem cobrir o lutador -- a AREA DE TOQUE
        // continua a mesma de antes (margem maior compensa
        // o raio visual menor: 32+17 = 49 = 40+9).""")
troca("""        val posicoes = arrayOf(
            floatArrayOf(690f, 424f, 40f),
            floatArrayOf(795f, 424f, 40f),
            floatArrayOf(900f, 424f, 40f),
            floatArrayOf(480f, 472f, 34f))""",
"""        val posicoes = arrayOf(
            floatArrayOf(706f, 438f, 32f),
            floatArrayOf(802f, 438f, 32f),
            floatArrayOf(898f, 438f, 32f),
            floatArrayOf(480f, 468f, 28f))""")
troca("""        for (acao in 0..3) {
            val pos = posicoes[mapaToque[acao]]
            botaoRedondo(c, acoesControle[acao],
                pos[0], pos[1], pos[2] * escalaToque,
                rotulos[acao], cores[acao])
        }""",
"""        for (acao in 0..3) {
            val pos = posicoes[mapaToque[acao]]
            // Margem de toque compensa o desenho menor:
            // acao 32+17=49, taunt 28+15=43 (iguais a antes)
            val margem = if (pos[2] < 32f) 15f else 17f
            botaoRedondo(c, acoesControle[acao],
                pos[0], pos[1], pos[2] * escalaToque,
                rotulos[acao], cores[acao],
                margemToque = margem * escalaToque)
        }""")
troca("""    private fun desenharDirecionalArcade(c: Canvas) {
        // Cruz unica menor/translucida (0.9.33): centro (120,404),
        // total visual 170x170; area de toque segue a antiga.
        botoes["direcional"] = RectF(21f, 295f, 219f, 493f)""",
"""    private fun desenharDirecionalArcade(c: Canvas) {
        // Cruz desenhada a 82% e mais transparente
        // (2026-12-22, video), centro (120,404); a area de
        // toque (botoes/pontoNoDirecional/atualizarDirecional)
        // segue EXATAMENTE a antiga.
        botoes["direcional"] = RectF(21f, 295f, 219f, 493f)
        c.save()
        c.translate(120f, 404f)
        c.scale(0.82f, 0.82f)
        c.translate(-120f, -404f)""")
troca("""        p.color = Color.argb(88, 20, 10, 38); c.drawPath(cruz, p)
        // Braco aceso conforme a direcao segurada (diagonal acende dois)
        p.color = Color.argb(200, 109, 40, 217)""",
"""        p.color = Color.argb(62, 20, 10, 38); c.drawPath(cruz, p)
        // Braco aceso conforme a direcao segurada (diagonal acende dois)
        p.color = Color.argb(170, 109, 40, 217)""")
troca("""        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(210, 168, 85, 247); c.drawPath(cruz, p)
        p.style = Paint.Style.FILL
        // Miolo da manete
        p.color = Color.argb(200, 46, 16, 101); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(220, 216, 180, 254); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(160, 255, 255, 255); c.drawCircle(112f, 396f, 7f, p)
        texto(c, "▲", 120f, 356f, 30f, Color.WHITE)
        texto(c, "▼", 120f, 472f, 30f, Color.WHITE)
        texto(c, "◀", 63f, 416f, 30f, Color.WHITE)
        texto(c, "▶", 177f, 416f, 30f, Color.WHITE)
    }""",
"""        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(155, 168, 85, 247); c.drawPath(cruz, p)
        p.style = Paint.Style.FILL
        // Miolo da manete
        p.color = Color.argb(150, 46, 16, 101); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(175, 216, 180, 254); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(120, 255, 255, 255); c.drawCircle(112f, 396f, 7f, p)
        val seta = Color.argb(200, 255, 255, 255)
        texto(c, "▲", 120f, 356f, 30f, seta)
        texto(c, "▼", 120f, 472f, 30f, seta)
        texto(c, "◀", 63f, 416f, 30f, seta)
        texto(c, "▶", 177f, 416f, 30f, seta)
        c.restore()
    }""")
troca("""    private fun botaoRedondo(c: Canvas, nome: String, cx: Float, cy: Float,
                             raio: Float, rotulo: String, cor: Int) {
        // Toque um pouco maior que o desenho (botao menor, dedo igual)
        botoes[nome] = RectF(cx - raio - 9f, cy - raio - 9f,
            cx + raio + 9f, cy + raio + 9f)""",
"""    private fun botaoRedondo(c: Canvas, nome: String, cx: Float, cy: Float,
                             raio: Float, rotulo: String, cor: Int,
                             margemToque: Float = 9f) {
        // Toque maior que o desenho (botao visual menor,
        // dedo igual): margem compensa o raio reduzido
        botoes[nome] = RectF(cx - raio - margemToque,
            cy - raio - margemToque,
            cx + raio + margemToque, cy + raio + margemToque)""")
troca("""        p.color = if (ativo) cor else Color.argb(88, 20, 10, 38)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f
        p.color = Color.argb(215, Color.red(cor), Color.green(cor),
            Color.blue(cor))""",
"""        p.color = if (ativo) cor else Color.argb(62, 20, 10, 38)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(165, Color.red(cor), Color.green(cor),
            Color.blue(cor))""")
troca("        p.color = Color.argb(if (ativo) 90 else 55, 255, 255, 255)",
      "        p.color = Color.argb(if (ativo) 80 else 38, 255, 255, 255)")
troca('''        texto(c, rotulo, cx, cy + 5f, if (rotulo.length > 5) 14f else 16f, Color.WHITE)''',
      '''        texto(c, rotulo, cx, cy + 5f, if (rotulo.length > 5) 12.5f else 14f, Color.WHITE)''')

# ---------- contraste/efeitos sem poluicao ----------
# veu do palco mais firme atras dos lutadores (2 sitios)
troca("Color.argb(52, 5, 3, 14), Color.argb(8, 5, 3, 14),",
      "Color.argb(74, 5, 3, 14), Color.argb(10, 5, 3, 14),", n=1)
troca("""                    Color.argb(52, 5, 3, 14),
                    Color.argb(8, 5, 3, 14),""",
"""                    Color.argb(74, 5, 3, 14),
                    Color.argb(10, 5, 3, 14),""")
# faixa do HUD acompanha o HUD fino
troca("        c.drawRect(0f, 0f, VW, 128f, p)",
      "        c.drawRect(0f, 0f, VW, 104f, p)")
# ambiente na frente: menos pontinhos sobre os lutadores
troca("        val n = if (frente) 14 else 22",
      "        val n = if (frente) 8 else 22")
troca("            val alfa = (if (frente) 46 else 70) +",
      "            val alfa = (if (frente) 26 else 70) +")
# faiscas: hierarquia mantida, menos pontinhos soltos
troca("""        val f = forca.coerceIn(0.4f, 1.9f)
        val n = (4f + f * 8f).toInt().coerceIn(7, 20)""",
"""        val f = forca.coerceIn(0.4f, 1.9f)
        // 2026-12-22 menos pontinhos poluindo (video):
        // hierarquia por forca mantida, contagem menor
        val n = (3f + f * 6f).toInt().coerceIn(6, 15)""")
troca("""    private fun faiscas(x: Float, y: Float, cor: Int) {
        for (i in 0 until 20) {""",
"""    private fun faiscas(x: Float, y: Float, cor: Int) {
        for (i in 0 until 12) {""")
# poeira: nuvem mais discreta
troca("                    p.color = Color.argb((72 * frac).toInt(),",
      "                    p.color = Color.argb((44 * frac).toInt(),")

assert s != orig
F.write_text(s, encoding="utf-8")
print("OK aplicado", len(orig), "->", len(s))
