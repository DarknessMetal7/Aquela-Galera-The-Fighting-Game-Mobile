package br.com.darknessmetal7.guigofighters

import android.app.Activity
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Typeface
import android.media.AudioManager
import android.media.AudioAttributes
import android.media.AudioFormat
import android.media.AudioTrack
import android.media.ToneGenerator
import android.os.Bundle
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

/**
 * Real Fighters Mobile 0.9.14 (antes Guigo Fighters) - Darkness Of The Moon (personagem do Guigo,
 * magia das trevas) e Batuta, O Barbudo (personagem do Rodolpho, Tank lento
 * de golpes fortes, tipo Hugo do SFIII: 3rd Strike) e Nuscas Samambaia
 * (atacante e meio Tank, golpes de samambaia + tecnologia) e Piu
 * Poi Pangua (comico musical; instrumentos so aparecem nos golpes).
 * Menu classico tipo KOF, selecao com troca de skin, luta no cenario de
 * pratica com grade, barras de vida/energia, timer, rounds, CPU simples,
 * Sprites em assets/sprites/<personagem>/skin<N>/<pose>.png, das
 * folhas de poses aprovadas por ele; cenario/HUD desenhados por codigo.
 * Sem INTERNET, pt-BR.
 */
class MainActivity : Activity() {
    private lateinit var jogo: JogoView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        @Suppress("DEPRECATION")
        window.decorView.systemUiVisibility =
            View.SYSTEM_UI_FLAG_FULLSCREEN or
                View.SYSTEM_UI_FLAG_HIDE_NAVIGATION or
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
        jogo = JogoView(this)
        setContentView(jogo)
    }

    override fun onPause() {
        super.onPause()
        jogo.pausarLoop()
    }

    override fun onResume() {
        super.onResume()
        jogo.retomarLoop()
    }
}

enum class Tela { TITULO, MENU, SELECAO, LUTA, OPCOES, CREDITOS }
enum class Modo { ARCADE, VERSUS, TREINO }

data class LutadorDef(
    val nome: String,
    val titulo: String,
    val apelido: String = "",
    val nomeCompleto: String = nome,
    val pele: Int,
    val cabelo: Int,
    val roupa: Int,
    val calca: Int,
    val aura: Int,
    // Pasta dos sprites e nomes das skins
    val pasta: String = "guigo",
    val skins: List<String> = emptyList(),
    // Atributos do arquetipo (padrao = Guigo rapido/magia; Rodolpho Tank
    // tem mais vida/dano e e mais lento, com recuperacao maior)
    val vidaMax: Float = 100f,
    val velocidade: Float = 300f,      // andar (px/s)
    val puloVy: Float = 780f,          // impulso do pulo
    val gravidade: Float = 2100f,
    val danoSoco: Float = 5f,
    val danoChute: Float = 8f,
    val danoEspecial: Float = 12f,
    val velEspecial: Float = 520f,     // velocidade do projetil
    val durSoco: Float = 0.28f,        // duracao total = recuperacao
    val durChute: Float = 0.42f,
    val durEspecial: Float = 0.5f
)

val LUTADORES = listOf(
    LutadorDef("DARKNESS", "Magia das Trevas", apelido = "Of The Moon",
        nomeCompleto = "DARKNESS OF THE MOON", Color.rgb(232, 190, 160), Color.rgb(88, 28, 135),
        Color.rgb(18, 18, 24), Color.rgb(38, 44, 66), Color.rgb(168, 85, 247),
        pasta = "guigo",
        skins = listOf("Trevas Profundas", "Colete Metal", "Camisa Roxa",
            "Correntes", "Aura Intensa")),
    // Tank: vida 130, dano alto, andar/pulo lentos, recuperacao maior
    LutadorDef("BATUTA", "Tank", apelido = "O Barbudo",
        nomeCompleto = "BATUTA, O BARBUDO", Color.rgb(226, 172, 138), Color.rgb(36, 28, 26),
        Color.rgb(22, 22, 26), Color.rgb(30, 30, 36), Color.rgb(239, 68, 68),
        pasta = "rodolpho",
        skins = listOf("Classic", "Rock", "Metal", "Street", "Beach Bar"),
        vidaMax = 130f, velocidade = 205f, puloVy = 620f, gravidade = 2400f,
        danoSoco = 8f, danoChute = 13f, danoEspecial = 18f, velEspecial = 430f,
        durSoco = 0.42f, durChute = 0.62f, durEspecial = 0.7f),
    // Atacante meio Tank: vida 115, dano alto, velocidade media;
    // serio, mexe com computador (hardware/software); Samambaia porque e lerdo/fala lento
    // especial = janela de codigo/erro verde
    LutadorDef("NUSCAS", "Atacante Meio Tank", apelido = "Samambaia",
        nomeCompleto = "NUSCAS SAMAMBAIA", Color.rgb(214, 164, 128), Color.rgb(28, 24, 22),
        Color.rgb(52, 84, 44), Color.rgb(36, 40, 48), Color.rgb(74, 222, 128),
        pasta = "nuscas",
        skins = listOf("Camiseta Verde", "Regata Preta", "Xadrez",
            "Computador", "Aura Samambaia"),
        vidaMax = 115f, velocidade = 255f, puloVy = 720f, gravidade = 2250f,
        danoSoco = 7f, danoChute = 11f, danoEspecial = 16f, velEspecial = 500f,
        durSoco = 0.34f, durChute = 0.5f, durEspecial = 0.55f),
    // Comico musical rapido: vida 90, dano menor, recuperacao curta;
    // especial = nota musical (botao SOM)
    LutadorDef("PIU", "Cômico Musical", apelido = "Pói Pangua",
        nomeCompleto = "PIU PÓI PANGUA", Color.rgb(214, 164, 128), Color.rgb(28, 24, 22),
        Color.rgb(29, 78, 216), Color.rgb(24, 24, 32), Color.rgb(56, 189, 248),
        pasta = "piu",
        skins = listOf("Camiseta Azul", "Boné Virado", "Regata Azul",
            "Moletom Azul", "Aura Azul"),
        vidaMax = 90f, velocidade = 345f, puloVy = 830f, gravidade = 2050f,
        danoSoco = 4f, danoChute = 6f, danoEspecial = 10f, velEspecial = 560f,
        durSoco = 0.22f, durChute = 0.34f, durEspecial = 0.42f)
)

// Oponente e o proximo da lista (Darkness -> Batuta -> Nuscas -> Piu -> ...)
fun outroLutador(i: Int): Int = (i + 1) % LUTADORES.size

class Projetil(var x: Float, var y: Float, val vx: Float, val dono: Int, val dano: Float,
    val folhaTech: Boolean = false, val notaMusical: Boolean = false)

class Lutador(val def: LutadorDef, var x: Float, val lado: Int, val skin: Int = 1) {
    var y = 0f                 // altura acima do chao (0 = no chao)
    var vx = 0f
    var vy = 0f
    var virado = if (lado == 0) 1 else -1
    var vida = def.vidaMax
    var energia = 30f
    var agachado = false
    var andando = 0            // -1, 0, 1
    var ataque = 0             // 0 nenhum, 1 soco, 2 chute, 3 especial, 4 taunt
    var ataqueT = 0f           // tempo restante do ataque
    var ataqueDur = 0f         // duracao total do ataque atual
    var jaAcertou = false
    var hitstun = 0f
    var defendendo = false
    var vitorias = 0
    var caido = false
    var piscar = 0f
    var lagT = 0f        // Nuscas: lag proposital no oponente (lento)
    var invulnT = 0f     // Darkness: teleporte
    var dancaT = 0f      // Piu: danca comica musical

    fun ocupado(): Boolean = ataque > 0 || hitstun > 0f || caido
    fun noChao(): Boolean = y <= 0.5f
}

class JogoView(context: Context) : View(context) {

    // Resolucao virtual: tudo e desenhado em 960x540 e escalado pra tela.
    private val VW = 960f
    private val VH = 540f
    private val CHAO = 452f

    private val p = Paint(Paint.ANTI_ALIAS_FLAG)
    private var tela = Tela.TITULO
    private var modo = Modo.ARCADE
    private var tempoGlobal = 0f
    private var ultimoMs = 0L
    private var rodando = false

    // Opcoes
    private var tempoRound = 60
    private var dificuldade = 1   // 0 facil, 1 normal, 2 dificil
    private var somLigado = true
    private var musicaLigada = true
    private var cenarioOpcao = 0 // 0 aleatorio 1 grade 2 bar 3 terror
    private var cenario = 1
    private val cenariosBmp = mutableMapOf<Int, Bitmap?>()
    private var musicaTrack: AudioTrack? = null
    private var arcadeEtapa = 0
    private var arcadeOponentes = listOf<Int>()
    private var campeao = false
    private var comboHits = 0
    private var comboT = 0f
    private var comboSeq = mutableListOf<Int>()
    private var comboTextoT = 0f
    private var opcoesDeLuta = false
    private var tom: ToneGenerator? = null

    // Menu / selecao
    private val opcoesMenu = listOf("ARCADE", "VERSUS", "TREINO", "OPÇÕES", "CRÉDITOS")
    private var selJogador = 0
    private var selCpu = 1
    // Roleta do "?" flamejante no centro da grade: cicla os lutadores
    // por um instante e para num sorteado (modo aleatorio)
    private var roletaAtiva = false
    private var roletaT = 0f
    private var roletaPassoT = 0f
    // Skin escolhida por lutador (1 = primeira); CPU sorteia a dela
    private val skinEscolhida = IntArray(LUTADORES.size) { 1 }

    // Luta
    private lateinit var j1: Lutador
    private lateinit var j2: Lutador
    private var round = 1
    private var timer = 60f
    private var fase = 0          // 0 anuncio, 1 lutando, 2 fim do round, 3 fim da partida
    private var faseT = 0f
    private var anuncio = ""
    private var pausado = false
    private var mostrandoComandos = false
    private var vencedorRound: Lutador? = null
    private var tremor = 0f
    private val projeteis = mutableListOf<Projetil>()
    private val particulas = mutableListOf<FloatArray>() // x,y,vx,vy,vida,cor
    private var cpuT = 0f
    private var cpuAcao = 0

    // Entrada (botoes virtuais): nome -> apertado
    private val botoes = mutableMapOf<String, RectF>()
    private val apertados = mutableSetOf<String>()
    private val ponteiros = mutableMapOf<Int, String>()
    // Direcional arcade: direcoes ativas por dedo (permite diagonal e
    // segurar direcao com um dedo enquanto aperta acao com outro)
    private val direcoesPorPonteiro = mutableMapOf<Int, MutableSet<String>>()
    private var toqueMenu: Pair<Float, Float>? = null

    // Sprites por personagem/skin/pose, carregados sob demanda e em cache
    // (10 skins x 10 poses nao precisam ficar todas na memoria)
    private var logoBmp: Bitmap? = null
    private var logoTentou = false
    private val sprites = mutableMapOf<String, Bitmap>()
    private val spritesFaltando = mutableSetOf<String>()

    init {
        isFocusable = true
        try {
            tom = ToneGenerator(AudioManager.STREAM_MUSIC, 55)
        } catch (e: Exception) {
            tom = null
        }
    }

    fun pausarLoop() { rodando = false; pararMusica() }
    fun retomarLoop() {
        if (!rodando) {
            rodando = true
            ultimoMs = System.currentTimeMillis()
            post(loop)
            iniciarMusica()
        }
    }

    private val loop = object : Runnable {
        override fun run() {
            if (!rodando) return
            val agora = System.currentTimeMillis()
            var dt = (agora - ultimoMs) / 1000f
            ultimoMs = agora
            if (dt > 0.05f) dt = 0.05f
            atualizar(dt)
            invalidate()
            postDelayed(this, 16)
        }
    }

    private fun bip(tipo: Int, ms: Int) {
        if (!somLigado) return
        try { tom?.startTone(tipo, ms) } catch (e: Exception) { }
    }

    /** Musica original gerada por codigo: riff metal/arcade em loop
     *  (onda quadrada + bateria de ruido), sem asset de terceiros. */
    private fun iniciarMusica() {
        if (!musicaLigada || musicaTrack != null) return
        try {
            val sr = 22050; val segundos = 8; val total = sr * segundos
            val dados = ShortArray(total)
            val notas = doubleArrayOf(82.4,82.4,98.0,82.4,110.0,82.4,123.5,146.8,
                82.4,82.4,98.0,82.4,164.8,146.8,123.5,98.0)
            for (i in 0 until total) {
                val t = i.toDouble() / sr
                val passo = (t * 4).toInt() % 16
                val f = notas[passo]
                val faseNota = (t * f) % 1.0
                var v = if (faseNota < 0.5) 0.20 else -0.20
                v += kotlin.math.sin(2 * Math.PI * f * 2 * t) * 0.07
                val noPasso = (t * 4) % 1.0
                if (passo % 4 == 0 && noPasso < 0.10) v += kotlin.math.sin(2*Math.PI*55*t)*0.35*(1-noPasso*8)
                if (passo % 2 == 1 && noPasso < 0.05) v += (Random.nextFloat()-0.5f)*0.18
                dados[i] = (v.coerceIn(-0.8,0.8) * 32767).toInt().toShort()
            }
            val track = AudioTrack.Builder()
                .setAudioAttributes(AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_GAME)
                    .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC).build())
                .setAudioFormat(AudioFormat.Builder().setSampleRate(sr)
                    .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                    .setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build())
                .setBufferSizeInBytes(total * 2).setTransferMode(AudioTrack.MODE_STATIC).build()
            track.write(dados, 0, total)
            track.setLoopPoints(0, total, -1)
            track.setVolume(0.55f); track.play()
            musicaTrack = track
        } catch (e: Exception) { musicaTrack = null }
    }
    private fun pararMusica() {
        try { musicaTrack?.stop(); musicaTrack?.release() } catch (e: Exception) { }
        musicaTrack = null
    }

    /** Sprite da pose na skin do lutador; carrega dos assets na 1a vez
     *  ja com tratamento pixel-art estilo SNK/KOF (ver tratarPixelArt). */
    private fun obterSprite(def: LutadorDef, skin: Int, pose: String): Bitmap? {
        val skinOk = skin.coerceIn(1, def.skins.size)
        val chave = "${def.pasta}/skin$skinOk/$pose"
        sprites[chave]?.let { return it }
        if (chave in spritesFaltando) return null
        return try {
            context.assets.open("sprites/$chave.png").use { entrada ->
                BitmapFactory.decodeStream(entrada)
            }?.let { tratarPixelArt(it) }?.also { sprites[chave] = it }
                ?: run { spritesFaltando.add(chave); null }
        } catch (e: Exception) {
            // Sem sprite, cai pro desenho por codigo (reserva)
            spritesFaltando.add(chave)
            null
        }
    }

    /**
     * Tratamento pixel-art estilo SNK/KOF, pra nao parecer PNG colado:
     * reduz pra metade da altura com nearest (pixel grande e crocante
     * ao ampliar na tela), paleta reduzida (canais em degraus), mais
     * contraste e alfa duro (sem halo suave nas bordas). Feito uma vez
     * no carregamento e guardado em cache.
     */
    private fun tratarPixelArt(original: Bitmap): Bitmap {
        val alturaAlvo = 170
        val larguraAlvo = max(1, original.width * alturaAlvo / original.height)
        val reduzido = Bitmap.createScaledBitmap(original, larguraAlvo, alturaAlvo, false)
        val pixels = IntArray(larguraAlvo * alturaAlvo)
        reduzido.getPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        fun canal(v: Int): Int {
            val contraste = ((v - 128) * 1.18f + 128f).toInt().coerceIn(0, 255)
            return (((contraste + 18) / 36) * 36).coerceIn(0, 255)
        }
        for (i in pixels.indices) {
            val px = pixels[i]
            val alfa = Color.alpha(px)
            pixels[i] = if (alfa < 128) 0 else Color.argb(255,
                canal(Color.red(px)), canal(Color.green(px)), canal(Color.blue(px)))
        }
        val tratado = Bitmap.createBitmap(larguraAlvo, alturaAlvo, Bitmap.Config.ARGB_8888)
        tratado.setPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        return tratado
    }

    /** Fundo pixel-art estilo SNK dos assets (pasta cenarios, .png). */
    private fun obterCenario(): Bitmap? {
        if (cenariosBmp.containsKey(cenario)) return cenariosBmp[cenario]
        val nome = when (cenario) { 2 -> "bar"; 3 -> "terror"; else -> "treino" }
        val bmp = try {
            context.assets.open("cenarios/$nome.png").use { BitmapFactory.decodeStream(it) }
        } catch (e: Exception) { null }
        cenariosBmp[cenario] = bmp
        return bmp
    }

    // ---------------- logica ----------------

    private fun comecarPartida() {
        val defCpu = LUTADORES[selCpu]
        val skinCpu = Random.nextInt(defCpu.skins.size) + 1
        j1 = Lutador(LUTADORES[selJogador], 280f, 0, skinEscolhida[selJogador])
        j2 = Lutador(defCpu, 680f, 1, skinCpu)
        round = 1
        cenario = if (cenarioOpcao == 0) Random.nextInt(1, 4) else cenarioOpcao
        comboHits = 0; comboSeq.clear(); comboT = 0f; campeao = false
        projeteis.clear(); particulas.clear()
        comecarRound()
        tela = Tela.LUTA
        pausado = false
    }

    private fun comecarRound() {
        j1.x = 280f; j2.x = 680f
        for (l in listOf(j1, j2)) {
            l.y = 0f; l.vx = 0f; l.vy = 0f; l.vida = l.def.vidaMax
            l.ataque = 0; l.hitstun = 0f; l.caido = false; l.agachado = false; l.lagT = 0f; l.invulnT = 0f; l.dancaT = 0f
            l.energia = max(l.energia, 30f)
        }
        j1.virado = 1; j2.virado = -1
        timer = if (modo == Modo.TREINO) 999f else tempoRound.toFloat()
        projeteis.clear()
        vencedorRound = null
        fase = 0; faseT = 1.4f
        anuncio = if (modo == Modo.TREINO) "TREINO" else "ROUND $round"
    }

    /** Mantem CPU/oponentes coerentes com o lutador escolhido. */
    private fun sincronizarSelecao() {
        if (modo == Modo.ARCADE) {
            arcadeOponentes = LUTADORES.indices.filter { it != selJogador }
            arcadeEtapa = 0; selCpu = arcadeOponentes[0]
        } else if (selCpu == selJogador) selCpu = outroLutador(selJogador)
    }

    private fun atualizar(dt: Float) {
        tempoGlobal += dt
        if (tremor > 0f) tremor = max(0f, tremor - dt * 30f)
        atualizarParticulas(dt)
        if (tela == Tela.SELECAO && roletaAtiva) {
            roletaT -= dt
            roletaPassoT -= dt
            if (roletaT <= 0f) {
                // Fim da roleta: para num lutador sorteado
                roletaAtiva = false
                selJogador = Random.nextInt(LUTADORES.size)
                sincronizarSelecao()
                bip(ToneGenerator.TONE_PROP_ACK, 150)
            } else if (roletaPassoT <= 0f) {
                roletaPassoT = 0.09f
                selJogador = (selJogador + 1) % LUTADORES.size
                bip(ToneGenerator.TONE_PROP_BEEP, 40)
            }
        }
        if (tela != Tela.LUTA || pausado) return

        faseT -= dt
        if (comboT > 0f) { comboT -= dt; if (comboT <= 0f) { comboHits = 0; comboSeq.clear() } }
        if (comboTextoT > 0f) comboTextoT -= dt
        when (fase) {
            0 -> if (faseT <= 0f) { fase = 1; anuncio = "LUTEM!"; faseT = 0.6f; bip(ToneGenerator.TONE_PROP_BEEP, 120) }
            2 -> if (faseT <= 0f) {
                if (j1.vitorias >= 2 || j2.vitorias >= 2) {
                    fase = 3; faseT = 999f
                    campeao = modo == Modo.ARCADE && j1.vitorias >= 2 && arcadeEtapa >= arcadeOponentes.size - 1
                    anuncio = if (campeao) "CAMPEÃO!" else if (j1.vitorias >= 2) "${j1.def.nomeCompleto} VENCEU!" else "${j2.def.nomeCompleto} VENCEU"
                } else {
                    round++; comecarRound()
                }
            }
        }
        if (fase != 1 && fase != 0) return
        if (fase == 1 && modo != Modo.TREINO) {
            timer -= dt
            if (timer <= 0f) { timer = 0f; fimDoRound(tempoEsgotado = true); return }
        }
        if (anuncio == "LUTEM!" && faseT <= 0f) anuncio = ""

        entradaJogador(dt)
        entradaCpu(dt)
        fisica(j1, j2, dt)
        fisica(j2, j1, dt)
        // Empurrao entre corpos
        val dist = j2.x - j1.x
        if (abs(dist) < 56f && j1.noChao() && j2.noChao()) {
            val empurra = (56f - abs(dist)) / 2f * if (dist >= 0) 1 else -1
            j1.x -= empurra; j2.x += empurra
        }
        j1.x = j1.x.coerceIn(50f, VW - 50f)
        j2.x = j2.x.coerceIn(50f, VW - 50f)
        if (!j1.ocupado()) j1.virado = if (j2.x >= j1.x) 1 else -1
        if (!j2.ocupado()) j2.virado = if (j1.x >= j2.x) 1 else -1

        atualizarProjeteis(dt)

        if (modo == Modo.TREINO) {
            // Oponente parado se recupera pra treinar sem parar
            if (j2.vida < j2.def.vidaMax) j2.vida = min(j2.def.vidaMax, j2.vida + dt * 4f)
            if (j1.vida < j1.def.vidaMax) j1.vida = min(j1.def.vidaMax, j1.vida + dt * 4f)
        } else if (fase == 1 && (j1.vida <= 0f || j2.vida <= 0f)) {
            fimDoRound(tempoEsgotado = false)
        }
    }

    private fun fimDoRound(tempoEsgotado: Boolean) {
        if (fase != 1) return
        fase = 2; faseT = 2.2f
        val frac1 = j1.vida / j1.def.vidaMax
        val frac2 = j2.vida / j2.def.vidaMax
        val vencedor = when {
            frac1 > frac2 -> j1
            frac2 > frac1 -> j2
            else -> null
        }
        vencedorRound = vencedor
        if (vencedor != null) vencedor.vitorias++
        val perdedor = if (vencedor === j1) j2 else if (vencedor === j2) j1 else null
        if (perdedor != null && !tempoEsgotado) { perdedor.caido = true; perdedor.vida = max(0f, perdedor.vida) }
        anuncio = if (tempoEsgotado) "TEMPO ESGOTADO" else "K.O.!"
        bip(ToneGenerator.TONE_PROP_ACK, 250)
    }

    private fun entradaJogador(dt: Float) {
        if (fase != 1) { j1.andando = 0; return }
        val esq = apertados.contains("esq")
        val dir = apertados.contains("dir")
        j1.agachado = apertados.contains("baixo") && j1.noChao()
        j1.andando = when {
            j1.ocupado() || j1.agachado -> 0
            esq -> -1
            dir -> 1
            else -> 0
        }
        // Defender: segurar pra tras (longe do oponente)
        val paraTras = (j1.virado == 1 && esq) || (j1.virado == -1 && dir)
        j1.defendendo = paraTras && j1.noChao() && j1.ataque == 0
        if (apertados.contains("cima") && j1.noChao() && !j1.ocupado()) {
            j1.vy = j1.def.puloVy; j1.y = 1f
            bip(ToneGenerator.TONE_PROP_BEEP2, 60)
        }
    }

    private fun entradaCpu(dt: Float) {
        if (fase != 1) { j2.andando = 0; return }
        if (modo == Modo.TREINO) {
            // Treino: o outro personagem fica parado, sem atacar
            j2.andando = 0; j2.agachado = false; j2.defendendo = false
            return
        }
        cpuT -= dt
        val dist = abs(j1.x - j2.x)
        val direcao = if (j1.x > j2.x) 1 else -1
        val reacao = when (dificuldade) { 0 -> 0.55f; 2 -> 0.22f; else -> 0.38f }
        if (cpuT <= 0f) {
            cpuT = reacao * (0.7f + Random.nextFloat() * 0.7f)
            cpuAcao = when {
                dist > 320f -> listOf(1, 1, 1, 4, 3).random()
                dist > 130f -> listOf(1, 1, 2, 3, 4).random()
                else -> listOf(2, 2, 3, 5, 0, 6, 7).random()
            }
            if (j2.energia >= 30f && dist > 260f && Random.nextFloat() < 0.5f) cpuAcao = 4
        }
        j2.andando = 0
        j2.agachado = false
        j2.defendendo = false
        if (j2.ocupado()) return
        when (cpuAcao) {
            1 -> j2.andando = direcao
            2 -> atacar(j2, 1)
            3 -> atacar(j2, 2)
            4 -> atacar(j2, 3)
            5 -> { j2.defendendo = true; j2.andando = -direcao }
            7 -> atacar(j2, 6)
            6 -> if (j2.noChao()) { j2.vy = j2.def.puloVy * 0.95f; j2.y = 1f; j2.vx = direcao * j2.def.velocidade * 0.53f }
        }
        // Defender de projetil as vezes
        for (pr in projeteis) {
            if (pr.dono == 0 && abs(pr.x - j2.x) < 130f && Random.nextFloat() < 0.6f) {
                j2.defendendo = true; j2.andando = 0
            }
        }
    }

    private fun atacar(l: Lutador, tipo: Int) {
        if (l.ocupado() || fase != 1) return
        if (tipo == 6) { golpeUnico(l); return }
        val custo = if (tipo == 5) 50f else 30f
        if ((tipo == 3 || tipo == 5) && l.energia < custo) {
            // Sem energia: orbe fraquinho mesmo assim, pra nao travar o teste
            l.energia = 0f
        } else if (tipo == 3 || tipo == 5) {
            l.energia -= custo
        }
        l.ataque = tipo
        l.jaAcertou = false
        l.ataqueDur = when (tipo) {
            1 -> l.def.durSoco; 2 -> l.def.durChute; 3, 5 -> l.def.durEspecial; else -> 1.1f
        }
        l.ataqueT = l.ataqueDur
        if (tipo == 3 || tipo == 5) {
            val dono = if (l === j1) 0 else 1
            projeteis.add(Projetil(l.x + l.virado * 46f, 118f + l.y, l.virado * l.def.velEspecial * if (tipo == 5) 1.35f else 1f, dono, l.def.danoEspecial * if (tipo == 5) 1.6f else 1f,
                folhaTech = l.def.nome == "NUSCAS", notaMusical = l.def.nome == "PIU"))
            bip(ToneGenerator.TONE_CDMA_ALERT_CALL_GUARD, 140)
        } else if (tipo == 4) {
            l.energia = min(100f, l.energia + 12f)
            bip(ToneGenerator.TONE_PROP_BEEP2, 90)
        }
    }

    /** Golpe unico de cada personagem: segurar CIMA + ESPECIAL.
     *  TAUNT e so provocacao (pose/energia), nunca golpe.
     *  Darkness teleporte, Batuta agarrão/ombrada, Nuscas lag de
     *  computador, Piu dança musical. Ele revisa depois. */
    private fun golpeUnico(l: Lutador) {
        l.y = 0f; l.vy = 0f // segurar cima nao vira pulo no comando
        val outro = if (l === j1) j2 else j1
        when (l.def.nome) {
            "DARKNESS" -> {
                if (l.energia < 20f) { bip(ToneGenerator.TONE_PROP_NACK, 80); return }
                l.energia -= 20f
                faiscas(l.x, CHAO - 130f, Color.rgb(168, 85, 247))
                // Teleporte curto: surge atras do oponente
                l.x = (outro.x - outro.virado * 92f).coerceIn(50f, VW - 50f)
                l.virado = if (outro.x >= l.x) 1 else -1
                l.invulnT = 0.45f
                l.ataque = 3; l.ataqueDur = 0.32f; l.ataqueT = 0.32f; l.jaAcertou = true
                faiscas(l.x, CHAO - 130f, Color.rgb(216, 180, 254))
                bip(ToneGenerator.TONE_CDMA_ALERT_CALL_GUARD, 160)
            }
            "BATUTA" -> {
                l.ataque = 6; l.jaAcertou = false
                l.ataqueDur = 0.62f; l.ataqueT = 0.62f
                // Perto = agarrão forte; longe = ombrada avançando
                if (abs(outro.x - l.x) < 128f) {
                    l.jaAcertou = true
                    aplicarDano(outro, l, 16f, 6)
                    outro.vx = l.virado * 430f
                    tremor = 9f
                } else {
                    l.vx = l.virado * 520f
                }
                bip(ToneGenerator.TONE_PROP_NACK, 120)
            }
            "NUSCAS" -> {
                if (l.energia < 25f) { bip(ToneGenerator.TONE_PROP_NACK, 80); return }
                l.energia -= 25f
                l.ataque = 6; l.ataqueDur = 0.7f; l.ataqueT = 0.7f; l.jaAcertou = true
                // Lag proposital: oponente fica lento (carregando...)
                outro.lagT = 2.6f
                aplicarDano(outro, l, 4f, 6)
                faiscas(outro.x, CHAO - 210f, Color.rgb(74, 222, 128))
                bip(ToneGenerator.TONE_CDMA_ABBR_ALERT, 200)
            }
            else -> { // PIU: dança cômica musical
                l.ataque = 4; l.ataqueDur = 1.15f; l.ataqueT = 1.15f; l.jaAcertou = true
                l.dancaT = 1.15f
                l.energia = min(100f, l.energia + 26f)
                l.vida = min(l.def.vidaMax, l.vida + 4f)
                for (i in 0 until 10) particulas.add(floatArrayOf(
                    l.x + Random.nextFloat() * 90f - 45f, CHAO - 150f - Random.nextFloat() * 70f,
                    Random.nextFloat() * 60f - 30f, -90f, 0.7f, Color.rgb(56, 189, 248).toFloat()))
                bip(ToneGenerator.TONE_PROP_BEEP2, 180)
            }
        }
    }

    private fun fisica(l: Lutador, outro: Lutador, dt: Float) {
        if (l.hitstun > 0f) l.hitstun -= dt
        if (l.piscar > 0f) l.piscar -= dt
        if (l.lagT > 0f) l.lagT -= dt
        if (l.invulnT > 0f) l.invulnT -= dt
        if (l.dancaT > 0f) l.dancaT -= dt
        if (l.ataque > 0) {
            l.ataqueT -= dt
            // Acerto corpo a corpo no meio da animacao
            if (l.ataque == 6 && l.def.nome == "BATUTA" && !l.jaAcertou &&
                abs(outro.x - l.x) < 96f && abs(l.y - outro.y) < 90f) {
                l.jaAcertou = true
                aplicarDano(outro, l, 13f, 6)
                outro.vx = l.virado * 380f
            }
            if ((l.ataque == 1 || l.ataque == 2) && !l.jaAcertou) {
                val alcance = if (l.ataque == 1) 92f else 118f
                val alturaOk = abs(l.y - outro.y) < 90f
                val naFrente = (outro.x - l.x) * l.virado > 0
                // Acerto apos ~28% da animacao (startup proporcional a duracao)
                if (naFrente && abs(outro.x - l.x) < alcance && alturaOk && l.ataqueT < l.ataqueDur * 0.72f) {
                    l.jaAcertou = true
                    aplicarDano(outro, l, if (l.ataque == 1) l.def.danoSoco else l.def.danoChute, l.ataque)
                }
            }
            if (l.ataqueT <= 0f) l.ataque = 0
        }
        // Movimento horizontal
        val vel = l.def.velocidade * if (l.lagT > 0f) 0.42f else 1f
        if (l.noChao() && !l.ocupado()) {
            l.x += l.andando * vel * dt
            l.vx = 0f
        } else if (!l.noChao()) {
            l.x += (l.andando * vel * 0.85f + l.vx) * dt
        } else {
            l.x += l.vx * dt
            l.vx *= max(0f, 1f - dt * 8f)
        }
        // Gravidade
        if (l.y > 0f || l.vy > 0f) {
            l.y += l.vy * dt
            l.vy -= l.def.gravidade * dt
            if (l.y <= 0f) { l.y = 0f; l.vy = 0f }
        }
        l.energia = min(100f, l.energia + dt * 2.2f)
    }

    private fun aplicarDano(alvo: Lutador, atacante: Lutador, danoBase: Float, tipo: Int = 0) {
        var dano = danoBase
        if (alvo.caido || alvo.invulnT > 0f) return
        val defendeu = alvo.defendendo && alvo.noChao()
        val danoFinal = if (defendeu) 1f else dano
        if (!defendeu && atacante === j1) {
            comboHits++; comboT = 1.1f; comboSeq.add(tipo)
            if (comboSeq.takeLast(3) == listOf(1, 1, 2)) {
                dano += 4f; comboTextoT = 1.4f
                faiscas(alvo.x, CHAO - 170f, Color.rgb(168, 85, 247))
            }
        }
        val danoFinal2 = if (defendeu) 1f else dano
        alvo.vida = max(0f, alvo.vida - danoFinal2)
        alvo.piscar = 0.18f
        atacante.energia = min(100f, atacante.energia + dano * 0.9f)
        alvo.energia = min(100f, alvo.energia + dano * 0.5f)
        if (!defendeu) {
            alvo.hitstun = 0.22f + dano * 0.012f
            alvo.ataque = 0
        }
        alvo.vx = atacante.virado * (if (defendeu) 120f else 240f)
        tremor = if (defendeu) 2f else 5f
        faiscas(alvo.x, CHAO - 120f - alvo.y, if (defendeu) Color.rgb(56, 189, 248) else Color.rgb(250, 204, 21))
        bip(if (defendeu) ToneGenerator.TONE_PROP_BEEP2 else ToneGenerator.TONE_PROP_NACK, 70)
    }

    private fun atualizarProjeteis(dt: Float) {
        val remover = mutableListOf<Projetil>()
        for (pr in projeteis) {
            pr.x += pr.vx * dt
            if (Random.nextFloat() < 0.7f) {
                particulas.add(floatArrayOf(pr.x, CHAO - pr.y, -pr.vx * 0.1f, -30f, 0.3f,
                    (if (pr.notaMusical) Color.rgb(56, 189, 248) else if (pr.folhaTech) Color.rgb(74, 222, 128)
                     else Color.rgb(168, 85, 247)).toFloat()))
            }
            val alvo = if (pr.dono == 0) j2 else j1
            val atacante = if (pr.dono == 0) j1 else j2
            if (abs(pr.x - alvo.x) < 42f && abs(pr.y - (118f + alvo.y)) < 95f && !alvo.caido) {
                aplicarDano(alvo, atacante, pr.dano, 3)
                remover.add(pr)
            } else if (pr.x < 10f || pr.x > VW - 10f) {
                remover.add(pr)
            }
        }
        projeteis.removeAll(remover)
    }

    private fun faiscas(x: Float, y: Float, cor: Int) {
        for (i in 0 until 14) {
            val ang = Random.nextFloat() * 6.28f
            val v = 90f + Random.nextFloat() * 240f
            particulas.add(floatArrayOf(x, y, kotlin.math.cos(ang) * v, kotlin.math.sin(ang) * v - 60f,
                0.35f + Random.nextFloat() * 0.25f, cor.toFloat()))
        }
    }

    private fun atualizarParticulas(dt: Float) {
        val it = particulas.iterator()
        while (it.hasNext()) {
            val pt = it.next()
            pt[0] += pt[2] * dt; pt[1] += pt[3] * dt
            pt[3] += 500f * dt; pt[4] -= dt
            if (pt[4] <= 0f) it.remove()
        }
    }

    // ---------------- desenho ----------------

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val escala = min(width / VW, height / VH)
        val ox = (width - VW * escala) / 2f
        val oy = (height - VH * escala) / 2f
        canvas.drawColor(Color.rgb(5, 3, 10))
        canvas.save()
        canvas.translate(ox, oy)
        canvas.scale(escala, escala)
        if (tremor > 0f) {
            canvas.translate((Random.nextFloat() - 0.5f) * tremor, (Random.nextFloat() - 0.5f) * tremor)
        }
        botoes.clear()
        when (tela) {
            Tela.TITULO -> desenharTitulo(canvas)
            Tela.MENU -> desenharMenu(canvas)
            Tela.SELECAO -> desenharSelecao(canvas)
            Tela.OPCOES -> desenharOpcoes(canvas)
            Tela.CREDITOS -> desenharCreditos(canvas)
            Tela.LUTA -> desenharLuta(canvas)
        }
        canvas.restore()
    }

    private fun texto(c: Canvas, s: String, x: Float, y: Float, tam: Float, cor: Int,
                      alinhamento: Paint.Align = Paint.Align.CENTER, negrito: Boolean = true) {
        p.style = Paint.Style.FILL
        p.color = cor
        p.textSize = tam
        p.textAlign = alinhamento
        p.typeface = if (negrito) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
        p.setShadowLayer(4f, 2f, 2f, Color.BLACK)
        c.drawText(s, x, y, p)
        p.clearShadowLayer()
    }

    private fun caixa(c: Canvas, r: RectF, fundo: Int, borda: Int, raio: Float = 12f) {
        p.style = Paint.Style.FILL; p.color = fundo
        c.drawRoundRect(r, raio, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f; p.color = borda
        c.drawRoundRect(r, raio, raio, p)
        p.style = Paint.Style.FILL
    }

    private fun desenharGrade(c: Canvas) {
        // Cenario de pratica: grade roxa escura (parede + chao)
        val grad = android.graphics.LinearGradient(0f, 0f, 0f, VH,
            Color.rgb(24, 10, 44), Color.rgb(8, 4, 18), android.graphics.Shader.TileMode.CLAMP)
        p.shader = grad
        c.drawRect(0f, 0f, VW, VH, p)
        p.shader = null
        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(90, 139, 92, 246)
        var x = 0f
        while (x <= VW) { c.drawLine(x, 0f, x, CHAO, p); x += 60f }
        var y = 0f
        while (y <= CHAO) { c.drawLine(0f, y, VW, y, p); y += 60f }
        // Chao com perspectiva
        p.color = Color.argb(140, 168, 85, 247)
        p.strokeWidth = 2.5f
        c.drawLine(0f, CHAO, VW, CHAO, p)
        var i = -8
        while (i <= 8) {
            c.drawLine(VW / 2 + i * 60f, CHAO, VW / 2 + i * 150f, VH, p)
            i++
        }
        var j = 1
        while (j <= 3) {
            val yy = CHAO + j * j * 9f
            c.drawLine(0f, yy, VW, yy, p)
            j++
        }
        p.style = Paint.Style.FILL
    }

    /** Logo oficial (asset logo.png, gotico metal com lavaredas,
     *  aprovado pelo Guigo); reserva desenhada por codigo se faltar. */
    private fun obterLogo(): Bitmap? {
        if (!logoTentou) {
            logoTentou = true
            logoBmp = try {
                context.assets.open("logo.png").use {
                    BitmapFactory.decodeStream(it)
                }
            } catch (e: Exception) { null }
        }
        return logoBmp
    }

    private fun desenharLogo(c: Canvas, centroY: Float, altura: Float) {
        val bmp = obterLogo()
        if (bmp == null) {
            texto(c, "REAL FIGHTERS", 480f, centroY, altura * 0.32f,
                Color.rgb(168, 85, 247))
            return
        }
        val largura = altura * bmp.width / bmp.height
        // Respiracao leve do brilho, sem deformar o logo
        val pulso = 0.5f + 0.5f * sin(tempoGlobal * 2f)
        p.style = Paint.Style.FILL
        p.color = Color.argb((36 + 30 * pulso).toInt(), 249, 115, 22)
        c.drawCircle(480f, centroY, altura * 0.52f, p)
        // Lavaredas dancando em volta do logo (titulo e menu)
        desenharChamasLogo(c, centroY, largura, altura)
        p.isFilterBitmap = true
        c.drawBitmap(bmp, null, RectF(480f - largura / 2, centroY - altura / 2,
            480f + largura / 2, centroY + altura / 2), p)
    }

    /** Lavaredas animadas em volta do logo: linguas de fogo dancando
     *  ao redor das letras (elipse) + brasas orbitando. Pelo
     *  tempoGlobal, leve (~30 linguas + 18 brasas). Vale pro titulo
     *  e pro menu, pois os dois chamam desenharLogo. */
    private fun desenharChamasLogo(c: Canvas, centroY: Float,
                                   largura: Float, altura: Float) {
        val t = tempoGlobal
        val rx = largura * 0.46f
        val ry = altura * 0.44f
        p.style = Paint.Style.FILL
        for (i in 0 until 30) {
            val ang = i * (6.2832f / 30f)
            val onda = sin(t * 4.2f + i * 1.9f) * 0.5f +
                sin(t * 6.7f + i * 0.8f) * 0.5f
            val comp = altura * (0.10f + 0.07f * (0.5f + 0.5f * onda))
            val bx = 480f + cos(ang) * rx
            val by = centroY + sin(ang) * ry
            // Ponta da lingua: pra fora e pra cima, balancando
            val px = bx + cos(ang) * comp + onda * altura * 0.03f
            val py = by + sin(ang) * comp - comp * 0.55f
            // Base da lingua: tangente a elipse
            val tx = -sin(ang) * altura * 0.045f
            val ty = cos(ang) * altura * 0.045f
            val caminho = Path()
            caminho.moveTo(bx - tx, by - ty)
            caminho.quadTo(bx + (px - bx) * 0.4f - tx * 0.5f,
                by + (py - by) * 0.4f - ty * 0.5f, px, py)
            caminho.quadTo(bx + (px - bx) * 0.4f + tx * 0.5f,
                by + (py - by) * 0.4f + ty * 0.5f, bx + tx, by + ty)
            caminho.close()
            p.color = Color.argb(110, 220, 38, 38)
            c.drawPath(caminho, p)
            val interno = Path()
            interno.moveTo(bx - tx * 0.55f, by - ty * 0.55f)
            interno.quadTo(bx + (px - bx) * 0.25f,
                by + (py - by) * 0.25f, bx + (px - bx) * 0.62f,
                by + (py - by) * 0.62f)
            interno.quadTo(bx + (px - bx) * 0.25f + tx * 0.3f,
                by + (py - by) * 0.25f + ty * 0.3f,
                bx + tx * 0.55f, by + ty * 0.55f)
            interno.close()
            p.color = Color.argb(140, 249, 115, 22)
            c.drawPath(interno, p)
        }
        // Brasas subindo em volta do logo
        for (i in 0 until 18) {
            val semente = i * 61.7f
            val ciclo = (t * (0.14f + (i % 5) * 0.03f) + semente) % 1f
            val x = 480f + sin(semente * 3.1f) * rx +
                sin(t * 2.6f + i * 1.7f) * altura * 0.04f
            val y = centroY + ry - ciclo * altura * 1.05f
            val alfa = (200 * (1f - ciclo)).toInt()
            p.color = if (i % 4 == 0) Color.argb(alfa, 250, 204, 21)
                else Color.argb(alfa, 249, 115, 22)
            c.drawCircle(x, y, altura * 0.008f + (i % 3) * 1.2f, p)
        }
    }

    /** Fogo espalhado pela tela inteira: linguas de chama nas bordas
     *  (baixo e laterais) + brasas subindo. Desenhado por codigo,
     *  deterministico pelo tempoGlobal, leve (~90 formas). */
    private fun desenharChamas(c: Canvas, forca: Float = 1f) {
        val t = tempoGlobal
        p.style = Paint.Style.FILL
        // Linguas de chama ao longo da base
        for (i in 0 until 26) {
            val x = i * (VW / 25f)
            val onda = sin(t * 3.1f + i * 1.7f) * 0.5f + sin(t * 5.3f + i * 0.9f) * 0.5f
            val h = (52f + 34f * (0.5f + 0.5f * onda)) * forca
            val larg = 34f
            val caminho = Path()
            caminho.moveTo(x - larg, VH)
            caminho.quadTo(x - larg * 0.4f, VH - h * 0.55f,
                x + onda * 14f, VH - h)
            caminho.quadTo(x + larg * 0.4f, VH - h * 0.55f, x + larg, VH)
            caminho.close()
            p.color = Color.argb(120, 220, 38, 38)
            c.drawPath(caminho, p)
            val interno = Path()
            interno.moveTo(x - larg * 0.55f, VH)
            interno.quadTo(x - larg * 0.2f, VH - h * 0.34f,
                x + onda * 9f, VH - h * 0.62f)
            interno.quadTo(x + larg * 0.2f, VH - h * 0.34f, x + larg * 0.55f, VH)
            interno.close()
            p.color = Color.argb(150, 249, 115, 22)
            c.drawPath(interno, p)
        }
        // Linguas de chama penduradas no topo (bordas todas mexendo)
        for (i in 0 until 26) {
            val x = i * (VW / 25f) + 18f
            val onda = sin(t * 3.6f + i * 2.2f) * 0.5f +
                sin(t * 5.9f + i * 1.1f) * 0.5f
            val h = (30f + 22f * (0.5f + 0.5f * onda)) * forca
            val larg = 30f
            val caminho = Path()
            caminho.moveTo(x - larg, 0f)
            caminho.quadTo(x - larg * 0.4f, h * 0.55f,
                x + onda * 16f, h)
            caminho.quadTo(x + larg * 0.4f, h * 0.55f, x + larg, 0f)
            caminho.close()
            p.color = Color.argb(95, 220, 38, 38)
            c.drawPath(caminho, p)
            val interno = Path()
            interno.moveTo(x - larg * 0.55f, 0f)
            interno.quadTo(x - larg * 0.2f, h * 0.34f,
                x + onda * 10f, h * 0.62f)
            interno.quadTo(x + larg * 0.2f, h * 0.34f, x + larg * 0.55f, 0f)
            interno.close()
            p.color = Color.argb(120, 249, 115, 22)
            c.drawPath(interno, p)
        }
        // Chamas subindo pelas laterais
        for (lado in 0..1) {
            for (i in 0 until 9) {
                val y = VH - i * 62f
                val onda = sin(t * 2.7f + i * 1.3f + lado * 2.1f)
                val comp = (30f + 20f * (0.5f + 0.5f * onda)) * forca
                val x0 = if (lado == 0) 0f else VW
                val dir = if (lado == 0) 1f else -1f
                val caminho = Path()
                caminho.moveTo(x0, y - 30f)
                caminho.quadTo(x0 + dir * comp * 0.6f, y - 8f,
                    x0 + dir * comp, y - 26f + onda * 10f)
                caminho.quadTo(x0 + dir * comp * 0.5f, y + 12f, x0, y + 30f)
                caminho.close()
                p.color = Color.argb(100, 234, 88, 12)
                c.drawPath(caminho, p)
            }
        }
        // Brasas subindo pela tela toda
        for (i in 0 until 46) {
            val semente = i * 137.5f
            val velocidade = 34f + (i % 7) * 9f
            val y = VH - ((t * velocidade + semente) % (VH + 40f))
            val x = (semente * 7.3f) % VW + sin(t * 1.8f + i) * 16f
            val raio = 1.6f + (i % 4) * 0.9f
            val alfa = (90 + 120 * (0.5f + 0.5f * sin(t * 4f + i * 2.3f))).toInt()
            p.color = if (i % 5 == 0) Color.argb(alfa, 250, 204, 21)
                else Color.argb(alfa, 249, 115, 22)
            c.drawCircle(x, y, raio, p)
        }
    }

    private fun desenharCenario(c: Canvas) {
        val bmp = obterCenario()
        if (bmp != null) {
            p.isFilterBitmap = false // pixel-art crocante estilo SNK
            p.colorFilter = null
            c.drawBitmap(bmp, null, RectF(0f, 0f, VW, VH), p)
            p.isFilterBitmap = true
            // Vida sobre o fundo: neblina no terror, brilho no treino/bar
            when (cenario) {
                3 -> for (i in 0 until 10) {
                    val x = ((i * 173f + tempoGlobal * 26f) % (VW + 240f)) - 120f
                    p.color = Color.argb(30, 180, 200, 230)
                    c.drawOval(RectF(x, CHAO - 52f - (i % 3) * 16f, x + 240f, CHAO + 8f), p)
                }
                2 -> if ((tempoGlobal * 2f) % 1f > 0.92f) {
                    p.color = Color.argb(36, 216, 80, 255); c.drawRect(0f, 0f, VW, 300f, p)
                }
                else -> {
                    val pulso = (0.5f + 0.5f * sin(tempoGlobal * 2.2f))
                    p.color = Color.argb((18 + pulso * 22).toInt(), 168, 85, 247)
                    c.drawRect(0f, CHAO - 6f, VW, CHAO + 34f, p)
                }
            }
        } else {
            when (cenario) { 2 -> desenharBar(c); 3 -> desenharTerror(c); else -> desenharGrade(c) }
        }
        val nome = when (cenario) { 2 -> "USINA DO METAL"; 3 -> "CORREDOR DO TERROR"; else -> "PRÁTICA" }
        texto(c, nome, 480f, 532f, 14f, Color.argb(170,255,255,255), negrito=false)
    }
    private fun desenharBar(c: Canvas) {
        c.drawColor(Color.rgb(26,14,20))
        p.color=Color.rgb(52,28,34); c.drawRect(0f,70f,VW,CHAO,p)
        // prateleiras com garrafas
        for (prat in 0..1) { val y=150f+prat*90f; p.color=Color.rgb(90,55,30); c.drawRect(40f,y,920f,y+10f,p)
            for (i in 0 until 22) { val x=60f+i*40f; p.color=Color.rgb(40+(i*37)%120,120+(i*53)%100,60+(i*29)%140); c.drawRect(x,y-42f,x+16f,y,p); c.drawRect(x+5f,y-54f,x+11f,y-42f,p) } }
        val pisca = if ((tempoGlobal*2f)%1f<0.85f) 255 else 90
        texto(c,"USINA DO METAL",480f,112f,44f,Color.argb(pisca,250,80,180))
        texto(c,"METAL AO VIVO",480f,140f,20f,Color.rgb(56,189,248),negrito=false)
        // luzes do palco
        for (i in 0 until 7) { val x=90f+i*130f; p.color=Color.argb(70,250,204,21); val feixe=Path(); feixe.moveTo(x,70f); feixe.lineTo(x-70f,CHAO); feixe.lineTo(x+70f,CHAO); feixe.close(); c.drawPath(feixe,p); p.color=Color.rgb(250,204,21); c.drawCircle(x,66f,10f,p) }
        p.color=Color.rgb(38,22,26); c.drawRect(0f,CHAO,VW,VH,p)
        p.style=Paint.Style.STROKE; p.color=Color.argb(120,180,120,80); p.strokeWidth=2f
        var x=0f; while(x<=VW){c.drawLine(x,CHAO,x-80f,VH,p);x+=90f}; p.style=Paint.Style.FILL
        desenharChamas(c,0.35f)
    }
    private fun desenharTerror(c: Canvas) {
        c.drawColor(Color.rgb(6,8,14))
        val luz = if ((tempoGlobal*7f)%1f<0.12f) 40 else 150
        // corredor em perspectiva
        p.color=Color.rgb(28,32,42); val fundo=Path(); fundo.moveTo(330f,90f);fundo.lineTo(630f,90f);fundo.lineTo(630f,360f);fundo.lineTo(330f,360f);fundo.close();c.drawPath(fundo,p)
        p.color=Color.rgb(18,22,32); val esq=Path();esq.moveTo(0f,0f);esq.lineTo(330f,90f);esq.lineTo(330f,360f);esq.lineTo(0f,CHAO);esq.close();c.drawPath(esq,p)
        val dir=Path();dir.moveTo(VW,0f);dir.lineTo(630f,90f);dir.lineTo(630f,360f);dir.lineTo(VW,CHAO);dir.close();c.drawPath(dir,p)
        p.color=Color.rgb(12,14,20);c.drawRect(0f,CHAO,VW,VH,p)
        // portas
        for(i in 0..2){p.color=Color.rgb(40,30,26);c.drawRect(50f+i*95f,150f+i*18f,125f+i*95f,CHAO-20f-i*10f,p);c.drawRect(835f-i*95f,150f+i*18f,910f-i*95f,CHAO-20f-i*10f,p)}
        // janela com lua no fundo
        p.color=Color.rgb(180,200,230);c.drawCircle(480f,170f,42f,p);p.color=Color.rgb(28,32,42);c.drawCircle(500f,158f,38f,p)
        p.color=Color.argb(luz,250,240,190);c.drawCircle(480f,84f,16f,p)
        p.color=Color.argb(luz/3,250,240,190);val cone=Path();cone.moveTo(480f,90f);cone.lineTo(300f,CHAO);cone.lineTo(660f,CHAO);cone.close();c.drawPath(cone,p)
        // neblina
        for(i in 0 until 12){val x=((i*173f+tempoGlobal*22f)%(VW+200f))-100f;p.color=Color.argb(28,180,200,220);c.drawOval(RectF(x,CHAO-46f-(i%3)*18f,x+220f,CHAO+6f),p)}
    }
    private fun desenharCreditos(c: Canvas) {
        desenharGrade(c); desenharChamas(c,0.6f); desenharLogo(c,150f,240f)
        texto(c,"CRÉDITOS",480f,316f,44f,Color.WHITE)
        texto(c,"Real Fighters",480f,356f,28f,Color.rgb(250,204,21))
        texto(c,"By DarknessMetal7",480f,392f,30f,Color.WHITE)
        texto(c,"Darkness Of The Moon · Batuta, O Barbudo",480f,428f,20f,Color.rgb(216,180,254),negrito=false)
        texto(c,"Nuscas Samambaia · Piu Pói Pangua",480f,456f,20f,Color.rgb(216,180,254),negrito=false)
        val r=RectF(380f,478f,580f,528f);botoes["voltar"]=r
        caixa(c,r,Color.argb(200,20,10,38),Color.rgb(139,92,246));texto(c,"VOLTAR",480f,512f,26f,Color.WHITE)
    }

    /** Tela de titulo estilo arcade: logo grande, TOQUE PARA COMECAR
     *  piscando; tocar em qualquer lugar abre o menu de opcoes. */
    private fun desenharTitulo(c: Canvas) {
        desenharGrade(c)
        desenharChamas(c)
        botoes["comecar"] = RectF(0f, 0f, VW, VH)
        desenharLogo(c, 222f, 408f)
        texto(c, "By DarknessMetal7", 480f, 438f, 22f,
            Color.rgb(216, 180, 254), negrito = false)
        // Piscando de verdade (tempoGlobal avanca sempre)
        if ((tempoGlobal * 1.4f) % 1f < 0.68f) {
            texto(c, "TOQUE PARA COMEÇAR", 480f, 486f, 40f, Color.rgb(250, 204, 21))
        }
        texto(c, "versão 0.9.14", 480f, 524f, 17f,
            Color.rgb(150, 130, 185), negrito = false)
    }

    private fun desenharMenu(c: Canvas) {
        desenharGrade(c)
        desenharChamas(c, 0.72f)
        desenharLogo(c, 94f, 172f)
        texto(c, "By DarknessMetal7", 480f, 196f, 19f,
            Color.rgb(216, 180, 254), negrito = false)
        // Opcoes em paineis inclinados, mesmo estilo do titulo
        val descricoes = listOf("escada: vença todos", "escolha o oponente",
            "aprenda os golpes", "tempo, som e cenário", "quem fez o jogo")
        for ((i, nome) in opcoesMenu.withIndex()) {
            val y = 212f + i * 58f
            val r = RectF(262f, y, 698f, y + 50f)
            botoes["menu$i"] = r
            val caminho = Path()
            caminho.moveTo(r.left + 22f, r.top)
            caminho.lineTo(r.right, r.top)
            caminho.lineTo(r.right - 22f, r.bottom)
            caminho.lineTo(r.left, r.bottom)
            caminho.close()
            p.style = Paint.Style.FILL
            p.color = Color.argb(215, 20, 10, 38)
            c.drawPath(caminho, p)
            p.style = Paint.Style.STROKE
            p.strokeWidth = 3f
            p.color = Color.rgb(139, 92, 246)
            c.drawPath(caminho, p)
            p.style = Paint.Style.FILL
            // Faixa roxa na esquerda + seta
            p.color = Color.rgb(109, 40, 217)
            c.drawRect(r.left + 14f, r.top + 6f, r.left + 24f, r.bottom - 6f, p)
            texto(c, "▶", r.left + 52f, y + 36f, 26f, Color.rgb(250, 204, 21))
            texto(c, nome, 345f, y + 36f, 32f, Color.WHITE, Paint.Align.LEFT)
            texto(c, descricoes[i], r.right - 30f, y + 34f, 16f,
                Color.rgb(200, 180, 230), Paint.Align.RIGHT, negrito = false)
        }
        texto(c, "versão 0.9.14 - toque numa opção", 480f, 524f, 17f,
            Color.rgb(180, 160, 210), negrito = false)
    }

    /** Retrato: recorte do rosto/ombros do sprite idle da skin. */
    private fun desenharRetrato(c: Canvas, def: LutadorDef, skin: Int, r: RectF) {
        caixa(c, r, Color.argb(230, 24, 10, 46), Color.rgb(139, 92, 246), 10f)
        val bmp = obterSprite(def, skin, "idle") ?: return
        // Parte de cima do sprite (rosto e ombros), sem asset externo
        val src = Rect((bmp.width * 0.03f).toInt(), 0,
            (bmp.width * 0.97f).toInt(), (bmp.height * 0.36f).toInt())
        val dst = RectF(r.left + 4f, r.top + 4f, r.right - 4f, r.bottom - 4f)
        c.save()
        c.clipRect(dst)
        p.isFilterBitmap = false // retrato pixel-art crocante
        c.drawBitmap(bmp, src, dst, p)
        c.restore()
    }

    /** Fundo de arena da selecao: trelica, holofotes e brilho
     *  roxo/azul, so os efeitos/iluminacao/cores sao nossos. */
    private fun desenharFundoSelecao(c: Canvas) {
        val grad = android.graphics.LinearGradient(0f, 0f, 0f, VH,
            Color.rgb(18, 14, 48), Color.rgb(5, 3, 16),
            android.graphics.Shader.TileMode.CLAMP)
        p.shader = grad
        c.drawRect(0f, 0f, VW, VH, p)
        p.shader = null
        p.color = Color.argb(64, 88, 28, 135)
        c.drawOval(RectF(225f, 35f, 735f, 475f), p)
        // Trelica do teto da arena
        p.style = Paint.Style.STROKE
        p.strokeWidth = 2f
        p.color = Color.argb(90, 125, 211, 252)
        c.drawLine(0f, 24f, VW, 24f, p)
        c.drawLine(0f, 54f, VW, 54f, p)
        var x = -40f
        while (x < VW) {
            c.drawLine(x, 0f, x + 70f, 58f, p)
            c.drawLine(x + 70f, 0f, x, 58f, p)
            x += 80f
        }
        p.style = Paint.Style.FILL
        // Holofotes com feixes sobre a grade
        for (hx in listOf(300f, 480f, 660f)) {
            val feixe = Path()
            feixe.moveTo(hx, 66f)
            feixe.lineTo(hx - 115f, 435f)
            feixe.lineTo(hx + 115f, 435f)
            feixe.close()
            p.color = Color.argb(26, 125, 211, 252)
            c.drawPath(feixe, p)
            p.color = Color.argb(70, 125, 211, 252)
            c.drawCircle(hx, 82f, 30f, p)
            p.color = Color.argb(205, 205, 242, 255)
            c.drawCircle(hx, 82f, 15f, p)
        }
        // Chao escuro refletindo a luz da arena
        p.color = Color.argb(130, 10, 5, 26)
        c.drawRect(0f, 452f, VW, VH, p)
        p.color = Color.argb(150, 168, 85, 247)
        c.drawRect(0f, 452f, VW, 455f, p)
    }

    /** Quadrinho da grade: rosto/ombros do sprite idle preenchendo
     *  a celula alta, igual aos retratos da referencia. */
    private fun desenharCelulaSelecao(c: Canvas, def: LutadorDef, skin: Int, r: RectF) {
        p.color = Color.rgb(24, 10, 46)
        c.drawRect(r, p)
        val bmp = obterSprite(def, skin, "idle")
        if (bmp != null) {
            val src = Rect((bmp.width * 0.16f).toInt(), 0,
                (bmp.width * 0.84f).toInt(), (bmp.height * 0.38f).toInt())
            val dst = RectF(r.left + 1f, r.top + 1f, r.right - 1f, r.bottom - 1f)
            c.save()
            c.clipRect(dst)
            p.isFilterBitmap = false
            c.drawBitmap(bmp, src, dst, p)
            c.restore()
        }
        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(220, 220, 228, 255)
        c.drawRect(r, p)
        p.style = Paint.Style.FILL
    }

    /** Nome grande com contorno colorido, como na referencia. */
    private fun textoContornoSelecao(c: Canvas, s: String, x: Float, y: Float,
                                     tam: Float, cor: Int, contorno: Int) {
        for ((dx, dy) in listOf(-2f to 0f, 2f to 0f, 0f to -2f, 0f to 2f,
                -2f to -2f, 2f to -2f, -2f to 2f, 2f to 2f)) {
            texto(c, s, x + dx, y + dy, tam, contorno)
        }
        texto(c, s, x, y, tam, cor)
    }

    /** "?" preto com vermelho e efeito de chamas (centro da grade):
     *  tocar gira a roleta e sorteia o personagem. */
    private fun desenharInterrogacaoChamas(c: Canvas, r: RectF) {
        // Brilho vermelho atras da celula
        p.color = Color.argb(90, 220, 38, 38)
        c.drawOval(RectF(r.left - 14f, r.top - 14f, r.right + 14f, r.bottom + 14f), p)
        caixa(c, r, Color.rgb(5, 2, 2),
            if (roletaAtiva) Color.rgb(250, 204, 21) else Color.rgb(220, 38, 38), 6f)
        // Chamas subindo do fundo da celula, tremulando
        c.save()
        c.clipRect(RectF(r.left + 2f, r.top + 2f, r.right - 2f, r.bottom - 2f))
        val coresChama = listOf(Color.rgb(185, 28, 28),
            Color.rgb(234, 88, 12), Color.rgb(250, 204, 21))
        for ((camada, cor) in coresChama.withIndex()) {
            p.color = cor
            val baseY = r.bottom - 2f
            val alturaBase = (r.height() * (0.78f - camada * 0.18f))
            for (i in 0..6) {
                val cx = r.left + 8f + i * (r.width() - 16f) / 6f
                val tremula = sin(tempoGlobal * 11f + i * 1.7f + camada) * 7f
                val altura = alturaBase + tremula -
                    abs(i - 3) * 5f
                val largura = 11f - camada * 2.5f
                val chama = Path()
                chama.moveTo(cx - largura, baseY)
                chama.quadTo(cx - largura, baseY - altura * 0.55f,
                    cx + tremula * 0.4f, baseY - altura)
                chama.quadTo(cx + largura, baseY - altura * 0.55f,
                    cx + largura, baseY)
                chama.close()
                c.drawPath(chama, p)
            }
        }
        c.restore()
        // "?" preto com contorno vermelho sobre as chamas
        textoContornoSelecao(c, "?", r.centerX(), r.centerY() + 18f, 72f,
            Color.BLACK, Color.rgb(220, 38, 38))
        texto(c, if (roletaAtiva) "ROLETA..." else "ALEATÓRIO",
            r.centerX(), r.bottom - 8f, 12f, Color.WHITE)
    }

    /**
     * Selecao igualzinha ao layout da referencia que ele mandou, so
     * mudam efeitos/iluminacao/cores (preto/roxo metal): grade
     * grande de quadrinhos no centro, so os primeiros quadros com
     * os 4 personagens existentes e os outros com "?", um "?"
     * preto/vermelho com chamas no centro da grade (roleta do modo
     * aleatorio), imagem
     * grande de cada selecionado dos lados, nome grande, costume
     * no topo e Player 1/2 embaixo. Personagens sem alteracao.
     */
    private fun desenharSelecao(c: Canvas) {
        desenharFundoSelecao(c)
        val defJogador = LUTADORES[selJogador]
        val defCpu = LUTADORES[selCpu]
        val skin = skinEscolhida[selJogador]
        val skinCpu = skinEscolhida[selCpu]

        // Imagem grande dos selecionados dos lados, atras da grade
        p.color = Color.argb(76, 168, 85, 247)
        c.drawOval(RectF(16f, 66f, 260f, 524f), p)
        p.color = Color.argb(64, 239, 68, 68)
        c.drawOval(RectF(700f, 66f, 944f, 524f), p)
        p.color = Color.argb(150, 0, 0, 0)
        c.drawOval(RectF(52f, 516f, 224f, 538f), p)
        c.drawOval(RectF(736f, 516f, 908f, 538f), p)
        // De frente um pro outro, se olhando: o da esquerda olha
        // pra direita e o da direita (espelhado) olha pra esquerda.
        // O idle do Darkness ja nasce virado pra esquerda e o dos
        // outros pra direita, entao o espelho depende do personagem.
        fun viradoSelecao(def: LutadorDef, desejado: Int): Int =
            desejado * if (def.pasta == "guigo") -1 else 1
        desenharLutador(c, Lutador(defJogador, 138f, 0, skin),
            138f, 542f, viradoSelecao(defJogador, 1), 1.92f,
            idleForcado = true)
        desenharLutador(c, Lutador(defCpu, 822f, 1, skinCpu),
            822f, 542f, viradoSelecao(defCpu, -1), 1.92f,
            idleForcado = true)

        // Topo centro: menu/voltar e o infinito, como na referencia
        val rVoltar = RectF(424f, 8f, 536f, 38f)
        botoes["voltar"] = rVoltar
        caixa(c, rVoltar, Color.argb(220, 12, 6, 28), Color.rgb(139, 92, 246), 6f)
        texto(c, "≡ VOLTAR", 480f, 29f, 17f, Color.WHITE)
        // Infinito desenhado (dois aneis), igual ao da referencia
        p.style = Paint.Style.STROKE; p.strokeWidth = 4f
        p.color = Color.rgb(165, 220, 255)
        c.drawOval(RectF(456f, 56f, 480f, 76f), p)
        c.drawOval(RectF(480f, 56f, 504f, 76f), p)
        p.style = Paint.Style.FILL
        texto(c, when (modo) {
            Modo.ARCADE -> "ARCADE"
            Modo.VERSUS -> "MODO VERSUS"
            Modo.TREINO -> "MODO TREINO"
        }, 480f, 102f, 15f, Color.rgb(216, 180, 254), negrito = false)

        // Costume no topo: jogador a esquerda (setas tocam), CPU a direita
        texto(c, "COSTUME", 14f, 24f, 15f, Color.rgb(250, 204, 21), Paint.Align.LEFT)
        texto(c, defJogador.skins[skin - 1], 250f, 24f, 13f,
            Color.rgb(216, 180, 254), Paint.Align.RIGHT, negrito = false)
        p.color = Color.rgb(250, 204, 21)
        c.drawRect(14f, 30f, 250f, 52f, p)
        val rEsq = RectF(14f, 30f, 52f, 52f)
        val rDir = RectF(212f, 30f, 250f, 52f)
        botoes["skinEsq"] = rEsq
        botoes["skinDir"] = rDir
        p.color = Color.rgb(109, 40, 217)
        c.drawRect(rEsq, p); c.drawRect(rDir, p)
        texto(c, "◀", rEsq.centerX(), 47f, 18f, Color.WHITE)
        texto(c, "▶", rDir.centerX(), 47f, 18f, Color.WHITE)
        texto(c, "%02d / %02d".format(skin, defJogador.skins.size),
            132f, 47f, 18f, Color.rgb(30, 16, 8))
        texto(c, defCpu.skins[skinCpu - 1], 710f, 24f, 13f,
            Color.rgb(216, 180, 254), Paint.Align.LEFT, negrito = false)
        texto(c, "COSTUME CPU", 946f, 24f, 15f,
            Color.rgb(248, 113, 113), Paint.Align.RIGHT)
        p.color = Color.rgb(220, 38, 38)
        c.drawRect(710f, 30f, 946f, 52f, p)
        p.color = Color.rgb(60, 16, 30)
        c.drawRect(710f, 30f, 748f, 52f, p)
        c.drawRect(908f, 30f, 946f, 52f, p)
        texto(c, "2P", 729f, 47f, 14f, Color.WHITE)
        texto(c, "2P", 927f, 47f, 14f, Color.WHITE)
        texto(c, "%02d / %02d".format(skinCpu, defCpu.skins.size),
            828f, 47f, 18f, Color.WHITE)

        // Nome grande embaixo, na direcao da canela de cada selecionado
        for (lado in 0..1) {
            val faixa = if (lado == 0) RectF(6f, 408f, 270f, 452f)
                else RectF(690f, 408f, 954f, 452f)
            p.color = Color.argb(165, 8, 4, 24)
            c.drawRect(faixa, p)
            p.color = if (lado == 0) Color.rgb(250, 204, 21)
                else Color.rgb(248, 113, 113)
            c.drawRect(faixa.left, faixa.top, faixa.right, faixa.top + 3f, p)
            c.drawRect(faixa.left, faixa.bottom - 3f, faixa.right, faixa.bottom, p)
        }
        textoContornoSelecao(c, defJogador.nome, 138f, 442f, 38f,
            Color.WHITE, Color.rgb(109, 40, 217))
        textoContornoSelecao(c, defCpu.nome, 822f, 442f, 38f,
            Color.WHITE, Color.rgb(185, 28, 28))
        texto(c, "${defJogador.apelido} · ${defJogador.titulo}", 138f, 470f, 14f,
            Color.rgb(216, 180, 254), negrito = false)
        texto(c, "${defCpu.apelido} · ${defCpu.titulo}", 822f, 470f, 14f,
            Color.rgb(216, 180, 254), negrito = false)

        // Grade grande no centro: 6 + 10 + 10 + 6 quadrinhos; so os
        // primeiros 4 tem personagem, todos os outros ficam vazios
        val celulaW = 38f
        val celulaH = 64f
        val linhas = listOf(6, 10, 10, 6)
        var indice = 0
        for ((linha, colunas) in linhas.withIndex()) {
            val larguraGrade = colunas * celulaW + (colunas - 1) * 2f
            val x0 = 480f - larguraGrade / 2f
            val y0 = 150f + linha * 66f
            for (coluna in 0 until colunas) {
                val r = RectF(x0 + coluna * 40f, y0,
                    x0 + coluna * 40f + celulaW, y0 + celulaH)
                if (indice < LUTADORES.size) {
                    val def = LUTADORES[indice]
                    botoes["lutador$indice"] = r
                    desenharCelulaSelecao(c, def, skinEscolhida[indice], r)
                    if (indice == selJogador) {
                        val aceso = (tempoGlobal * 2.5f) % 1f < 0.65f
                        p.style = Paint.Style.STROKE; p.strokeWidth = 4f
                        p.color = if (aceso) Color.rgb(250, 204, 21)
                            else Color.argb(100, 250, 204, 21)
                        c.drawRect(RectF(r.left - 2f, r.top - 2f,
                            r.right + 2f, r.bottom + 2f), p)
                        p.style = Paint.Style.FILL
                        p.color = Color.rgb(250, 204, 21)
                        c.drawRect(r.left, r.top, r.left + 20f, r.top + 16f, p)
                        texto(c, "1P", r.left + 10f, r.top + 13f, 11f,
                            Color.rgb(30, 16, 8))
                    } else if (indice == selCpu) {
                        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
                        p.color = Color.rgb(248, 113, 113)
                        c.drawRect(RectF(r.left - 2f, r.top - 2f,
                            r.right + 2f, r.bottom + 2f), p)
                        p.style = Paint.Style.FILL
                        p.color = Color.rgb(220, 38, 38)
                        c.drawRect(r.right - 20f, r.top, r.right, r.top + 16f, p)
                        texto(c, "2P", r.right - 10f, r.top + 13f, 11f, Color.WHITE)
                    }
                } else {
                    // Quadrinho vazio, esperando personagem futuro
                    p.color = Color.argb(205, 10, 8, 30)
                    c.drawRect(r, p)
                    p.style = Paint.Style.STROKE; p.strokeWidth = 1.5f
                    p.color = Color.argb(140, 180, 190, 255)
                    c.drawRect(r, p)
                    p.color = Color.argb(45, 139, 92, 246)
                    c.drawRect(RectF(r.left + 4f, r.top + 4f,
                        r.right - 4f, r.bottom - 4f), p)
                    p.style = Paint.Style.FILL
                    texto(c, "?", r.centerX(), r.centerY() + 11f, 30f,
                        Color.argb(165, 167, 139, 250))
                }
                indice++
            }
        }

        // "?" preto/vermelho com chamas no centro da grade: celula
        // 2x2 preenchendo exatamente os quatro quadrinhos atras dela
        // (colunas centrais das duas linhas do meio, incluindo o
        // respiro de 2px entre eles); tocar entra na roleta
        val rCentro = RectF(441f, 216f, 519f, 346f)
        botoes["aleatorio"] = rCentro
        desenharInterrogacaoChamas(c, rCentro)

        // Caixa larga do canto esquerdo so no Versus/Treino (trocar
        // oponente); no Arcade ela nao existe, sem quadrado vazio.
        if (modo != Modo.ARCADE) {
            val rEsquerda = RectF(281f, 348f, 353f, 412f)
            caixa(c, rEsquerda, Color.argb(235, 12, 6, 28),
                Color.rgb(139, 92, 246), 4f)
            botoes["trocarCpu"] = rEsquerda
            texto(c, "OPONENTE", rEsquerda.centerX(), 368f, 12f,
                Color.rgb(248, 113, 113))
            texto(c, defCpu.nome, rEsquerda.centerX(), 388f, 14f, Color.WHITE)
            texto(c, "▶ TROCAR", rEsquerda.centerX(), 405f, 11f,
                Color.rgb(216, 180, 254), negrito = false)
        }
        // Centro embaixo da grade: VS, oponentes/instrucao e o
        // botao LUTAR bem no centro (sem quadro no canto)
        textoContornoSelecao(c, "VS", 480f, 438f, 28f,
            Color.rgb(250, 204, 21), Color.rgb(109, 40, 217))
        texto(c, when {
            roletaAtiva -> "ROLETA GIRANDO..."
            modo == Modo.ARCADE -> "Oponentes: " +
                arcadeOponentes.joinToString(" → ") { LUTADORES[it].nome }
            modo == Modo.VERSUS -> "toque num retrato ou no ? de chamas"
            else -> "oponente parado, aprenda os golpes"
        }, 480f, 460f, 15f, Color.rgb(200, 180, 230), negrito = false)
        val rLutar = RectF(370f, 472f, 590f, 518f)
        botoes["lutar"] = rLutar
        caixa(c, rLutar, Color.rgb(109, 40, 217), Color.rgb(250, 204, 21), 4f)
        texto(c, "LUTAR! ▶", rLutar.centerX(), 503f, 24f, Color.WHITE)
        texto(c, "versão 0.9.14", 480f, 533f, 12f,
            Color.rgb(150, 130, 185), negrito = false)

        // Player 1 / Player 2 nos cantos de baixo, como na referencia
        val p1 = RectF(10f, 490f, 196f, 534f)
        val p2 = RectF(764f, 490f, 950f, 534f)
        caixa(c, p1, Color.argb(240, 12, 6, 28), Color.rgb(250, 204, 21), 6f)
        caixa(c, p2, Color.argb(240, 12, 6, 28), Color.rgb(248, 113, 113), 6f)
        texto(c, "PLAYER", 20f, 508f, 13f, Color.WHITE, Paint.Align.LEFT)
        texto(c, "1", 30f, 531f, 30f, Color.rgb(250, 204, 21), Paint.Align.LEFT)
        desenharRetrato(c, defJogador, skin, RectF(78f, 495f, 118f, 529f))
        texto(c, "VOCÊ", 126f, 522f, 15f, Color.rgb(250, 204, 21), Paint.Align.LEFT)
        texto(c, "PLAYER", 940f, 508f, 13f, Color.WHITE, Paint.Align.RIGHT)
        texto(c, "2", 930f, 531f, 30f, Color.rgb(248, 113, 113), Paint.Align.RIGHT)
        desenharRetrato(c, defCpu, skinCpu, RectF(842f, 495f, 882f, 529f))
        texto(c, if (modo == Modo.TREINO) "OPONENTE" else "CPU",
            834f, 522f, 15f, Color.rgb(248, 113, 113), Paint.Align.RIGHT)
    }

    private fun desenharOpcoes(c: Canvas) {
        desenharGrade(c)
        texto(c, "OPÇÕES", 480f, 84f, 54f, Color.WHITE)
        val linhas = listOf(
            "Tempo do round" to if (tempoRound >= 99) "99" else tempoRound.toString(),
            "Dificuldade da CPU" to listOf("Fácil", "Normal", "Difícil")[dificuldade],
            "Som" to if (somLigado) "Ligado" else "Desligado",
            "Música" to if (musicaLigada) "Ligada" else "Desligada",
            "Cenário" to listOf("Aleatório","Prática","Usina do Metal","Terror")[cenarioOpcao]
        )
        for ((i, linha) in linhas.withIndex()) {
            val y = 150f + i * 62f
            texto(c, linha.first, 250f, y + 12f, 30f, Color.WHITE, Paint.Align.LEFT)
            val r = RectF(600f, y - 28f, 800f, y + 28f)
            botoes["opcao$i"] = r
            caixa(c, r, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
            texto(c, linha.second, 700f, y + 12f, 30f, Color.rgb(250, 204, 21))
        }
        texto(c, "Toque num valor pra trocar · baixo+especial = golpe forte", 480f, 466f, 19f, Color.rgb(200, 180, 230), negrito = false)
        val rVoltar = RectF(380f, 466f, 580f, 522f)
        botoes["voltar"] = rVoltar
        caixa(c, rVoltar, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
        texto(c, "VOLTAR", 480f, 504f, 28f, Color.WHITE)
    }

    private fun desenharLuta(c: Canvas) {
        desenharCenario(c)
        // Sombras
        for (l in listOf(j1, j2)) {
            // Sombra eliptica estilo SNK: encolhe e clareia no pulo
            val alt = min(1f, l.y / 220f)
            val larg = 74f - alt * 30f
            p.color = Color.argb((150 - alt * 80).toInt(), 0, 0, 0)
            c.drawOval(RectF(l.x - larg, CHAO - 9f, l.x + larg, CHAO + 11f), p)
            p.color = Color.argb((70 - alt * 40).toInt(), 0, 0, 0)
            c.drawOval(RectF(l.x - larg * 0.62f, CHAO - 6f, l.x + larg * 0.62f, CHAO + 8f), p)
            // Nucleo de contato bem escuro sob os pes (assenta no cenario)
            p.color = Color.argb((170 - alt * 110).toInt(), 0, 0, 0)
            c.drawOval(RectF(l.x - larg * 0.38f, CHAO - 4f, l.x + larg * 0.38f, CHAO + 6f), p)
        }
        desenharLutador(c, j2, j2.x, CHAO - j2.y, j2.virado, 1f)
        desenharLutador(c, j1, j1.x, CHAO - j1.y, j1.virado, 1f)
        // Projeteis: orbe, nota musical ou janela de codigo/erro do Nuscas
        for (pr in projeteis) {
            val cy = CHAO - pr.y
            if (pr.notaMusical) {
                val dir = if (pr.vx >= 0f) 1f else -1f
                p.color = Color.argb(90, 56, 189, 248)
                c.drawCircle(pr.x, cy, 30f, p)
                // Nota musical: cabeca oval, haste e bandeira
                p.color = Color.rgb(250, 204, 21)
                c.save(); c.rotate(-18f * dir, pr.x, cy)
                c.drawOval(RectF(pr.x - 15f, cy - 4f, pr.x + 13f, cy + 14f), p)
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
            } else if (pr.folhaTech) {
                // Janela de codigo/erro verde (computador hardware/software)
                p.color = Color.argb(90, 74, 222, 128)
                c.drawCircle(pr.x, cy, 34f, p)
                p.color = Color.rgb(8, 32, 20)
                c.drawRoundRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy + 26f), 6f, 6f, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 3f
                p.color = Color.rgb(74, 222, 128)
                c.drawRoundRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy + 26f), 6f, 6f, p)
                p.style = Paint.Style.FILL
                p.color = Color.rgb(22, 101, 52)
                c.drawRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy - 13f), p)
                p.color = Color.rgb(220, 38, 38)
                c.drawCircle(pr.x - 25f, cy - 19.5f, 4f, p)
                p.color = Color.rgb(250, 204, 21)
                c.drawCircle(pr.x - 13f, cy - 19.5f, 4f, p)
                // Linhas de codigo
                p.color = Color.rgb(134, 239, 172)
                c.drawRect(RectF(pr.x - 26f, cy - 7f, pr.x + 8f, cy - 3f), p)
                c.drawRect(RectF(pr.x - 18f, cy + 2f, pr.x + 24f, cy + 6f), p)
                c.drawRect(RectF(pr.x - 26f, cy + 11f, pr.x - 2f, cy + 15f), p)
                // Selo de erro
                p.color = Color.rgb(220, 38, 38)
                c.drawRoundRect(RectF(pr.x + 2f, cy + 8f, pr.x + 38f, cy + 26f), 4f, 4f, p)
                texto(c, "ERRO", pr.x + 20f, cy + 21f, 13f, Color.WHITE)
            } else {
                p.color = Color.argb(90, 168, 85, 247)
                c.drawCircle(pr.x, cy, 30f, p)
                p.color = Color.rgb(88, 28, 135)
                c.drawCircle(pr.x, cy, 19f, p)
                p.color = Color.rgb(216, 180, 254)
                c.drawCircle(pr.x - 5f, cy - 5f, 7f, p)
            }
        }
        // Particulas
        for (pt in particulas) {
            p.color = pt[5].toInt()
            c.drawCircle(pt[0], pt[1], 4f, p)
        }
        desenharHud(c)
        desenharControles(c)
        if (anuncio.isNotEmpty()) {
            val tam = when {
                anuncio.length > 24 -> 40f
                anuncio.length > 10 -> 54f
                else -> 84f
            }
            texto(c, anuncio, 480f, 250f, tam, Color.rgb(250, 204, 21))
        }
        if (fase == 3) {
            p.color = Color.argb(165,0,0,0); c.drawRect(0f,0f,VW,VH,p)
            val venc = if (j1.vitorias >= 2) j1 else j2
            desenharLutador(c, venc, 480f, 332f, 1, 0.78f, idleForcado=true)
            texto(c, if (campeao) "🏆 CAMPEÃO DO REAL FIGHTERS!" else "VITÓRIA", 480f, 112f, 40f, Color.rgb(250,204,21))
            texto(c, venc.def.nomeCompleto, 480f, 152f, 36f, Color.WHITE)
            val proxima = modo == Modo.ARCADE && j1.vitorias >= 2 && !campeao
            val r = RectF(280f, 336f, 680f, 398f); botoes["denovo"] = r
            caixa(c, r, Color.rgb(109,40,217), Color.rgb(250,204,21), 16f)
            texto(c, if (proxima) "PRÓXIMO OPONENTE ▶" else "REVANCHE", 480f, 377f, 32f, Color.WHITE)
            val r2 = RectF(340f, 412f, 620f, 466f); botoes["menu"] = r2
            caixa(c, r2, Color.argb(220,20,10,38), Color.rgb(139,92,246))
            texto(c, "MENU", 480f, 449f, 30f, Color.WHITE)
        }
        if (pausado) {
            p.color = Color.argb(170, 0, 0, 0)
            c.drawRect(0f, 0f, VW, VH, p)
            if (mostrandoComandos) {
                desenharComandos(c)
            } else {
                texto(c, "PAUSADO", 480f, 118f, 54f, Color.WHITE)
                val itens = listOf("continuar" to "CONTINUAR", "comandos" to "COMANDOS", "reiniciar" to "REINICIAR LUTA", "opcoesPausa" to "OPÇÕES", "sair" to "SAIR PRO MENU")
                for ((i, item) in itens.withIndex()) {
                    val r = RectF(320f, 140f + i * 62f, 640f, 194f + i * 62f)
                    botoes[item.first] = r
                    caixa(c, r, Color.argb(220, 20, 10, 38), Color.rgb(139, 92, 246))
                    texto(c, item.second, 480f, 176f + i * 62f, 27f, Color.WHITE)
                }
            }
        }
    }

    /** Ajuda de comandos (pausa > COMANDOS), pt-BR. */
    private fun desenharComandos(c: Canvas) {
        caixa(c, RectF(90f, 54f, 870f, 486f), Color.argb(238, 14, 7, 30), Color.rgb(250, 204, 21), 18f)
        texto(c, "COMANDOS", 480f, 102f, 42f, Color.rgb(250, 204, 21))
        val linhas = listOf(
            "Direcional arcade: ◀ ▶ andar · ▲ pular · ▼ agachar · trás defende",
            "SOCO · CHUTE · ESPECIAL (30) · TAUNT no meio só provoca",
            "BAIXO + especial = golpe forte (50) · soco-soco-chute = combo +4",
            "CIMA + ESPECIAL = golpe único de cada personagem:",
            "DARKNESS — Teleporte das Trevas atrás do oponente (20)",
            "BATUTA — Agarrão forte de perto / Ombrada de longe",
            "NUSCAS — Lag de computador: oponente lento (25)",
            "PIU — Dança musical: +energia e recupera um pouco"
        )
        for ((i, linhaTxt) in linhas.withIndex()) {
            val cor = if (i >= 4) Color.rgb(216, 180, 254) else Color.WHITE
            texto(c, linhaTxt, 480f, 148f + i * 34f, if (i == 3) 23f else 21f, cor,
                negrito = i == 3)
        }
        val r = RectF(380f, 428f, 580f, 476f); botoes["voltarComandos"] = r
        caixa(c, r, Color.rgb(109, 40, 217), Color.rgb(250, 204, 21), 12f)
        texto(c, "VOLTAR", 480f, 461f, 26f, Color.WHITE)
    }

    private fun desenharHud(c: Canvas) {
        // Barras de vida estilo KOF (inclinadas, frente a frente)
        barraVida(c, j1, esquerda = true)
        barraVida(c, j2, esquerda = false)
        // Timer no meio
        caixa(c, RectF(442f, 14f, 518f, 74f), Color.argb(220, 10, 5, 24), Color.rgb(250, 204, 21), 10f)
        texto(c, if (modo == Modo.TREINO) "∞" else max(0, timer.toInt() + 1).toString(),
            480f, 60f, 40f, Color.WHITE)
        if (modo == Modo.ARCADE) texto(c, "ARCADE ${arcadeEtapa+1}/${arcadeOponentes.size}", 92f, 122f, 18f, Color.rgb(250,204,21), Paint.Align.LEFT)
        if (comboHits >= 2 && comboT > 0f) texto(c, "${comboHits} HITS!", 120f, 150f, 34f, Color.rgb(250,204,21), Paint.Align.LEFT)
        if (comboTextoT > 0f) texto(c, "COMBO SOCO-SOCO-CHUTE +4!", 480f, 150f, 28f, Color.rgb(216,180,254))
        // Retratos estilo KOF nas pontas das barras
        desenharRetrato(c, j1.def, j1.skin, RectF(28f, 60f, 84f, 116f))
        desenharRetrato(c, j2.def, j2.skin, RectF(876f, 60f, 932f, 116f))
        texto(c, j1.def.nome, 92f, 96f, 24f, Color.WHITE, Paint.Align.LEFT)
        texto(c, j2.def.nome, 868f, 96f, 24f, Color.WHITE, Paint.Align.RIGHT)
        // Vitorias (bolinhas)
        for (i in 0 until 2) {
            p.color = if (j1.vitorias > i) Color.rgb(250, 204, 21) else Color.argb(120, 255, 255, 255)
            c.drawCircle(252f + i * 26f, 88f, 9f, p)
            p.color = if (j2.vitorias > i) Color.rgb(250, 204, 21) else Color.argb(120, 255, 255, 255)
            c.drawCircle(752f - i * 26f, 88f, 9f, p)
        }
        // Barras de energia embaixo
        barraEnergia(c, j1, esquerda = true)
        barraEnergia(c, j2, esquerda = false)
        // Botao pausa
        val r = RectF(888f, 104f, 944f, 152f)
        botoes["pausa"] = r
        caixa(c, r, Color.argb(170, 20, 10, 38), Color.rgb(139, 92, 246), 10f)
        texto(c, "II", 916f, 139f, 24f, Color.WHITE)
    }

    private fun barraVida(c: Canvas, l: Lutador, esquerda: Boolean) {
        val x0 = if (esquerda) 30f else 530f
        val larg = 400f
        val caminho = Path()
        if (esquerda) {
            caminho.moveTo(x0, 22f); caminho.lineTo(x0 + larg, 22f)
            caminho.lineTo(x0 + larg - 22f, 52f); caminho.lineTo(x0, 52f)
        } else {
            caminho.moveTo(x0 + 22f, 22f); caminho.lineTo(x0 + larg, 22f)
            caminho.lineTo(x0 + larg, 52f); caminho.lineTo(x0, 52f)
        }
        caminho.close()
        p.color = Color.rgb(60, 10, 10); c.drawPath(caminho, p)
        val frac = (l.vida / l.def.vidaMax).coerceIn(0f, 1f)
        c.save(); c.clipPath(caminho)
        p.color = when {
            frac > 0.5f -> Color.rgb(74, 222, 128)
            frac > 0.25f -> Color.rgb(250, 204, 21)
            else -> Color.rgb(239, 68, 68)
        }
        if (esquerda) c.drawRect(x0, 22f, x0 + larg * frac, 52f, p)
        else c.drawRect(x0 + larg * (1f - frac), 22f, x0 + larg, 52f, p)
        // Brilho superior + segmentos estilo KOF
        p.color = Color.argb(110, 255, 255, 255)
        c.drawRect(x0, 22f, x0 + larg, 30f, p)
        p.color = Color.argb(90, 0, 0, 0)
        var sx = x0 + 40f
        while (sx < x0 + larg) { c.drawRect(sx, 22f, sx + 2f, 52f, p); sx += 40f }
        c.restore()
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f; p.color = Color.WHITE
        c.drawPath(caminho, p)
        p.style = Paint.Style.FILL
    }

    private fun barraEnergia(c: Canvas, l: Lutador, esquerda: Boolean) {
        val x0 = if (esquerda) 30f else 690f
        val larg = 240f
        caixa(c, RectF(x0, 502f, x0 + larg, 526f), Color.argb(200, 10, 5, 24), Color.rgb(56, 189, 248), 6f)
        val frac = (l.energia / 100f).coerceIn(0f, 1f)
        p.color = if (l.energia >= 30f) Color.rgb(56, 189, 248) else Color.rgb(30, 90, 130)
        if (esquerda) c.drawRect(x0 + 3f, 505f, x0 + 3f + (larg - 6f) * frac, 523f, p)
        else c.drawRect(x0 + larg - 3f - (larg - 6f) * frac, 505f, x0 + larg - 3f, 523f, p)
        texto(c, "ENERGIA", if (esquerda) x0 + 6f else x0 + larg - 6f, 520f, 14f,
            Color.rgb(165, 220, 255), if (esquerda) Paint.Align.LEFT else Paint.Align.RIGHT, negrito = false)
    }

    /**
     * Layout pedido pelo Guigo (0.9.2): so direcional em cruz igual
     * manete de arcade a esquerda; a direita, em fileira, SOCO, CHUTE
     * e ESPECIAL redondos; TAUNT redondo no meio inferior.
     * O direcional aceita diagonal e deslizar o dedo entre direcoes,
     * sem atrapalhar o multi-toque com os botoes de acao.
     */
    private fun desenharControles(c: Canvas) {
        desenharDirecionalArcade(c)
        botaoRedondo(c, "soco", 690f, 408f, 46f, "SOCO", Color.rgb(239, 68, 68))
        botaoRedondo(c, "chute", 795f, 408f, 46f, "CHUTE", Color.rgb(56, 189, 248))
        botaoRedondo(c, "especial", 900f, 408f, 46f, "ESPECIAL", Color.rgb(168, 85, 247))
        botaoRedondo(c, "taunt", 480f, 460f, 40f, "TAUNT", Color.rgb(250, 204, 21))
    }

    private fun desenharDirecionalArcade(c: Canvas) {
        // Cruz unica: centro (120,394), braco de 66px, total 198x198.
        botoes["direcional"] = RectF(21f, 295f, 219f, 493f)
        val cruz = Path().apply {
            moveTo(87f, 295f); lineTo(153f, 295f); lineTo(153f, 361f)
            lineTo(219f, 361f); lineTo(219f, 427f); lineTo(153f, 427f)
            lineTo(153f, 493f); lineTo(87f, 493f); lineTo(87f, 427f)
            lineTo(21f, 427f); lineTo(21f, 361f); lineTo(87f, 361f); close()
        }
        // Sombra + corpo da cruz
        c.save(); c.translate(0f, 5f)
        p.style = Paint.Style.FILL; p.color = Color.argb(130, 0, 0, 0)
        c.drawPath(cruz, p); c.restore()
        p.color = Color.argb(175, 20, 10, 38); c.drawPath(cruz, p)
        // Braco aceso conforme a direcao segurada (diagonal acende dois)
        p.color = Color.argb(225, 109, 40, 217)
        if (apertados.contains("cima")) c.drawRect(87f, 295f, 153f, 394f, p)
        if (apertados.contains("baixo")) c.drawRect(87f, 394f, 153f, 493f, p)
        if (apertados.contains("esq")) c.drawRect(21f, 361f, 120f, 427f, p)
        if (apertados.contains("dir")) c.drawRect(120f, 361f, 219f, 427f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.rgb(168, 85, 247); c.drawPath(cruz, p)
        p.style = Paint.Style.FILL
        // Miolo da manete
        p.color = Color.argb(230, 46, 16, 101); c.drawCircle(120f, 394f, 27f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.rgb(216, 180, 254); c.drawCircle(120f, 394f, 27f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(180, 255, 255, 255); c.drawCircle(111f, 385f, 8f, p)
        texto(c, "▲", 120f, 338f, 34f, Color.WHITE)
        texto(c, "▼", 120f, 468f, 34f, Color.WHITE)
        texto(c, "◀", 58f, 406f, 34f, Color.WHITE)
        texto(c, "▶", 182f, 406f, 34f, Color.WHITE)
    }

    private fun botaoRedondo(c: Canvas, nome: String, cx: Float, cy: Float,
                             raio: Float, rotulo: String, cor: Int) {
        botoes[nome] = RectF(cx - raio, cy - raio, cx + raio, cy + raio)
        val ativo = apertados.contains(nome) || ponteiros.containsValue(nome)
        // Sombra, aro colorido e miolo (apertado acende e "afunda")
        p.style = Paint.Style.FILL; p.color = Color.argb(130, 0, 0, 0)
        c.drawCircle(cx, cy + 5f, raio, p)
        p.color = if (ativo) cor else Color.argb(175, 20, 10, 38)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 4f; p.color = cor
        c.drawCircle(cx, cy, raio - 2f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(if (ativo) 90 else 55, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.34f, p)
        texto(c, rotulo, cx, cy + 6f, if (rotulo.length > 5) 15f else 18f, Color.WHITE)
    }

    /** Ponto dentro da cruz do direcional (cantos vazios nao contam). */
    private fun pontoNoDirecional(x: Float, y: Float): Boolean =
        (x in 87f..153f && y in 295f..493f) || (x in 21f..219f && y in 361f..427f)

    /** Recalcula as direcoes seguradas a partir de todos os dedos no direcional. */
    private fun atualizarDirecional(id: Int, x: Float, y: Float) {
        val dirs = mutableSetOf<String>()
        // Fora da area expandida da manete, solta a direcao
        if (x in -10f..250f && y in 264f..524f) {
            val dx = x - 120f
            val dy = y - 394f
            if (dx < -26f) dirs.add("esq") else if (dx > 26f) dirs.add("dir")
            if (dy < -26f) dirs.add("cima") else if (dy > 26f) dirs.add("baixo")
        }
        direcoesPorPonteiro[id] = dirs
        apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
        for (d in direcoesPorPonteiro.values) apertados.addAll(d)
    }

    private fun soltarDirecional(id: Int) {
        if (direcoesPorPonteiro.remove(id) != null) {
            apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
            for (d in direcoesPorPonteiro.values) apertados.addAll(d)
        }
    }

    private fun linha(c: Canvas, x1: Float, y1: Float, x2: Float, y2: Float, larg: Float, cor: Int) {
        p.style = Paint.Style.STROKE
        p.strokeWidth = larg
        p.strokeCap = Paint.Cap.ROUND
        p.color = cor
        c.drawLine(x1, y1, x2, y2, p)
        p.style = Paint.Style.FILL
    }

    /**
     * Desenha o lutador por codigo. Guigo: magrinho normal (bracos finos,
     * sem musculo), cabelao cacheado roxo, bigode + cavanhaque, olhos com
     * lapis, colete metal preto aberto sobre camiseta Darkness Metal,
     * jeans rasgado e tenis. Idle de bracos cruzados com aura roxa fraca.
     */
    /** Pose conforme o estado do lutador. */
    private fun poseDoLutador(l: Lutador, idleForcado: Boolean): String = when {
        idleForcado -> "idle"
        l.caido -> "hit"
        fase >= 2 && vencedorRound === l -> "vitoria"
        l.hitstun > 0f -> "hit"
        l.ataque == 1 -> "soco"
        l.ataque == 2 -> "chute"
        l.ataque == 3 || l.ataque == 5 || l.ataque == 6 -> "especial"
        l.ataque == 4 -> "taunt"
        !l.noChao() -> "pular"
        l.agachado || l.defendendo -> "agachar"
        l.andando != 0 -> "andar"
        else -> "idle"
    }

    // Altura de cada pose em relacao ao idle (agachar/pular sao mais baixas)
    private fun fatorPose(pose: String): Float = when (pose) {
        "andar" -> 0.99f; "soco" -> 0.92f; "chute" -> 0.96f
        "especial" -> 0.97f; "taunt" -> 0.98f; "agachar" -> 0.86f
        "pular" -> 0.8f; "hit" -> 0.92f; else -> 1f
    }

    /**
     * Desenha o sprite da skin escolhida (igual ao aprovado pelo Guigo),
     * espelhando quando virado pra esquerda. Retorna false
     * se o sprite nao carregou (ai usa o desenho por codigo de reserva).
     */
    private fun desenharSprite(c: Canvas, l: Lutador, x: Float, baseY: Float,
                               virado: Int, s: Float, idleForcado: Boolean): Boolean {
        val pose = poseDoLutador(l, idleForcado)
        val bmp = obterSprite(l.def, l.skin, pose) ?: return false
        val t = tempoGlobal
        var altura = 252f * s * fatorPose(pose)
        var bob = 0f
        when (pose) {
            "idle", "vitoria" -> altura *= 1f + sin(t * 3f + x * 0.01f) * 0.008f
            "andar" -> bob = -abs(sin(t * 14f)) * 5f * s
        }
        val largura = altura * bmp.width / bmp.height
        val piscando = l.piscar > 0f && (tempoGlobal * 20f).toInt() % 2 == 0
        p.isFilterBitmap = false // sprite crocante estilo SNK (nearest)
        val destino = if (l.caido && !idleForcado)
            RectF(-largura * 0.32f, -altura, largura * 0.68f, 0f)
        else RectF(-largura / 2f, -altura, largura / 2f, 0f)
        c.save()
        c.translate(x, baseY + bob)
        c.scale(virado.toFloat(), 1f)
        if (l.caido && !idleForcado) c.rotate(-78f) // deitado no chao
        else if (pose == "andar") c.rotate(sin(t * 14f) * 1.6f)
        // Contorno escuro integrado: silhueta do sprite deslocada nos
        // 8 lados, igual ao contorno dos sprites SNK/KOF
        p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
            0f, 0f, 0f, 0f, 8f, 0f, 0f, 0f, 0f, 4f,
            0f, 0f, 0f, 0f, 18f, 0f, 0f, 0f, 0.62f, 0f)))
        val contorno = 2.2f * s
        for ((ox, oy) in listOf(-contorno to 0f, contorno to 0f, 0f to -contorno,
                0f to contorno, -contorno to -contorno, contorno to -contorno,
                -contorno to contorno, contorno to contorno)) {
            c.drawBitmap(bmp, null, RectF(destino.left + ox, destino.top + oy,
                destino.right + ox, destino.bottom + oy), p)
        }
        p.colorFilter = when {
            piscando -> ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 0f, 255f,
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 1f, 0f)))
            else -> null
        }
        c.drawBitmap(bmp, null, destino, p)
        c.restore()
        p.colorFilter = null
        // Marca de ansiedade no taunt (estalando os dedos)
        if (pose == "taunt") {
            texto(c, "💢", x + 44f * s * virado, baseY - altura - 8f * s, 22f * s, Color.WHITE)
        }
        // Escudo azul ao defender (a pose ja e a de agachar/guarda)
        if (l.defendendo && !idleForcado) {
            p.style = Paint.Style.STROKE; p.strokeWidth = 4f * s
            p.color = Color.argb(180, 56, 189, 248)
            c.drawArc(RectF(x - 58f * s, baseY - altura * 0.92f,
                            x + 58f * s, baseY - altura * 0.08f),
                if (virado > 0) -70f else 110f, 140f, false, p)
            p.style = Paint.Style.FILL
        }
        // Aura das trevas do Darkness com energia alta / teleporte
        if (l.def.nome == "DARKNESS" && (l.energia >= 50f || l.invulnT > 0f) && !idleForcado) {
            val pulso = 0.5f + 0.5f * sin(tempoGlobal * 6f)
            p.color = Color.argb((46 + pulso * 44).toInt(), 168, 85, 247)
            c.drawOval(RectF(x - 58f * s, baseY - altura * 1.02f, x + 58f * s, baseY), p)
        }
        // Janela CARREGANDO do lag do Nuscas
        if (l.lagT > 0f && !idleForcado) {
            caixa(c, RectF(x - 62f * s, baseY - altura - 52f * s, x + 62f * s, baseY - altura - 18f * s),
                Color.argb(225, 8, 32, 20), Color.rgb(74, 222, 128), 6f)
            val pontos = ".".repeat(1 + (tempoGlobal * 2f).toInt() % 3)
            texto(c, "CARREGANDO$pontos", x, baseY - altura - 28f * s, 15f * s, Color.rgb(134, 239, 172))
        }
        if (l.dancaT > 0f && !idleForcado) {
            texto(c, "♪ ♫ ♪", x, baseY - altura - 24f * s + sin(tempoGlobal * 8f) * 6f,
                30f * s, Color.rgb(56, 189, 248))
        }
        return true
    }

    private fun desenharLutador(c: Canvas, l: Lutador, x: Float, baseY: Float, virado: Int,
                                s: Float, idleForcado: Boolean = false) {
        if (desenharSprite(c, l, x, baseY, virado, s, idleForcado)) return
        val def = l.def
        val f = virado.toFloat()
        val t = tempoGlobal
        val respirar = sin(t * 3f + x * 0.01f) * 2f * s
        val agachado = l.agachado && !idleForcado
        val alturaQuadril = (if (agachado) 62f else 96f) * s
        val quadrilY = baseY - alturaQuadril + respirar * 0.3f
        val ombroY = quadrilY - (if (agachado) 44f else 62f) * s + respirar
        val cabecaY = ombroY - 30f * s
        val inclinacao = when {
            l.caido -> 0f
            l.hitstun > 0f -> -10f * s
            l.ataque == 2 -> 8f * s
            agachado -> 10f * s
            else -> 3f * s
        } * f
        val ombroX = x + inclinacao
        val cabecaX = ombroX + 4f * s * f
        val piscando = l.piscar > 0f && (tempoGlobal * 20f).toInt() % 2 == 0
        val pele = if (piscando) Color.WHITE else def.pele
        val roupa = if (piscando) Color.WHITE else def.roupa

        if (l.caido) {
            // Caido no chao
            linha(c, x - 70f * s * f, baseY - 14f * s, x + 40f * s * f, baseY - 18f * s, 20f * s, def.calca)
            linha(c, x + 30f * s * f, baseY - 18f * s, x + 86f * s * f, baseY - 22f * s, 24f * s, roupa)
            p.color = pele
            c.drawCircle(x + 104f * s * f, baseY - 24f * s, 17f * s, p)
            desenharCabelo(c, x + 104f * s * f, baseY - 24f * s, f, s, def, caido = true)
            return
        }

        // Aura roxa fraca (idle e especial)
        if (idleForcado || (l.ataque == 0 && l.noChao()) || l.ataque == 3) {
            val pulso = 0.5f + 0.5f * sin(t * 4f)
            p.color = Color.argb((36 + pulso * 30).toInt(), 168, 85, 247)
            c.drawOval(RectF(x - 46f * s, cabecaY - 34f * s, x + 46f * s, baseY), p)
        }

        // Pernas finas (jeans) + tenis
        val passo = if (l.andando != 0 && !idleForcado) sin(t * 14f) * 22f * s else 0f
        val peTrasX: Float; val peTrasY: Float; val peFrenteX: Float; val peFrenteY: Float
        when {
            l.ataque == 2 -> { // chute: perna da frente esticada
                peFrenteX = x + 86f * s * f; peFrenteY = quadrilY + 6f * s
                peTrasX = x - 16f * s * f; peTrasY = baseY
            }
            !l.noChao() && !idleForcado -> { // no ar: pernas dobradas
                peFrenteX = x + 30f * s * f; peFrenteY = baseY - 34f * s
                peTrasX = x - 24f * s * f; peTrasY = baseY - 18f * s
            }
            agachado -> {
                peFrenteX = x + 38f * s * f; peFrenteY = baseY
                peTrasX = x - 34f * s * f; peTrasY = baseY
            }
            else -> {
                peFrenteX = x + (24f * s + passo) * f; peFrenteY = baseY - max(0f, passo) * 0.4f
                peTrasX = x + (-24f * s - passo) * f; peTrasY = baseY - max(0f, -passo) * 0.4f
            }
        }
        // Perna de tras, depois a da frente (joelho no meio)
        linha(c, x, quadrilY, (x + peTrasX) / 2 + 8f * s * f, (quadrilY + peTrasY) / 2, 15f * s, def.calca)
        linha(c, (x + peTrasX) / 2 + 8f * s * f, (quadrilY + peTrasY) / 2, peTrasX, peTrasY - 6f * s, 13f * s, def.calca)
        linha(c, x, quadrilY, (x + peFrenteX) / 2 + 10f * s * f, (quadrilY + peFrenteY) / 2, 15f * s, def.calca)
        linha(c, (x + peFrenteX) / 2 + 10f * s * f, (quadrilY + peFrenteY) / 2, peFrenteX, peFrenteY - 6f * s, 13f * s, def.calca)
        // Rasgo no jeans (detalhe claro no joelho)
        p.color = pele
        c.drawCircle((x + peFrenteX) / 2 + 12f * s * f, (quadrilY + peFrenteY) / 2, 4f * s, p)
        // Tenis
        linha(c, peTrasX - 6f * s * f, peTrasY - 4f * s, peTrasX + 14f * s * f, peTrasY - 4f * s, 10f * s, Color.rgb(24, 24, 30))
        linha(c, peFrenteX - 6f * s * f, peFrenteY - 4f * s, peFrenteX + 14f * s * f, peFrenteY - 4f * s, 10f * s, Color.rgb(24, 24, 30))

        // Cabelao atras do corpo (cacheado, ate a cintura)
        desenharCabelo(c, cabecaX, cabecaY, f, s, def, caido = false)

        // Torso magrinho: camiseta + colete aberto
        linha(c, x, quadrilY, ombroX, ombroY, 30f * s, Color.rgb(28, 20, 40))
        // Colete metal (laterais pretas)
        linha(c, x - 13f * s * f, quadrilY, ombroX - 14f * s * f, ombroY, 13f * s, roupa)
        linha(c, x + 13f * s * f, quadrilY, ombroX + 14f * s * f, ombroY, 13f * s, roupa)
        // Estampa Darkness Metal no peito
        texto(c, "DM", ombroX + 2f * s * f, ombroY + 26f * s, 15f * s, def.aura)

        // Bracos finos conforme a pose
        val ombroFrenteX = ombroX + 12f * s * f
        val ombroTrasX = ombroX - 12f * s * f
        when {
            l.ataque == 1 -> { // soco
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 62f * s * f, ombroY + 10f * s, 11f * s, pele)
                p.color = pele; c.drawCircle(ombroFrenteX + 68f * s * f, ombroY + 10f * s, 9f * s, p)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 10f * s * f, ombroY + 40f * s, 11f * s, pele)
            }
            l.ataque == 3 -> { // especial: maos juntas pra frente com orbe
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 44f * s * f, ombroY + 22f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 52f * s * f, ombroY + 30f * s, 11f * s, pele)
                p.color = Color.argb(120, 168, 85, 247)
                c.drawCircle(ombroFrenteX + 56f * s * f, ombroY + 24f * s, 20f * s, p)
            }
            l.ataque == 4 -> { // taunt: bracos pra frente, maos cruzadas estalando dedos
                val tremida = sin(t * 40f) * 2f * s
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 52f * s * f, ombroY + 18f * s + tremida, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 60f * s * f, ombroY + 10f * s - tremida, 11f * s, pele)
                texto(c, "✦", ombroFrenteX + 66f * s * f, ombroY + 8f * s, 20f * s, Color.rgb(250, 204, 21))
                texto(c, "💢", cabecaX + 30f * s * f, cabecaY - 22f * s, 20f * s, Color.WHITE)
            }
            l.defendendo -> { // guarda
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 26f * s * f, ombroY + 30f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 30f * s * f, ombroY + 14f * s, 11f * s, pele)
                p.style = Paint.Style.STROKE; p.strokeWidth = 4f * s
                p.color = Color.argb(180, 56, 189, 248)
                c.drawArc(RectF(x - 8f * s, ombroY - 16f * s, x + 76f * s * f, quadrilY + 20f * s),
                    if (f > 0) -70f else 110f, 140f, false, p)
                p.style = Paint.Style.FILL
            }
            l.hitstun > 0f -> {
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX - 20f * s * f, ombroY - 16f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX - 26f * s * f, ombroY + 24f * s, 11f * s, pele)
            }
            else -> { // idle: bracos cruzados (pose dele) com aura nos bracos
                linha(c, ombroTrasX, ombroY + 8f * s, ombroX + 20f * s * f, ombroY + 34f * s, 11f * s, pele)
                linha(c, ombroFrenteX, ombroY + 8f * s, ombroX - 16f * s * f, ombroY + 40f * s, 11f * s, pele)
                val pulso = 0.5f + 0.5f * sin(t * 4f)
                p.color = Color.argb((70 + pulso * 60).toInt(), 168, 85, 247)
                c.drawOval(RectF(ombroX - 26f * s, ombroY + 14f * s, ombroX + 30f * s, ombroY + 50f * s), p)
            }
        }

        // Cabeca: rosto, olhos com lapis, bigode + cavanhaque
        p.color = pele
        c.drawCircle(cabecaX, cabecaY, 19f * s, p)
        // Sombra/lapis nos olhos
        p.color = Color.argb(160, 30, 20, 50)
        c.drawOval(RectF(cabecaX + 2f * s * f - 8f * s, cabecaY - 8f * s,
            cabecaX + 2f * s * f + 14f * s, cabecaY + 4f * s), p)
        p.color = Color.rgb(20, 16, 28)
        c.drawCircle(cabecaX + 9f * s * f, cabecaY - 2f * s, 3.2f * s, p)
        // Sobrancelha
        linha(c, cabecaX + 2f * s * f, cabecaY - 10f * s, cabecaX + 15f * s * f, cabecaY - 8f * s, 3.5f * s, Color.rgb(24, 18, 30))
        run {
            // Bigode + cavanhaque
            p.color = Color.rgb(28, 20, 34)
            c.drawOval(RectF(cabecaX + 2f * s * f - 9f * s, cabecaY + 6f * s,
                cabecaX + 2f * s * f + 15f * s, cabecaY + 13f * s), p)
            val barba = Path()
            barba.moveTo(cabecaX - 6f * s, cabecaY + 12f * s)
            barba.lineTo(cabecaX + 16f * s * f, cabecaY + 12f * s)
            barba.lineTo(cabecaX + 6f * s * f, cabecaY + 30f * s)
            barba.close()
            c.drawPath(barba, p)
        }
        // Franja cacheada por cima
        desenharFranja(c, cabecaX, cabecaY, f, s, def)
    }

    private fun desenharCabelo(c: Canvas, cabecaX: Float, cabecaY: Float, f: Float, s: Float,
                               def: LutadorDef, caido: Boolean) {
        // Cachos: fileiras de circulos descendo pelas costas e lados
        p.color = def.cabelo
        val comprimento = if (caido) 4 else 7
        for (i in 0 until comprimento) {
            val yy = cabecaY - 14f * s + i * 15f * s
            val onda = sin(i * 1.7f) * 4f * s
            c.drawCircle(cabecaX - 17f * s * f + onda, yy, 11f * s, p)
            c.drawCircle(cabecaX - 8f * s * f - onda, yy + 6f * s, 10f * s, p)
            if (i < 3) c.drawCircle(cabecaX + 15f * s * f + onda, yy + 4f * s, 9f * s, p)
        }
        // Brilho roxo nos cachos
        p.color = Color.argb(120, 192, 132, 252)
        for (i in 0 until comprimento) {
            val yy = cabecaY - 18f * s + i * 15f * s
            c.drawCircle(cabecaX - 20f * s * f, yy, 4f * s, p)
        }
    }

    private fun desenharFranja(c: Canvas, cabecaX: Float, cabecaY: Float, f: Float, s: Float, def: LutadorDef) {
        p.color = def.cabelo
        for (i in -2..2) {
            c.drawCircle(cabecaX + i * 9f * s + 3f * s * f, cabecaY - 16f * s + abs(i) * 2.5f * s, 9.5f * s, p)
        }
    }

    // ---------------- toque ----------------

    override fun onTouchEvent(event: MotionEvent): Boolean {
        val escala = min(width / VW, height / VH)
        val ox = (width - VW * escala) / 2f
        val oy = (height - VH * escala) / 2f
        fun converter(px: Float, py: Float): Pair<Float, Float> =
            Pair((px - ox) / escala, (py - oy) / escala)

        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN, MotionEvent.ACTION_POINTER_DOWN -> {
                val idx = event.actionIndex
                val (vx, vy) = converter(event.getX(idx), event.getY(idx))
                val nome = if (tela == Tela.LUTA && !pausado && pontoNoDirecional(vx, vy)) {
                    "direcional"
                } else {
                    botoes.entries.firstOrNull {
                        it.key.startsWith("skin") && it.value.contains(vx, vy)
                    }?.key ?: botoes.entries.firstOrNull {
                        it.key != "direcional" && it.value.contains(vx, vy)
                    }?.key
                }
                if (nome != null) {
                    val id = event.getPointerId(idx)
                    ponteiros[id] = nome
                    if (nome == "direcional") atualizarDirecional(id, vx, vy)
                    apertar(nome)
                }
            }
            MotionEvent.ACTION_MOVE -> {
                for (i in 0 until event.pointerCount) {
                    val id = event.getPointerId(i)
                    if (ponteiros[id] == "direcional") {
                        val (vx, vy) = converter(event.getX(i), event.getY(i))
                        atualizarDirecional(id, vx, vy)
                    }
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_POINTER_UP, MotionEvent.ACTION_CANCEL -> {
                val idx = event.actionIndex
                val id = event.getPointerId(idx)
                val nome = ponteiros.remove(id)
                if (nome == "direcional") soltarDirecional(id)
                else if (nome != null) apertados.remove(nome)
                if (event.actionMasked == MotionEvent.ACTION_CANCEL) {
                    ponteiros.clear(); apertados.clear(); direcoesPorPonteiro.clear()
                }
            }
        }
        return true
    }

    private fun apertar(nome: String) {
        when (tela) {
            Tela.TITULO -> {
                bip(ToneGenerator.TONE_PROP_ACK, 150)
                tela = Tela.MENU
            }
            Tela.MENU -> {
                if (nome.startsWith("menu")) {
                    bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    when (nome) {
                        "menu0" -> { modo = Modo.ARCADE; selCpu = outroLutador(selJogador); tela = Tela.SELECAO }
                        "menu1" -> { modo = Modo.VERSUS; selCpu = outroLutador(selJogador); tela = Tela.SELECAO }
                        "menu2" -> { modo = Modo.TREINO; selCpu = outroLutador(selJogador); tela = Tela.SELECAO }
                        "menu3" -> { opcoesDeLuta=false; tela = Tela.OPCOES }
                        "menu4" -> tela = Tela.CREDITOS
                    }
                }
            }
            Tela.SELECAO -> {
                if (roletaAtiva) {
                    // Durante o giro so o voltar responde (cancela)
                    if (nome == "voltar") { roletaAtiva = false; tela = Tela.MENU }
                    return
                }
                when {
                    nome == "skinEsq" || nome == "skinDir" -> {
                        val def = LUTADORES[selJogador]
                        val delta = if (nome == "skinDir") 1 else -1
                        skinEscolhida[selJogador] =
                            (skinEscolhida[selJogador] - 1 + delta + def.skins.size) %
                                def.skins.size + 1
                        bip(ToneGenerator.TONE_PROP_BEEP, 70)
                    }
                    nome == "trocarCpu" -> {
                        do { selCpu = (selCpu + 1) % LUTADORES.size } while (selCpu == selJogador)
                        bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    }
                    nome == "aleatorio" -> {
                        roletaAtiva = true
                        roletaT = 1.4f
                        roletaPassoT = 0f
                        bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    }
                    nome.startsWith("lutador") -> {
                        selJogador = nome.removePrefix("lutador").toInt()
                        sincronizarSelecao()
                        bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    }
                    nome == "lutar" -> {
                        if (modo == Modo.ARCADE) {
                            arcadeOponentes = LUTADORES.indices.filter { it != selJogador }
                            arcadeEtapa = 0; selCpu = arcadeOponentes[0]
                        }
                        bip(ToneGenerator.TONE_PROP_ACK, 150); comecarPartida()
                    }
                    nome == "voltar" -> tela = Tela.MENU
                }
            }
            Tela.CREDITOS -> { if (nome == "voltar") tela = Tela.MENU }
            Tela.OPCOES -> {
                when (nome) {
                    "opcao0" -> tempoRound = when (tempoRound) { 30 -> 60; 60 -> 99; else -> 30 }
                    "opcao1" -> dificuldade = (dificuldade + 1) % 3
                    "opcao2" -> somLigado = !somLigado
                    "opcao3" -> { musicaLigada = !musicaLigada; if (musicaLigada) iniciarMusica() else pararMusica() }
                    "opcao4" -> cenarioOpcao = (cenarioOpcao + 1) % 4
                    "voltar" -> tela = if (opcoesDeLuta) Tela.LUTA else Tela.MENU
                }
                bip(ToneGenerator.TONE_PROP_BEEP, 70)
            }
            Tela.LUTA -> {
                if (pausado) {
                    when (nome) {
                        "comandos" -> mostrandoComandos = true
                        "voltarComandos" -> mostrandoComandos = false
                        "continuar" -> { pausado = false; mostrandoComandos = false }
                        "reiniciar" -> { pausado = false; comecarPartida() }
                        "opcoesPausa" -> { opcoesDeLuta = true; tela = Tela.OPCOES }
                        "sair" -> { pausado = false; mostrandoComandos = false; tela = Tela.MENU }
                    }
                    return
                }
                when (nome) {
                    "pausa" -> pausado = true
                    "denovo" -> {
                        if (modo == Modo.ARCADE && j1.vitorias >= 2 && !campeao) {
                            arcadeEtapa++; selCpu = arcadeOponentes[arcadeEtapa]
                        }
                        comecarPartida()
                    }
                    "menu" -> tela = Tela.MENU
                    "soco" -> atacar(j1, 1)
                    "chute" -> atacar(j1, 2)
                    "especial" -> atacar(j1, when {
                        apertados.contains("cima") -> 6
                        apertados.contains("baixo") -> 5
                        else -> 3
                    })
                    "taunt" -> atacar(j1, 4) // so implicar com o adversario
                    "direcional" -> { /* direcoes ja estao em apertados */ }
                    else -> apertados.add(nome)
                }
            }
        }
    }
}
