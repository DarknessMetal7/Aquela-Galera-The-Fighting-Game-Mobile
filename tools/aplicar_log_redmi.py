#!/usr/bin/env python3
"""Log persistente + abertura blindada (Redmi nao abre, 2026-12-20).
Edicoes cirurgicas com contagem exata; falha sem gravar se algo divergir."""
import pathlib, sys
P = pathlib.Path.home()/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
s = P.read_text(encoding="utf-8")
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        print(f"FALHA contagem {c}!={n}: {old[:90]!r}"); sys.exit(1)
    s = s.replace(old, new)

# ---------- imports ----------
rep("import android.app.Activity\n",
    "import android.app.Activity\nimport android.app.Application\n")
rep("import android.os.Bundle\n",
    "import android.os.Bundle\nimport android.util.Log\n")
# PrintWriter ja existia na base e Locale pode ja existir:
# so inserir o que ainda falta, pra nao duplicar import.
_faltam = [i for i in ("java.io.PrintWriter", "java.io.StringWriter",
    "java.text.SimpleDateFormat", "java.util.Date", "java.util.Locale")
    if f"import {i}\n" not in s]
rep("import java.io.FileOutputStream\n",
    "import java.io.FileOutputStream\n"
    + "".join(f"import {i}\n" for i in _faltam))

# ---------- LogJogo + AppJogo + TelaErroView (antes da MainActivity) ----------
LOG = r'''
/**
 * LOG DO JOGO (2026-12-20, pedido do Guigo depois de o jogo
 * nao abrir no Redmi dele): registro persistente pra Darkness
 * analisar erros e funcionalidades depois. Grava em
 * Android/data/<pacote>/files/logs/aquela-galera.log (visivel
 * no gerenciador de arquivos, da pra mandar o arquivo) e um
 * espelho interno em files/logs/ (sobrevive se o externo
 * falhar). Teto de 512 KiB com rotacao pra .log.1, escrita
 * sincronizada e NUNCA lanca: log quebrado nao pode fechar
 * o jogo. Sem dado pessoal: nada de IP, nome de aparelho
 * Bluetooth nem texto digitado -- so eventos do jogo,
 * modelo/Android/memoria e pilha de erro.
 */
object LogJogo {
    private const val TETO_BYTES = 512L * 1024L
    private val trava = Any()
    @Volatile private var arquivoExterno: File? = null
    @Volatile private var arquivoInterno: File? = null
    @Volatile private var sessao = "sem-sessao"
    @Volatile private var iniciado = false

    fun iniciar(context: Context, versao: String) {
        synchronized(trava) {
            if (iniciado) return
            iniciado = true
            sessao = SimpleDateFormat("yyyyMMdd-HHmmss",
                Locale.US).format(Date())
            arquivoExterno = try {
                context.getExternalFilesDir(null)?.let {
                    File(File(it, "logs"),
                        "aquela-galera.log") }
            } catch (t: Throwable) { null }
            arquivoInterno = try {
                File(File(context.filesDir, "logs"),
                    "aquela-galera.log")
            } catch (t: Throwable) { null }
            val rt = Runtime.getRuntime()
            registrar("INFO", "app_iniciou",
                "versao=$versao aparelho=" +
                "${Build.MANUFACTURER} ${Build.MODEL} " +
                "android=${Build.VERSION.RELEASE} " +
                "sdk=${Build.VERSION.SDK_INT} " +
                "heapMaxMiB=${rt.maxMemory() / 1048576} " +
                "log=${caminho()}")
        }
    }

    fun caminho(): String =
        (arquivoExterno ?: arquivoInterno)?.absolutePath
            ?: "logs/aquela-galera.log"

    fun registrar(nivel: String, evento: String,
            detalhe: String = "") {
        try {
            val agora = SimpleDateFormat(
                "yyyy-MM-dd HH:mm:ss.SSS",
                Locale.US).format(Date())
            val limpo = detalhe.replace('\n', ' ')
                .replace('\r', ' ').take(600)
            val linha = "$agora | $sessao | $nivel | " +
                "$evento | $limpo | " +
                Thread.currentThread().name + "\n"
            synchronized(trava) {
                gravar(arquivoExterno, linha)
                gravar(arquivoInterno, linha)
            }
            Log.i("AquelaGalera", "$evento $limpo")
        } catch (t: Throwable) { /* log nunca fecha o jogo */ }
    }

    fun erro(evento: String, e: Throwable,
            detalhe: String = "") {
        try {
            val sw = StringWriter()
            e.printStackTrace(PrintWriter(sw))
            registrar("ERRO", evento,
                (if (detalhe.isEmpty()) "" else "$detalhe ") +
                e.javaClass.name + ": " +
                (e.message ?: ""))
            // Pilha em linhas proprias, teto pra nao
            // estourar o arquivo com um erro so
            val pilha = sw.toString().take(12000)
            synchronized(trava) {
                val bloco = pilha.lines().joinToString("") {
                    "    | $it\n" }
                gravar(arquivoExterno, bloco)
                gravar(arquivoInterno, bloco)
            }
        } catch (t: Throwable) { }
    }

    private fun gravar(arquivo: File?, texto: String) {
        if (arquivo == null) return
        try {
            arquivo.parentFile?.mkdirs()
            if (arquivo.exists() &&
                    arquivo.length() > TETO_BYTES) {
                val velho = File(arquivo.parentFile,
                    arquivo.name + ".1")
                try { velho.delete() } catch (t: Throwable) { }
                try { arquivo.renameTo(velho) }
                catch (t: Throwable) { }
            }
            FileOutputStream(arquivo, true).use {
                it.write(texto.toByteArray(Charsets.UTF_8))
                it.flush()
            }
        } catch (t: Throwable) { }
    }
}

/** Application minima: instala o log e o capturador de
 *  crash ANTES da MainActivity, entao ate erro na abertura
 *  (o caso do Redmi) fica gravado com a pilha inteira.
 *  Depois de gravar, devolve pro tratador do Android. */
class AppJogo : Application() {
    override fun onCreate() {
        super.onCreate()
        try {
            LogJogo.iniciar(this, "mobile")
            val anterior = Thread
                .getDefaultUncaughtExceptionHandler()
            Thread.setDefaultUncaughtExceptionHandler {
                    thread, erro ->
                LogJogo.erro("crash_nao_tratado", erro,
                    "thread=${thread.name}")
                if (anterior != null)
                    anterior.uncaughtException(thread, erro)
                else {
                    android.os.Process.killProcess(
                        android.os.Process.myPid())
                    kotlin.system.exitProcess(10)
                }
            }
        } catch (t: Throwable) { /* abrir > logar */ }
    }
}

/** Tela de reserva: se a construcao do jogo falhar, o app
 *  ABRE mostrando o erro e onde esta o log, em vez de
 *  fechar sozinho sem dizer nada (Redmi, 2026-12-20). */
class TelaErroView(context: Context,
        private val erro: Throwable) : View(context) {
    private val tinta = Paint(Paint.ANTI_ALIAS_FLAG)
    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        try {
            canvas.drawColor(Color.rgb(11, 6, 20))
            tinta.color = Color.rgb(216, 180, 254)
            tinta.textAlign = Paint.Align.CENTER
            tinta.typeface = Typeface.DEFAULT_BOLD
            val cx = width / 2f
            var y = height * 0.22f
            tinta.textSize = 44f
            canvas.drawText("AQUELA GALERA", cx, y, tinta)
            y += 64f; tinta.textSize = 30f
            tinta.color = Color.WHITE
            canvas.drawText(
                "O jogo nao abriu desta vez.", cx, y, tinta)
            y += 44f; tinta.textSize = 22f
            tinta.color = Color.rgb(250, 204, 21)
            val msg = (erro.javaClass.simpleName + ": " +
                (erro.message ?: "")).take(90)
            canvas.drawText(msg, cx, y, tinta)
            y += 56f; tinta.textSize = 22f
            tinta.color = Color.WHITE
            canvas.drawText(
                "O erro ficou gravado no log:", cx, y, tinta)
            y += 36f; tinta.textSize = 18f
            tinta.color = Color.rgb(180, 160, 210)
            val caminho = LogJogo.caminho()
            var resto = caminho
            while (resto.isNotEmpty()) {
                canvas.drawText(resto.take(58), cx, y, tinta)
                resto = resto.drop(58); y += 28f
            }
            y += 28f; tinta.textSize = 22f
            tinta.color = Color.WHITE
            canvas.drawText(
                "Manda esse arquivo pro Darkness analisar.",
                cx, y, tinta)
            y += 40f
            canvas.drawText(
                "Fecha e abre de novo; se repetir,",
                cx, y, tinta)
            y += 34f
            canvas.drawText(
                "desinstala o antigo e instala o novo.",
                cx, y, tinta)
        } catch (t: Throwable) { }
    }
}

'''
rep("class MainActivity : Activity() {\n",
    LOG + "class MainActivity : Activity() {\n")

# ---------- MainActivity: abertura blindada + log ----------
rep("""class MainActivity : Activity() {
    private lateinit var jogo: JogoView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        aplicarTelaCheia()
        jogo = JogoView(this)
        setContentView(jogo)""",
"""class MainActivity : Activity() {
    // Anulavel (2026-12-20): se a construcao do JogoView
    // falhar, a Activity abre a TelaErroView e nenhum
    // callback do ciclo de vida quebra por cima do erro
    // original (antes lateinit + onDestroy mascarava).
    private var jogo: JogoView? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val inicioMs = SystemClock.uptimeMillis()
        LogJogo.registrar("INFO", "activity_criando",
            "salvo=${savedInstanceState != null}")
        try { aplicarTelaCheia() }
        catch (t: Throwable) {
            LogJogo.erro("tela_cheia_falhou", t) }
        try {
            jogo = JogoView(this)
            LogJogo.registrar("INFO", "jogo_view_criada",
                "ms=${SystemClock.uptimeMillis() - inicioMs}")
            setContentView(jogo)
            LogJogo.registrar("INFO", "activity_abriu",
                "ms=${SystemClock.uptimeMillis() - inicioMs}")
        } catch (t: Throwable) {
            // O caso do Redmi: em vez de fechar sozinho,
            // abre mostrando o erro + caminho do log
            LogJogo.erro("abertura_falhou", t)
            jogo = null
            try { setContentView(TelaErroView(this, t)) }
            catch (t2: Throwable) {
                LogJogo.erro("tela_erro_falhou", t2) }
        }""")
rep("if (!jogo.voltarAndroid()) finish()",
    "if (jogo?.voltarAndroid() != true) finish()")
rep("if (!jogo.voltarAndroid()) super.onBackPressed()",
    "if (jogo?.voltarAndroid() != true) super.onBackPressed()")
rep("""        if (jogo.teclaFisica(event.keyCode,
                event.action == KeyEvent.ACTION_DOWN,
                event.repeatCount)) return true""",
"""        if (jogo?.teclaFisica(event.keyCode,
                event.action == KeyEvent.ACTION_DOWN,
                event.repeatCount) == true) return true""")
rep("            jogo.eixoAnalogico(", "            jogo?.eixoAnalogico(")
# aplicarTelaCheia nunca derruba (chamada no foco/resume)
rep("""    private fun aplicarTelaCheia() {
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)""",
"""    private fun aplicarTelaCheia() {
      try {
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)""")
rep("""                    View.SYSTEM_UI_FLAG_LAYOUT_STABLE
        }
    }""",
"""                    View.SYSTEM_UI_FLAG_LAYOUT_STABLE
        }
      } catch (t: Throwable) {
        LogJogo.erro("tela_cheia_falhou", t) }
    }""")
rep("""    override fun onPause() {
        super.onPause()
        jogo.pausarLoop()
    }""",
"""    override fun onPause() {
        super.onPause()
        LogJogo.registrar("INFO", "activity_pausou")
        try { jogo?.pausarLoop() }
        catch (t: Throwable) {
            LogJogo.erro("pausar_falhou", t) }
    }""")
rep("""    override fun onResume() {
        super.onResume()
        aplicarTelaCheia()
        jogo.retomarLoop()
    }""",
"""    override fun onResume() {
        super.onResume()
        LogJogo.registrar("INFO", "activity_retomou")
        aplicarTelaCheia()
        try { jogo?.retomarLoop() }
        catch (t: Throwable) {
            LogJogo.erro("retomar_falhou", t) }
    }""")
rep("        jogo.encerrarRecursos()",
    """        LogJogo.registrar("INFO", "activity_destruindo")
        try { jogo?.encerrarRecursos() }
        catch (t: Throwable) {
            LogJogo.erro("encerrar_falhou", t) }""")
rep("        jogo.liberarMemoria(level)",
    """        LogJogo.registrar("AVISO", "memoria_apertada",
            "nivel=$level")
        try { jogo?.liberarMemoria(level) }
        catch (t: Throwable) {
            LogJogo.erro("liberar_memoria_falhou", t) }""")
for a, b in [
    ("jogo.pvpPermissaoResultado(true)",
     "jogo?.pvpPermissaoResultado(true)"),
    ("jogo.pvpPermissaoBluetoothResultado(true)",
     "jogo?.pvpPermissaoBluetoothResultado(true)"),
    ("jogo.pvpBluetoothLigadoResultado(false)",
     "jogo?.pvpBluetoothLigadoResultado(false)"),
    ("jogo.pvpBluetoothVisivelResultado(false)",
     "jogo?.pvpBluetoothVisivelResultado(false)"),
    ("779 -> jogo.pvpBluetoothLigadoResultado(",
     "779 -> jogo?.pvpBluetoothLigadoResultado("),
    ("780 -> jogo.pvpBluetoothVisivelResultado(resultCode > 0)",
     "780 -> jogo?.pvpBluetoothVisivelResultado(resultCode > 0)"),
    ("jogo.pvpPermissaoResultado(grantResults.isNotEmpty() &&",
     "jogo?.pvpPermissaoResultado(grantResults.isNotEmpty() &&"),
    ("jogo.pvpPermissaoBluetoothResultado(",
     "jogo?.pvpPermissaoBluetoothResultado("),
]:
    rep(a, b)

# ---------- JogoView: init blindado, log de uso e erros ----------
rep("""    init {
        isFocusable = true""",
"""    init {
        LogJogo.registrar("INFO", "jogo_view_iniciando",
            "versao=$VERSAO_JOGO lutadores=${LUTADORES.size}")
        isFocusable = true""")
rep("""        carregarOpcoes()
        carregarRecordes()
        try {
            tom = ToneGenerator(AudioManager.STREAM_MUSIC, 55)
        } catch (e: Throwable) { // 0.28.1
            tom = null
        }
    }""",
"""        // Cada etapa isolada (2026-12-20): save/opcao/recordes
        // com problema nao derruba a abertura inteira, e o
        // ToneGenerator so nasce no primeiro bip (audio nao
        // pode travar/fechar a abertura no Redmi).
        try { carregarOpcoes() }
        catch (t: Throwable) {
            LogJogo.erro("carregar_opcoes_falhou", t) }
        try { carregarRecordes() }
        catch (t: Throwable) {
            LogJogo.erro("carregar_recordes_falhou", t) }
        LogJogo.registrar("INFO", "jogo_view_pronta",
            "zeradas=$arcadeZeradas slot=${slotAtivo + 1} " +
            "sombraLiberado=${arcadeZeradas > 0}")
    }""")
# bip preguiçoso
rep("""    private fun bip(tipo: Int, ms: Int) {
        if (!somLigado) return
        try { tom?.startTone(tipo, ms) } catch (e: Exception) { }
    }""",
"""    private fun bip(tipo: Int, ms: Int) {
        if (!somLigado) return
        try {
            if (tom == null)
                tom = ToneGenerator(
                    AudioManager.STREAM_MUSIC, 55)
            tom?.startTone(tipo, ms)
        } catch (t: Throwable) {
            LogJogo.erro("bip_falhou", t); tom = null }
    }""")
# carregarOpcoes/recordes: Throwable, nao so Exception
rep("        } catch (e: Exception) { }\n        // 0.59.0/0.83.0",
    "        } catch (e: Throwable) {\n            LogJogo.erro(\"opcoes_falhou\", e) }\n        // 0.59.0/0.83.0")
rep("        } catch (e: Exception) { false }\n    }\n\n    private fun salvarOpcoes()",
    "        } catch (e: Throwable) { false }\n    }\n\n    private fun salvarOpcoes()")
rep("        } catch (e: Exception) { recordes.clear() }",
    "        } catch (e: Throwable) {\n            LogJogo.erro(\"recordes_falhou\", e)\n            recordes.clear() }")
# loop: primeiro quadro + retomar/pausar logados e blindados
rep("""    fun retomarLoop() {
        if (!rodando) {
            rodando = true
            ultimoMs = 0L
            acumulador = 0f
            Choreographer.getInstance().postFrameCallback(loop)
            iniciarMusica()
        }
    }""",
"""    private var primeiroQuadroLogado = false
    fun retomarLoop() {
        if (!rodando) {
            rodando = true
            ultimoMs = 0L
            acumulador = 0f
            Choreographer.getInstance().postFrameCallback(loop)
            LogJogo.registrar("INFO", "loop_retomou",
                "tela=$tela")
            try { iniciarMusica() }
            catch (t: Throwable) {
                LogJogo.erro("musica_iniciar_falhou", t) }
        }
    }""")
rep("""        override fun doFrame(frameTimeNanos: Long) {
            if (!rodando) return""",
"""        override fun doFrame(frameTimeNanos: Long) {
            if (!rodando) return
            if (!primeiroQuadroLogado) {
                primeiroQuadroLogado = true
                LogJogo.registrar("INFO", "primeiro_quadro",
                    "tela=$tela tamanho=${width}x$height")
            }""")
# erro de quadro: pilha no log (1o, 10o, 30o seguido por fonte)
rep("""        if (!erroJaRegistrado) {
            erroJaRegistrado = true""",
"""        if (seguidos == 1 || seguidos == 10 ||
                seguidos == 30)
            LogJogo.erro("erro_quadro_fonte$fonte", e,
                "seguidos=$seguidos tela=$tela")
        if (!erroJaRegistrado) {
            erroJaRegistrado = true""")
# musica: Throwable em gerar/tocar (thread nao mata o processo)
rep("""            val dados = try { gerarMusica(tema) }
                catch (e: Exception) { null }""",
"""            val dados = try { gerarMusica(tema) }
                catch (e: Throwable) {
                    LogJogo.erro("gerar_musica_falhou", e,
                        "tema=$tema"); null }""")
rep("""        } catch (e: Exception) {
            musicaTrack = null; musicaTema = tema
        }""",
"""        } catch (e: Throwable) {
            LogJogo.erro("tocar_musica_falhou", e,
                "tema=$tema")
            musicaTrack = null; musicaTema = tema
        }""")
# sprite faltando/falha de decode logados uma vez por chave
rep("""            if (novo == null) {
                spritesFaltando.add(chave)
                return null
            }""",
"""            if (novo == null) {
                if (spritesFaltando.add(chave))
                    LogJogo.registrar("AVISO",
                        "sprite_nao_carregou", chave)
                return null
            }""")
# telas e funcionalidades
rep("""    private fun irPara(nova: Tela) {
        // 0.153.0 voltou ao menu principal depois do""",
"""    private fun irPara(nova: Tela) {
        if (nova != tela)
            LogJogo.registrar("INFO", "tela",
                "$tela -> $nova modo=$modo")
        // 0.153.0 voltou ao menu principal depois do""")
rep("""    private fun apertar(nome: String) {
        when (tela) {""",
"""    private fun apertar(nome: String) {
        // Funcionalidade usada (sem texto digitado/IP):
        // da pra reconstruir o caminho do jogador no log
        if (!nome.startsWith("ini"))
            LogJogo.registrar("INFO", "botao",
                "tela=$tela botao=$nome")
        when (tela) {""")
rep("""    private fun comecarPartida(comVs: Boolean = false) {
        vsPendente = comVs""",
"""    private fun comecarPartida(comVs: Boolean = false) {
        LogJogo.registrar("INFO", "partida_comecou",
            "modo=$modo formato=${formatoN}v$formatoN " +
            "j1=${LUTADORES.getOrNull(selJogador)?.nome} " +
            "j2=${LUTADORES.getOrNull(selCpu)?.nome} " +
            "cenarioOpcao=$cenarioOpcao chefe=$chefeAtivo " +
            "desafios=$desafiosAtivo " +
            "sobrevivencia=$sobrevivenciaAtivo")
        vsPendente = comVs""")
rep("""        val gravou = gravarJogoSalvo()
        avisoJogoSalvo = if (gravou)""",
"""        val gravou = gravarJogoSalvo()
        LogJogo.registrar("INFO", "autosave_menu",
            "gravou=$gravou slot=${slotAtivo + 1} " +
            "zeradas=$arcadeZeradas")
        avisoJogoSalvo = if (gravou)""")
rep("""    private fun carregarJogoSalvo(slot: Int) {
        slotAtivo = slot.coerceIn(0, 2)""",
"""    private fun carregarJogoSalvo(slot: Int) {
        LogJogo.registrar("INFO", "carregar_jogo_salvo",
            "slot=${slot.coerceIn(0, 2) + 1}")
        slotAtivo = slot.coerceIn(0, 2)""")

P.write_text(s, encoding="utf-8")
print("parte 3 ok", len(s))
