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
import android.graphics.RectF
import android.graphics.Typeface
import android.media.AudioManager
import android.media.ToneGenerator
import android.os.Bundle
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sin
import kotlin.random.Random

/**
 * Guigo Fighters Mobile 0.3.0 - skins + Rodolpho jogavel.
 * Menu classico tipo KOF, selecao com troca de skin, luta no cenario de
 * pratica com grade, barras de vida/energia, timer, rounds, CPU simples,
 * raposinha companheira (so com o Guigo). Sprites em
 * assets/sprites/<personagem>/skin<N>/<pose>.png, das folhas de poses
 * aprovadas por ele; cenario/HUD/raposinha desenhados por codigo.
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

enum class Tela { MENU, SELECAO, LUTA, OPCOES }
enum class Modo { ARCADE, VERSUS, TREINO }

data class LutadorDef(
    val nome: String,
    val titulo: String,
    val pele: Int,
    val cabelo: Int,
    val roupa: Int,
    val calca: Int,
    val aura: Int,
    val boneco: Boolean = false,
    // Pasta dos sprites e nomes das skins (vazio = usa sprites do Guigo
    // com filtro, caso do Espelho e do Boneco)
    val pasta: String = "guigo",
    val skins: List<String> = emptyList()
)

val LUTADORES = listOf(
    LutadorDef("GUIGO", "Magia das Trevas", Color.rgb(232, 190, 160), Color.rgb(88, 28, 135),
        Color.rgb(18, 18, 24), Color.rgb(38, 44, 66), Color.rgb(168, 85, 247),
        pasta = "guigo",
        skins = listOf("Trevas Profundas", "Colete Metal", "Camisa Roxa",
            "Correntes", "Aura Intensa", "Touca", "Touca Longa")),
    LutadorDef("RODOLPHO", "Força do Bar", Color.rgb(226, 172, 138), Color.rgb(36, 28, 26),
        Color.rgb(22, 22, 26), Color.rgb(30, 30, 36), Color.rgb(239, 68, 68),
        pasta = "rodolpho",
        skins = listOf("Classic", "Rock", "Metal", "Street", "Beach Bar")),
    LutadorDef("ESPELHO", "Sombra do Guigo", Color.rgb(190, 170, 180), Color.rgb(30, 10, 45),
        Color.rgb(10, 8, 16), Color.rgb(20, 16, 32), Color.rgb(220, 38, 38)),
    LutadorDef("BONECO", "Boneco de Treino", Color.rgb(150, 150, 158), Color.rgb(90, 90, 98),
        Color.rgb(70, 70, 80), Color.rgb(55, 55, 64), Color.rgb(56, 189, 248), boneco = true)
)

class Projetil(var x: Float, var y: Float, val vx: Float, val dono: Int, val dano: Float)

class Lutador(val def: LutadorDef, var x: Float, val lado: Int, val skin: Int = 1) {
    var y = 0f                 // altura acima do chao (0 = no chao)
    var vx = 0f
    var vy = 0f
    var virado = if (lado == 0) 1 else -1
    var vida = 100f
    var energia = 30f
    var agachado = false
    var andando = 0            // -1, 0, 1
    var ataque = 0             // 0 nenhum, 1 soco, 2 chute, 3 especial, 4 taunt
    var ataqueT = 0f           // tempo restante do ataque
    var jaAcertou = false
    var hitstun = 0f
    var defendendo = false
    var vitorias = 0
    var caido = false
    var piscar = 0f

    fun ocupado(): Boolean = ataque > 0 || hitstun > 0f || caido
    fun noChao(): Boolean = y <= 0.5f
}

class JogoView(context: Context) : View(context) {

    // Resolucao virtual: tudo e desenhado em 960x540 e escalado pra tela.
    private val VW = 960f
    private val VH = 540f
    private val CHAO = 452f

    private val p = Paint(Paint.ANTI_ALIAS_FLAG)
    private var tela = Tela.MENU
    private var modo = Modo.ARCADE
    private var tempoGlobal = 0f
    private var ultimoMs = 0L
    private var rodando = false

    // Opcoes
    private var tempoRound = 60
    private var dificuldade = 1   // 0 facil, 1 normal, 2 dificil
    private var somLigado = true
    private var tom: ToneGenerator? = null

    // Menu / selecao
    private val opcoesMenu = listOf("ARCADE", "VERSUS", "TREINO", "OPÇÕES")
    private var selJogador = 0
    private var selCpu = 1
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
    private var vencedorRound: Lutador? = null
    private var tremor = 0f
    private val projeteis = mutableListOf<Projetil>()
    private val particulas = mutableListOf<FloatArray>() // x,y,vx,vy,vida,cor
    private var cpuT = 0f
    private var cpuAcao = 0
    private var raposaX = 200f

    // Entrada (botoes virtuais): nome -> apertado
    private val botoes = mutableMapOf<String, RectF>()
    private val apertados = mutableSetOf<String>()
    private val ponteiros = mutableMapOf<Int, String>()
    private var toqueMenu: Pair<Float, Float>? = null

    // Sprites por personagem/skin/pose, carregados sob demanda e em cache
    // (12 skins x 10 poses nao precisam ficar todas na memoria)
    private val sprites = mutableMapOf<String, Bitmap>()
    private val spritesFaltando = mutableSetOf<String>()
    private val filtroEspelho = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
        1.15f, 0f, 0f, 0f, -18f,
        0f, 0.5f, 0f, 0f, -24f,
        0f, 0f, 0.72f, 0f, -10f,
        0f, 0f, 0f, 1f, 0f)))
    private val filtroBoneco = ColorMatrixColorFilter(ColorMatrix().apply {
        setSaturation(0f)
        postConcat(ColorMatrix(floatArrayOf(
            0.85f, 0f, 0f, 0f, 18f,
            0f, 0.85f, 0f, 0f, 18f,
            0f, 0f, 0.9f, 0f, 26f,
            0f, 0f, 0f, 1f, 0f)))
    })

    init {
        isFocusable = true
        try {
            tom = ToneGenerator(AudioManager.STREAM_MUSIC, 55)
        } catch (e: Exception) {
            tom = null
        }
    }

    fun pausarLoop() { rodando = false }
    fun retomarLoop() {
        if (!rodando) {
            rodando = true
            ultimoMs = System.currentTimeMillis()
            post(loop)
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

    /** Sprite da pose na skin do lutador; carrega dos assets na 1a vez. */
    private fun obterSprite(def: LutadorDef, skin: Int, pose: String): Bitmap? {
        val skinOk = if (def.skins.isEmpty()) 1 else skin.coerceIn(1, def.skins.size)
        val chave = "${def.pasta}/skin$skinOk/$pose"
        sprites[chave]?.let { return it }
        if (chave in spritesFaltando) return null
        return try {
            context.assets.open("sprites/$chave.png").use { entrada ->
                BitmapFactory.decodeStream(entrada)
            }?.also { sprites[chave] = it }
                ?: run { spritesFaltando.add(chave); null }
        } catch (e: Exception) {
            // Sem sprite, cai pro desenho por codigo (reserva)
            spritesFaltando.add(chave)
            null
        }
    }

    // ---------------- logica ----------------

    private fun comecarPartida() {
        val defCpu = LUTADORES[selCpu]
        val skinCpu = if (defCpu.skins.isEmpty()) 1
            else Random.nextInt(defCpu.skins.size) + 1
        j1 = Lutador(LUTADORES[selJogador], 280f, 0, skinEscolhida[selJogador])
        j2 = Lutador(defCpu, 680f, 1, skinCpu)
        round = 1
        projeteis.clear(); particulas.clear()
        raposaX = j1.x - 70f
        comecarRound()
        tela = Tela.LUTA
        pausado = false
    }

    private fun comecarRound() {
        j1.x = 280f; j2.x = 680f
        for (l in listOf(j1, j2)) {
            l.y = 0f; l.vx = 0f; l.vy = 0f; l.vida = 100f
            l.ataque = 0; l.hitstun = 0f; l.caido = false; l.agachado = false
            l.energia = max(l.energia, 30f)
        }
        j1.virado = 1; j2.virado = -1
        timer = if (modo == Modo.TREINO) 999f else tempoRound.toFloat()
        projeteis.clear()
        vencedorRound = null
        fase = 0; faseT = 1.4f
        anuncio = if (modo == Modo.TREINO) "TREINO" else "ROUND $round"
    }

    private fun atualizar(dt: Float) {
        tempoGlobal += dt
        if (tremor > 0f) tremor = max(0f, tremor - dt * 30f)
        atualizarParticulas(dt)
        if (tela != Tela.LUTA || pausado) return

        faseT -= dt
        when (fase) {
            0 -> if (faseT <= 0f) { fase = 1; anuncio = "LUTEM!"; faseT = 0.6f; bip(ToneGenerator.TONE_PROP_BEEP, 120) }
            2 -> if (faseT <= 0f) {
                if (j1.vitorias >= 2 || j2.vitorias >= 2) {
                    fase = 3; faseT = 999f
                    anuncio = if (j1.vitorias >= 2) "VOCÊ VENCEU!" else "${j2.def.nome} VENCEU"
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
        // Raposinha segue no chao, ao lado das pernas do Guigo (so dele)
        if (j1.def.nome == "GUIGO") {
            val alvoRaposa = j1.x - j1.virado * 64f
            raposaX += (alvoRaposa - raposaX) * min(1f, dt * 6f)
        }

        if (modo == Modo.TREINO) {
            // Boneco se recupera pra treinar sem parar
            if (j2.vida < 100f) j2.vida = min(100f, j2.vida + dt * 4f)
            if (j1.vida < 100f) j1.vida = min(100f, j1.vida + dt * 4f)
        } else if (fase == 1 && (j1.vida <= 0f || j2.vida <= 0f)) {
            fimDoRound(tempoEsgotado = false)
        }
    }

    private fun fimDoRound(tempoEsgotado: Boolean) {
        if (fase != 1) return
        fase = 2; faseT = 2.2f
        val vencedor = when {
            j1.vida > j2.vida -> j1
            j2.vida > j1.vida -> j2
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
            j1.vy = 780f; j1.y = 1f
            bip(ToneGenerator.TONE_PROP_BEEP2, 60)
        }
    }

    private fun entradaCpu(dt: Float) {
        if (fase != 1) { j2.andando = 0; return }
        cpuT -= dt
        val dist = abs(j1.x - j2.x)
        val direcao = if (j1.x > j2.x) 1 else -1
        val reacao = when (dificuldade) { 0 -> 0.55f; 2 -> 0.22f; else -> 0.38f }
        if (cpuT <= 0f) {
            cpuT = reacao * (0.7f + Random.nextFloat() * 0.7f)
            cpuAcao = when {
                modo == Modo.TREINO -> listOf(0, 0, 0, 5, 6).random()
                dist > 320f -> listOf(1, 1, 1, 4, 3).random()
                dist > 130f -> listOf(1, 1, 2, 3, 4).random()
                else -> listOf(2, 2, 3, 5, 0, 6).random()
            }
            if (modo != Modo.TREINO && j2.energia >= 30f && dist > 260f && Random.nextFloat() < 0.5f) cpuAcao = 4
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
            6 -> if (j2.noChao()) { j2.vy = 740f; j2.y = 1f; j2.vx = direcao * 160f }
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
        if (tipo == 3 && l.energia < 30f) {
            // Sem energia: orbe fraquinho mesmo assim, pra nao travar o teste
            l.energia = 0f
        } else if (tipo == 3) {
            l.energia -= 30f
        }
        l.ataque = tipo
        l.jaAcertou = false
        l.ataqueT = when (tipo) { 1 -> 0.28f; 2 -> 0.42f; 3 -> 0.5f; else -> 1.1f }
        if (tipo == 3) {
            val dono = if (l === j1) 0 else 1
            projeteis.add(Projetil(l.x + l.virado * 46f, 118f + l.y, l.virado * 520f, dono, 12f))
            bip(ToneGenerator.TONE_CDMA_ALERT_CALL_GUARD, 140)
        } else if (tipo == 4) {
            l.energia = min(100f, l.energia + 12f)
            bip(ToneGenerator.TONE_PROP_BEEP2, 90)
        }
    }

    private fun fisica(l: Lutador, outro: Lutador, dt: Float) {
        if (l.hitstun > 0f) l.hitstun -= dt
        if (l.piscar > 0f) l.piscar -= dt
        if (l.ataque > 0) {
            l.ataqueT -= dt
            // Acerto corpo a corpo no meio da animacao
            if ((l.ataque == 1 || l.ataque == 2) && !l.jaAcertou) {
                val alcance = if (l.ataque == 1) 92f else 118f
                val alturaOk = abs(l.y - outro.y) < 90f
                val naFrente = (outro.x - l.x) * l.virado > 0
                if (naFrente && abs(outro.x - l.x) < alcance && alturaOk && l.ataqueT < (if (l.ataque == 1) 0.2f else 0.3f)) {
                    l.jaAcertou = true
                    aplicarDano(outro, l, if (l.ataque == 1) 5f else 8f)
                }
            }
            if (l.ataqueT <= 0f) l.ataque = 0
        }
        // Movimento horizontal
        val vel = 300f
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
            l.vy -= 2100f * dt
            if (l.y <= 0f) { l.y = 0f; l.vy = 0f }
        }
        l.energia = min(100f, l.energia + dt * 2.2f)
    }

    private fun aplicarDano(alvo: Lutador, atacante: Lutador, dano: Float) {
        if (alvo.caido) return
        val defendeu = alvo.defendendo && alvo.noChao()
        val danoFinal = if (defendeu) 1f else dano
        alvo.vida = max(0f, alvo.vida - danoFinal)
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
                    Color.rgb(168, 85, 247).toFloat()))
            }
            val alvo = if (pr.dono == 0) j2 else j1
            val atacante = if (pr.dono == 0) j1 else j2
            if (abs(pr.x - alvo.x) < 42f && abs(pr.y - (118f + alvo.y)) < 95f && !alvo.caido) {
                aplicarDano(alvo, atacante, pr.dano)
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
            Tela.MENU -> desenharMenu(canvas)
            Tela.SELECAO -> desenharSelecao(canvas)
            Tela.OPCOES -> desenharOpcoes(canvas)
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

    private fun desenharMenu(c: Canvas) {
        desenharGrade(c)
        texto(c, "GUIGO", 330f, 128f, 96f, Color.WHITE)
        texto(c, "FIGHTERS", 330f, 208f, 96f, Color.rgb(168, 85, 247))
        texto(c, "By DarknessMetal7", 330f, 242f, 22f, Color.rgb(216, 180, 254), negrito = false)
        // Opcoes em coluna (menu classico tipo KOF)
        for ((i, nome) in opcoesMenu.withIndex()) {
            val r = RectF(150f, 278f + i * 58f, 510f, 326f + i * 58f)
            botoes["menu$i"] = r
            caixa(c, r, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
            texto(c, nome, 330f, 313f + i * 58f, 34f, Color.WHITE)
        }
        // Guigo idle a direita + raposinha no canto
        desenharLutador(c, Lutador(LUTADORES[0], 730f, 0, skinEscolhida[0]), 730f, CHAO, -1, 1.25f, idleForcado = true)
        desenharRaposa(c, 648f, CHAO, -1)
        texto(c, "versão 0.3.0 - toque numa opção", 480f, 528f, 18f, Color.rgb(180, 160, 210), negrito = false)
    }

    private fun desenharSelecao(c: Canvas) {
        desenharGrade(c)
        texto(c, "ESCOLHA SEU LUTADOR", 480f, 52f, 42f, Color.WHITE)
        texto(c, when (modo) {
            Modo.ARCADE -> "Modo Arcade - vença 2 rounds"
            Modo.VERSUS -> "Modo Versus - contra a CPU"
            Modo.TREINO -> "Modo Treino - sem pressa, aprenda os golpes"
        }, 480f, 86f, 21f, Color.rgb(216, 180, 254), negrito = false)
        for ((i, def) in LUTADORES.withIndex()) {
            val x0 = 28f + i * 232f
            val larg = 216f
            val r = RectF(x0, 108f, x0 + larg, 438f)
            botoes["lutador$i"] = r
            val borda = if (i == selJogador) Color.rgb(250, 204, 21) else Color.rgb(139, 92, 246)
            caixa(c, r, Color.argb(210, 16, 8, 32), borda, 16f)
            val previa = Lutador(def, x0 + larg / 2, 0, skinEscolhida[i])
            desenharLutador(c, previa, x0 + larg / 2, 322f, 1, 0.8f, idleForcado = true)
            if (i == 0) desenharRaposa(c, x0 + 94f, 322f, 1)
            texto(c, def.nome, x0 + larg / 2, 352f, 27f, Color.WHITE)
            texto(c, def.titulo, x0 + larg / 2, 372f, 15f, Color.rgb(200, 180, 230), negrito = false)
            if (i == selJogador) texto(c, "VOCÊ", x0 + larg / 2, 134f, 20f, Color.rgb(250, 204, 21))
            if (i == selCpu && i != selJogador) texto(c, "CPU", x0 + larg / 2, 134f, 20f, Color.rgb(248, 113, 113))
            if (def.skins.isNotEmpty()) {
                val skin = skinEscolhida[i]
                texto(c, "$skin/${def.skins.size} · ${def.skins[skin - 1]}",
                    x0 + larg / 2, 394f, 15f, Color.rgb(250, 204, 21))
                if (i == selJogador) {
                    val rEsq = RectF(x0 + 6f, 400f, x0 + 52f, 434f)
                    val rDir = RectF(x0 + larg - 52f, 400f, x0 + larg - 6f, 434f)
                    botoes["skinEsq"] = rEsq
                    botoes["skinDir"] = rDir
                    caixa(c, rEsq, Color.argb(220, 109, 40, 217), Color.rgb(250, 204, 21), 10f)
                    caixa(c, rDir, Color.argb(220, 109, 40, 217), Color.rgb(250, 204, 21), 10f)
                    texto(c, "◀", rEsq.centerX(), rEsq.centerY() + 9f, 26f, Color.WHITE)
                    texto(c, "▶", rDir.centerX(), rDir.centerY() + 9f, 26f, Color.WHITE)
                }
            }
        }
        val rLutar = RectF(330f, 452f, 630f, 512f)
        botoes["lutar"] = rLutar
        caixa(c, rLutar, Color.rgb(109, 40, 217), Color.rgb(250, 204, 21), 16f)
        texto(c, "LUTAR!", 480f, 494f, 40f, Color.WHITE)
        val rVoltar = RectF(24f, 452f, 170f, 512f)
        botoes["voltar"] = rVoltar
        caixa(c, rVoltar, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
        texto(c, "VOLTAR", 97f, 492f, 26f, Color.WHITE)
        texto(c, "Toque nas setas pra trocar a skin", 800f, 492f, 18f,
            Color.rgb(200, 180, 230), negrito = false)
    }

    private fun desenharOpcoes(c: Canvas) {
        desenharGrade(c)
        texto(c, "OPÇÕES", 480f, 84f, 54f, Color.WHITE)
        val linhas = listOf(
            "Tempo do round" to if (tempoRound >= 99) "99" else tempoRound.toString(),
            "Dificuldade da CPU" to listOf("Fácil", "Normal", "Difícil")[dificuldade],
            "Som" to if (somLigado) "Ligado" else "Desligado"
        )
        for ((i, linha) in linhas.withIndex()) {
            val y = 170f + i * 84f
            texto(c, linha.first, 250f, y + 12f, 30f, Color.WHITE, Paint.Align.LEFT)
            val r = RectF(600f, y - 28f, 800f, y + 28f)
            botoes["opcao$i"] = r
            caixa(c, r, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
            texto(c, linha.second, 700f, y + 12f, 30f, Color.rgb(250, 204, 21))
        }
        texto(c, "Toque num valor pra trocar", 480f, 452f, 20f, Color.rgb(200, 180, 230), negrito = false)
        val rVoltar = RectF(380f, 466f, 580f, 522f)
        botoes["voltar"] = rVoltar
        caixa(c, rVoltar, Color.argb(200, 20, 10, 38), Color.rgb(139, 92, 246))
        texto(c, "VOLTAR", 480f, 504f, 28f, Color.WHITE)
    }

    private fun desenharLuta(c: Canvas) {
        desenharGrade(c)
        // Sombras
        for (l in listOf(j1, j2)) {
            p.color = Color.argb(110, 0, 0, 0)
            val larg = 52f - min(26f, l.y * 0.08f)
            c.drawOval(RectF(l.x - larg, CHAO - 8f, l.x + larg, CHAO + 10f), p)
        }
        if (j1.def.nome == "GUIGO") desenharRaposa(c, raposaX, CHAO, j1.virado)
        desenharLutador(c, j2, j2.x, CHAO - j2.y, j2.virado, 1f)
        desenharLutador(c, j1, j1.x, CHAO - j1.y, j1.virado, 1f)
        // Projeteis (orbe das trevas)
        for (pr in projeteis) {
            val cy = CHAO - pr.y
            p.color = Color.argb(90, 168, 85, 247)
            c.drawCircle(pr.x, cy, 30f, p)
            p.color = Color.rgb(88, 28, 135)
            c.drawCircle(pr.x, cy, 19f, p)
            p.color = Color.rgb(216, 180, 254)
            c.drawCircle(pr.x - 5f, cy - 5f, 7f, p)
        }
        // Particulas
        for (pt in particulas) {
            p.color = pt[5].toInt()
            c.drawCircle(pt[0], pt[1], 4f, p)
        }
        desenharHud(c)
        desenharControles(c)
        if (anuncio.isNotEmpty()) {
            val tam = if (anuncio.length > 10) 54f else 84f
            texto(c, anuncio, 480f, 250f, tam, Color.rgb(250, 204, 21))
        }
        if (fase == 3) {
            val r = RectF(300f, 320f, 660f, 384f)
            botoes["denovo"] = r
            caixa(c, r, Color.rgb(109, 40, 217), Color.rgb(250, 204, 21), 16f)
            texto(c, "LUTAR DE NOVO", 480f, 363f, 34f, Color.WHITE)
            val r2 = RectF(340f, 398f, 620f, 452f)
            botoes["menu"] = r2
            caixa(c, r2, Color.argb(210, 20, 10, 38), Color.rgb(139, 92, 246))
            texto(c, "MENU", 480f, 435f, 30f, Color.WHITE)
        }
        if (pausado) {
            p.color = Color.argb(170, 0, 0, 0)
            c.drawRect(0f, 0f, VW, VH, p)
            texto(c, "PAUSADO", 480f, 190f, 60f, Color.WHITE)
            val itens = listOf("continuar" to "CONTINUAR", "reiniciar" to "REINICIAR LUTA", "sair" to "SAIR PRO MENU")
            for ((i, item) in itens.withIndex()) {
                val r = RectF(320f, 230f + i * 72f, 640f, 292f + i * 72f)
                botoes[item.first] = r
                caixa(c, r, Color.argb(220, 20, 10, 38), Color.rgb(139, 92, 246))
                texto(c, item.second, 480f, 272f + i * 72f, 30f, Color.WHITE)
            }
        }
    }

    private fun desenharHud(c: Canvas) {
        // Barras de vida estilo KOF (inclinadas, frente a frente)
        barraVida(c, j1, esquerda = true)
        barraVida(c, j2, esquerda = false)
        // Timer no meio
        caixa(c, RectF(442f, 14f, 518f, 74f), Color.argb(220, 10, 5, 24), Color.rgb(250, 204, 21), 10f)
        texto(c, if (modo == Modo.TREINO) "∞" else max(0, timer.toInt() + 1).toString(),
            480f, 60f, 40f, Color.WHITE)
        texto(c, j1.def.nome, 36f, 96f, 24f, Color.WHITE, Paint.Align.LEFT)
        texto(c, j2.def.nome, 924f, 96f, 24f, Color.WHITE, Paint.Align.RIGHT)
        // Vitorias (bolinhas)
        for (i in 0 until 2) {
            p.color = if (j1.vitorias > i) Color.rgb(250, 204, 21) else Color.argb(120, 255, 255, 255)
            c.drawCircle(150f + i * 26f, 88f, 9f, p)
            p.color = if (j2.vitorias > i) Color.rgb(250, 204, 21) else Color.argb(120, 255, 255, 255)
            c.drawCircle(810f - i * 26f, 88f, 9f, p)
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
        val frac = (l.vida / 100f).coerceIn(0f, 1f)
        c.save(); c.clipPath(caminho)
        p.color = when {
            frac > 0.5f -> Color.rgb(74, 222, 128)
            frac > 0.25f -> Color.rgb(250, 204, 21)
            else -> Color.rgb(239, 68, 68)
        }
        if (esquerda) c.drawRect(x0, 22f, x0 + larg * frac, 52f, p)
        else c.drawRect(x0 + larg * (1f - frac), 22f, x0 + larg, 52f, p)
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

    private fun desenharControles(c: Canvas) {
        // Direcional a esquerda
        botao(c, "esq", RectF(24f, 356f, 104f, 436f), "◀")
        botao(c, "dir", RectF(116f, 356f, 196f, 436f), "▶")
        botao(c, "baixo", RectF(70f, 440f, 150f, 492f), "▼")
        botao(c, "cima", RectF(70f, 282f, 150f, 342f), "▲")
        // Acoes a direita: soco, chute, especial, taunt
        botao(c, "soco", RectF(768f, 392f, 850f, 474f), "SOCO")
        botao(c, "chute", RectF(858f, 392f, 940f, 474f), "CHUTE")
        botao(c, "especial", RectF(858f, 302f, 940f, 384f),
            if (j1.def.nome == "RODOLPHO") "FORÇA" else "TREVA")
        botao(c, "taunt", RectF(768f, 302f, 850f, 384f), "TAUNT")
    }

    private fun botao(c: Canvas, nome: String, r: RectF, rotulo: String) {
        botoes[nome] = r
        val ativo = apertados.contains(nome)
        caixa(c, r, if (ativo) Color.argb(220, 109, 40, 217) else Color.argb(150, 20, 10, 38),
            Color.rgb(168, 85, 247), 18f)
        texto(c, rotulo, r.centerX(), r.centerY() + 10f, if (rotulo.length > 2) 22f else 34f, Color.WHITE)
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
        l.ataque == 3 -> "especial"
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
     * espelhando quando virado pra esquerda. Espelho usa os sprites do
     * Guigo com tinta escura/vermelha; Boneco, dessaturado. Retorna false
     * se o sprite nao carregou (ai usa o desenho por codigo de reserva).
     */
    private fun desenharSprite(c: Canvas, l: Lutador, x: Float, baseY: Float,
                               virado: Int, s: Float, idleForcado: Boolean): Boolean {
        val pose = poseDoLutador(l, idleForcado)
        val bmp = obterSprite(l.def, l.skin, pose) ?: return false
        val t = tempoGlobal
        var altura = 238f * s * fatorPose(pose)
        var bob = 0f
        when (pose) {
            "idle", "vitoria" -> altura *= 1f + sin(t * 3f + x * 0.01f) * 0.008f
            "andar" -> bob = -abs(sin(t * 14f)) * 5f * s
        }
        val largura = altura * bmp.width / bmp.height
        val piscando = l.piscar > 0f && (tempoGlobal * 20f).toInt() % 2 == 0
        p.colorFilter = when {
            piscando -> ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 0f, 255f,
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 1f, 0f)))
            l.def.nome == "ESPELHO" -> filtroEspelho
            l.def.boneco -> filtroBoneco
            else -> null
        }
        p.isFilterBitmap = true
        c.save()
        c.translate(x, baseY + bob)
        c.scale(virado.toFloat(), 1f)
        if (l.caido && !idleForcado) {
            // Caido: sprite de hit deitado no chao
            c.rotate(-78f)
            c.drawBitmap(bmp, null,
                RectF(-largura * 0.32f, -altura, largura * 0.68f, 0f), p)
        } else {
            if (pose == "andar") c.rotate(sin(t * 14f) * 1.6f)
            c.drawBitmap(bmp, null,
                RectF(-largura / 2f, -altura, largura / 2f, 0f), p)
        }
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
        if (!def.boneco) {
            texto(c, "DM", ombroX + 2f * s * f, ombroY + 26f * s, 15f * s, def.aura)
        } else {
            texto(c, "★", ombroX, ombroY + 28f * s, 20f * s, Color.rgb(250, 204, 21))
        }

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
        p.color = if (def.nome == "ESPELHO") Color.rgb(239, 68, 68) else Color.rgb(20, 16, 28)
        c.drawCircle(cabecaX + 9f * s * f, cabecaY - 2f * s, 3.2f * s, p)
        // Sobrancelha
        linha(c, cabecaX + 2f * s * f, cabecaY - 10f * s, cabecaX + 15f * s * f, cabecaY - 8f * s, 3.5f * s, Color.rgb(24, 18, 30))
        if (!def.boneco) {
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
        if (def.boneco) {
            p.color = def.cabelo
            c.drawArc(RectF(cabecaX - 19f * s, cabecaY - 22f * s, cabecaX + 19f * s, cabecaY + 10f * s),
                180f, 180f, true, p)
            return
        }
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

    /** Raposinha das trevas: esguia, preta, aneis azuis brilhantes, no chao. */
    private fun desenharRaposa(c: Canvas, x: Float, chaoY: Float, virado: Int) {
        val f = virado.toFloat()
        val t = tempoGlobal
        val bob = sin(t * 5f) * 2f
        val corpoY = chaoY - 34f + bob
        // Sombra
        p.color = Color.argb(100, 0, 0, 0)
        c.drawOval(RectF(x - 40f, chaoY - 6f, x + 40f, chaoY + 8f), p)
        // Rabo grande atras, com anel azul
        val rabo = Path()
        rabo.moveTo(x - 30f * f, corpoY)
        rabo.quadTo(x - 78f * f, corpoY - 34f + sin(t * 3f) * 6f, x - 86f * f, corpoY + 14f)
        rabo.quadTo(x - 52f * f, corpoY + 22f, x - 28f * f, corpoY + 12f)
        rabo.close()
        p.color = Color.rgb(16, 14, 24); c.drawPath(rabo, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 5f; p.color = Color.rgb(56, 189, 248)
        c.drawCircle(x - 72f * f, corpoY - 2f, 12f, p)
        p.style = Paint.Style.FILL
        // Pernas finas
        linha(c, x - 22f * f, corpoY + 8f, x - 24f * f, chaoY - 2f, 8f, Color.rgb(16, 14, 24))
        linha(c, x + 22f * f, corpoY + 8f, x + 24f * f, chaoY - 2f, 8f, Color.rgb(16, 14, 24))
        // Corpo esguio
        p.color = Color.rgb(20, 18, 30)
        c.drawOval(RectF(x - 38f, corpoY - 18f, x + 38f, corpoY + 16f), p)
        // Anel azul no corpo
        p.style = Paint.Style.STROKE; p.strokeWidth = 4.5f; p.color = Color.rgb(56, 189, 248)
        c.drawCircle(x - 6f * f, corpoY - 1f, 13f, p)
        p.style = Paint.Style.FILL
        // Cabeca + orelhas pontudas com aneis
        val cabX = x + 42f * f
        val cabY = corpoY - 22f
        for (ladoOrelha in listOf(-1f, 1f)) {
            val orelha = Path()
            orelha.moveTo(cabX + ladoOrelha * 12f, cabY - 10f)
            orelha.lineTo(cabX + ladoOrelha * 20f, cabY - 44f)
            orelha.lineTo(cabX + ladoOrelha * 2f, cabY - 18f)
            orelha.close()
            p.color = Color.rgb(16, 14, 24); c.drawPath(orelha, p)
            p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f; p.color = Color.rgb(56, 189, 248)
            c.drawCircle(cabX + ladoOrelha * 13f, cabY - 30f, 6f, p)
            p.style = Paint.Style.FILL
        }
        p.color = Color.rgb(20, 18, 30)
        c.drawCircle(cabX, cabY, 19f, p)
        // Focinho
        val focinho = Path()
        focinho.moveTo(cabX + 8f * f, cabY - 4f)
        focinho.lineTo(cabX + 30f * f, cabY + 6f)
        focinho.lineTo(cabX + 6f * f, cabY + 12f)
        focinho.close()
        c.drawPath(focinho, p)
        // Olho vermelho brilhante + anel na testa
        p.color = Color.rgb(239, 68, 68)
        c.drawCircle(cabX + 9f * f, cabY - 3f, 4f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f; p.color = Color.rgb(56, 189, 248)
        c.drawCircle(cabX - 2f * f, cabY - 12f, 7f, p)
        p.style = Paint.Style.FILL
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
                val nome = botoes.entries.firstOrNull {
                    it.key.startsWith("skin") && it.value.contains(vx, vy)
                }?.key ?: botoes.entries.firstOrNull { it.value.contains(vx, vy) }?.key
                if (nome != null) {
                    ponteiros[event.getPointerId(idx)] = nome
                    apertar(nome)
                }
            }
            MotionEvent.ACTION_MOVE -> {
                for (i in 0 until event.pointerCount) {
                    val id = event.getPointerId(i)
                    val atual = ponteiros[id] ?: continue
                    if (atual in listOf("esq", "dir", "baixo", "cima")) {
                        val (vx, vy) = converter(event.getX(i), event.getY(i))
                        val nome = botoes.entries.firstOrNull {
                            it.key in listOf("esq", "dir", "baixo", "cima") && it.value.contains(vx, vy)
                        }?.key
                        if (nome != null && nome != atual) {
                            apertados.remove(atual)
                            ponteiros[id] = nome
                            apertados.add(nome)
                        }
                    }
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_POINTER_UP, MotionEvent.ACTION_CANCEL -> {
                val idx = event.actionIndex
                val nome = ponteiros.remove(event.getPointerId(idx))
                if (nome != null) apertados.remove(nome)
                if (event.actionMasked == MotionEvent.ACTION_CANCEL) {
                    ponteiros.clear(); apertados.clear()
                }
            }
        }
        return true
    }

    private fun apertar(nome: String) {
        when (tela) {
            Tela.MENU -> {
                if (nome.startsWith("menu")) {
                    bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    when (nome) {
                        "menu0" -> { modo = Modo.ARCADE; selCpu = 1; tela = Tela.SELECAO }
                        "menu1" -> { modo = Modo.VERSUS; tela = Tela.SELECAO }
                        "menu2" -> { modo = Modo.TREINO; selCpu = 3; tela = Tela.SELECAO }
                        "menu3" -> tela = Tela.OPCOES
                    }
                }
            }
            Tela.SELECAO -> {
                when {
                    nome == "skinEsq" || nome == "skinDir" -> {
                        val def = LUTADORES[selJogador]
                        if (def.skins.isNotEmpty()) {
                            val delta = if (nome == "skinDir") 1 else -1
                            skinEscolhida[selJogador] =
                                (skinEscolhida[selJogador] - 1 + delta + def.skins.size) %
                                    def.skins.size + 1
                            bip(ToneGenerator.TONE_PROP_BEEP, 70)
                        }
                    }
                    nome.startsWith("lutador") -> {
                        selJogador = nome.removePrefix("lutador").toInt()
                        if (selCpu == selJogador) selCpu = (selJogador + 1) % LUTADORES.size
                        if (modo == Modo.TREINO) selCpu = 3
                        bip(ToneGenerator.TONE_PROP_BEEP, 80)
                    }
                    nome == "lutar" -> { bip(ToneGenerator.TONE_PROP_ACK, 150); comecarPartida() }
                    nome == "voltar" -> tela = Tela.MENU
                }
            }
            Tela.OPCOES -> {
                when (nome) {
                    "opcao0" -> tempoRound = when (tempoRound) { 30 -> 60; 60 -> 99; else -> 30 }
                    "opcao1" -> dificuldade = (dificuldade + 1) % 3
                    "opcao2" -> somLigado = !somLigado
                    "voltar" -> tela = Tela.MENU
                }
                bip(ToneGenerator.TONE_PROP_BEEP, 70)
            }
            Tela.LUTA -> {
                if (pausado) {
                    when (nome) {
                        "continuar" -> pausado = false
                        "reiniciar" -> { pausado = false; comecarPartida() }
                        "sair" -> { pausado = false; tela = Tela.MENU }
                    }
                    return
                }
                when (nome) {
                    "pausa" -> pausado = true
                    "denovo" -> comecarPartida()
                    "menu" -> tela = Tela.MENU
                    "soco" -> atacar(j1, 1)
                    "chute" -> atacar(j1, 2)
                    "especial" -> atacar(j1, 3)
                    "taunt" -> atacar(j1, 4)
                    else -> apertados.add(nome)
                }
            }
        }
    }
}
