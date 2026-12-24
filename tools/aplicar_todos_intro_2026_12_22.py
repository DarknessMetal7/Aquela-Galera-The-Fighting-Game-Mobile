#!/usr/bin/env python3
"""0.165.0 TODOS JOGAVEIS + INTRO EM VIDEO (2026-12-22).

Pedido do Guigo (via orquestrador): versao logo com todos
os personagens, animacoes fluidas quadro a quadro de TODOS
(7 originais + 5 novos provisorios sem inventar rosto),
intro em video embutida pulavel (toque/START), narrador
com emocao 3 entediado / 5 entusiasmo / 7+ muito empolgado.
Botoes do video ja estavam na 0.164.0 (intocados).

O que muda:
1) Locomocao suave (mesma correcao da 0.164.0, que so
   cobria generico/Darkness/Batuta/Sombra) aplicada aos
   clips proprios de Nuscas/Alex/Piu/Mushi: ciclo de
   2 passos com poses+variantes existentes, dy em bob
   continuo, rot com balanco. Ticks/hurt/hit/dx/esc/
   smear/ghost por indice intactos. Os 5 novos usam o
   clip generico (ja suave) + passadaCiclo por ritmo.
2) Desbloqueio geral: sai a trava do foco (EM BREVE/DLC,
   so Darkness jogavel). Os 12 selecionaveis em Arcade/
   VS/Treino/Desafios/Sobrevivencia/PvP; formato 1/2/3
   volta a valer; escada do Arcade com todos (Darkness
   penultimo, Sombra chefao no fim); Sobrevivencia gira
   todos + chefao; Sombra copia qualquer um dos 11;
   roleta/trocar boneco/attract com todos. Save/zeradas/
   slots intactos (Sombra ja era selecionavel; textos de
   "bloqueado" corrigidos).
3) Intro em video: intro-aquela-galera-480p-mobile.mp4
   (854x480, 1,8 MB) copiada pra res/raw e tocada na
   abertura por cima do jogo (VideoView nativo, sem
   biblioteca nova); toque/START/Enter/A/B/voltar pula,
   fim/erro cai na tela de titulo; splash/intro desenhada
   nao avancam nem tocam musica por baixo do video.
   Audio respeita a opcao Som.
4) Narrador: voz TTS ja tinha emocao por marco; o HUD
   grande agora acompanha (3 menor/apagado, 5 normal,
   7+ maior). Texto falado intocado.
Sem PNG novo, sem rosto inventado, sem upload.
"""
import math
import pathlib
import re
import shutil

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT_PATH = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
           "guigofighters/MainActivity.kt")
GRADLE = RAIZ / "app/build.gradle.kts"
BAK = RAIZ / "tools/MainActivity-antes-todos-intro-2026-12-22.kt.bak"
VIDEO_ORIGEM = RAIZ / "intro-video/intro-aquela-galera-480p-mobile.mp4"
VIDEO_RAW = RAIZ / "app/src/main/res/raw/intro_aquela_galera.mp4"

# --- 1) sequencias de locomocao por prefixo de variante ---
def seqs(x):
    andar = ("andar andar2 andar2 andar4 andar6 {x}_andar6v15 "
             "andar5 andar5 andar3 andar4 {x}_andar6v25 andar6 "
             "andar2 andar4 andar4 andar3 andar5 andar6 andar6v25 "
             "andar5 andar2 andar2 andar4 {x}_andar6v15 andar6 "
             "andar andar2 andar4 andar5 andar6").format(x=x).split()
    correr = ("correr correr2 {x}_correr2v15 correr4 correr5 "
              "correr6 {x}_correr6v15 correr3 correr2 correr4 "
              "correr5 correr5 correr6 {x}_correr6v25 correr3 "
              "correr2 {x}_correr2v25 correr6").format(x=x).split()
    pular = ("pular3 {x}_pular3v15 {x}_pular3v25 pular2 "
             "{x}_pular2v15 {x}_pular2v25 pular {x}_pularv15 "
             "{x}_pularv25 pular4 {x}_pular4v15 {x}_pular4v25 "
             "pular5 {x}_pular5v15 {x}_pular5v25 pular6"
             ).format(x=x).split()
    return andar, correr, pular

# clip -> (prefixo, (amp bob andar, lean, sway), (amp correr, lean, sway))
ALVOS = {
    "NUSCAS": ("n", (6.5, 4.0, 1.0), (9.5, 7.0, 1.3)),
    "ALEX":   ("a", (5.5, 5.0, 0.9), (9.0, 10.0, 1.4)),
    "PIU":    ("p", (8.0, 3.0, 1.2), (11.0, 8.0, 1.5)),
    "MUSHI":  ("m", (5.0, 3.0, 0.8), (8.0, 6.0, 1.1)),
}


def entradas_clip(src, nome):
    ini = src.index(f"val {nome} by lazy")
    ini_lista = src.index("listOf(", ini) + len("listOf(")
    prof, i = 1, ini_lista
    while prof > 0:
        if src[i] == "(":
            prof += 1
        elif src[i] == ")":
            prof -= 1
            if prof == 0:
                break
        i += 1
    ents, j = [], ini_lista
    while True:
        k = src.find("QuadroAnim(", j, i)
        if k < 0:
            break
        prof, m = 0, k + len("QuadroAnim")
        while True:
            if src[m] == "(":
                prof += 1
            elif src[m] == ")":
                prof -= 1
                if prof == 0:
                    break
            m += 1
        ents.append((k, m + 1, src[k:m + 1]))
        j = m + 1
    return ents


def fmt(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return (s if s not in ("-0", "") else "0") + "f"


def reescrever_clip(src, nome, seq, curva=None):
    ents = entradas_clip(src, nome)
    assert len(ents) == len(seq), (nome, len(ents), len(seq))
    novos = []
    for idx, ((a, b, texto), pose) in enumerate(zip(ents, seq)):
        novo = re.sub(r'QuadroAnim\("[^"]+"',
                      f'QuadroAnim("{pose}"', texto, count=1)
        if curva:
            amp, lean, sway = curva
            fase = idx / len(seq)
            dy = -amp * (0.5 + 0.5 * math.sin(
                4 * math.pi * fase - math.pi / 2))
            rot = lean + sway * math.sin(4 * math.pi * fase)
            for chave, valor in (("dy", dy), ("rot", rot)):
                padrao = re.compile(rf"\b{chave} = -?[\d.]+f")
                if padrao.search(novo):
                    novo = padrao.sub(f"{chave} = {fmt(valor)}",
                                      novo, count=1)
                else:
                    novo = novo.replace(
                        f'QuadroAnim("{pose}", 1,',
                        f'QuadroAnim("{pose}", 1, {chave} = '
                        f'{fmt(valor)},', 1)
        novos.append((a, b, novo))
    for a, b, novo in reversed(novos):
        src = src[:a] + novo + src[b:]
    return src


def trocar(src, velho, novo, quantos=1):
    achados = src.count(velho)
    assert achados == quantos, (achados, velho[:90])
    return src.replace(velho, novo)


def main():
    src = KT_PATH.read_text(encoding="utf-8")
    if 'VERSAO_JOGO = "0.165.0"' in src:
        print("ja aplicado; nada a fazer")
        return
    if not BAK.exists():
        shutil.copyfile(KT_PATH, BAK)

    # 1) locomocao suave nos 4 clips proprios que faltavam
    for nome, (x, curva_andar, curva_correr) in ALVOS.items():
        andar, correr, pular = seqs(x)
        src = reescrever_clip(src, f"CLIP_ANDAR_{nome}",
                              andar, curva_andar)
        src = reescrever_clip(src, f"CLIP_CORRER_{nome}",
                              correr, curva_correr)
        src = reescrever_clip(src, f"CLIP_PULAR_{nome}", pular)

    # 2) desbloqueio geral ---------------------------------
    src = trocar(src, """fun proximoEstiloSombra(atual: Int): Int {
    // Foco 2026-12-22: Sombra copia so Darkness/Batuta
    return if (atual == DARKNESS_IDX) BATUTA_IDX
        else DARKNESS_IDX
}""", """fun proximoEstiloSombra(atual: Int): Int {
    // 0.165.0 todos jogaveis: Sombra copia qualquer um
    // dos 11 (ciclo na ordem da selecao, nunca ele mesmo)
    val pos = INDICES_JOGAVEIS.indexOf(atual)
    return if (pos < 0) INDICES_JOGAVEIS.first()
        else INDICES_JOGAVEIS[(pos + 1) %
            INDICES_JOGAVEIS.size]
}""")
    src = trocar(src, """/** Foco 2026-12-22 (Guigo): so o Darkness jogavel agora;
 *  Batuta animado e o chefao Sombra sao os oponentes;
 *  os outros esperam como DLC, sem apagar ninguem. */
val BATUTA_IDX by lazy { LUTADORES.indexOfFirst { it.nome == "BATUTA" } }
fun ehFocoDlc(idx: Int): Boolean =
    idx != DARKNESS_IDX && idx != BATUTA_IDX &&
        idx != ASSOMBRADO_IDX""",
        """/** 0.165.0 (Guigo): TODOS jogaveis -- os 7 originais e
 *  os 5 novos provisorios (arte aguardando folha, sem
 *  rosto inventado). A trava do foco/DLC saiu. */
val BATUTA_IDX by lazy { LUTADORES.indexOfFirst { it.nome == "BATUTA" } }""")
    src = trocar(src, """    // Foco 2026-12-22: Sombra e o chefao pra testar
    // contra, liberado como oponente; jogavel so o
    // Darkness (trava na selecao, nao aqui).
    private fun sombraBloqueadoIdx(idx: Int):
            Boolean = false""",
        """    // 0.165.0 todos jogaveis, Sombra incluido (chefao
    // do Arcade e jogavel; zeradas/save seguem contando).
    private fun sombraBloqueadoIdx(idx: Int):
            Boolean = false""")
    src = trocar(src,
        "else listOf(DARKNESS_IDX, BATUTA_IDX).random()",
        "else INDICES_JOGAVEIS.random()")
    # escada do Arcade com todos
    src = trocar(src, """    private fun montarEscadaArcade() {
        // Foco 2026-12-22: Arcade direto igual ao video --
        // Darkness x Batuta e depois o chefao Sombra
        // (etapa final existente). Outros = DLC depois.
        arcadeOponentes = listOf(BATUTA_IDX)
        arcadeTimesCpu = listOf(listOf(BATUTA_IDX))
        arcadeEtapa = 0
        chefeAtivo = false
    }""", """    private fun montarEscadaArcade() {
        // 0.165.0 escada com TODOS: pool embaralhado dos
        // jogaveis fora do seu time e fora o Darkness,
        // que entra de ancora na ultima etapa pre-chefao
        // (penultimo; espelho se voce for o Darkness) e o
        // chefao Sombra fecha. 1v1: 5 do pool + Darkness;
        // 2v2: 2 etapas + ancora; 3v3: 1 etapa + ancora.
        // Sem repetir lutador entre etapas do pool.
        val pool = INDICES_JOGAVEIS.filter {
            it !in equipeJogador && it != DARKNESS_IDX
        }.shuffled()
        val etapas = when (formatoN) { 1 -> 6; 2 -> 3
            else -> 2 }
        val times = mutableListOf<List<Int>>()
        var pos = 0
        for (etapa in 0 until etapas) {
            val ultima = etapa == etapas - 1
            val doPool = if (ultima) formatoN - 1
                else formatoN
            val time = mutableListOf<Int>()
            repeat(doPool) {
                time.add(pool[pos % pool.size]); pos++
            }
            if (ultima) time.add(DARKNESS_IDX)
            times.add(time)
        }
        arcadeTimesCpu = times
        arcadeOponentes = times.flatten()
        arcadeEtapa = 0
        chefeAtivo = false
    }""")
    # sobrevivencia gira todos + chefao
    src = trocar(src, """        if (sobrevivenciaFila.isEmpty()) {
            // Foco: Batuta e Sombra alternando
            sobrevivenciaFila.addAll(
                listOf(BATUTA_IDX, ASSOMBRADO_IDX))
        }""", """        if (sobrevivenciaFila.isEmpty()) {
            // 0.165.0: todos os jogaveis embaralhados e
            // o chefao Sombra fechando cada ciclo
            sobrevivenciaFila.addAll(
                INDICES_JOGAVEIS.shuffled())
            sobrevivenciaFila.add(ASSOMBRADO_IDX)
        }""")
    # sincronizarSelecao sem trava
    src = trocar(src, """        if (modo == Modo.ARCADE) {
            selCpu = if (sobrevivenciaAtivo)
                sobrevivenciaOponente else BATUTA_IDX
        } else if (modo == Modo.TREINO &&
            selCpu !in listOf(BATUTA_IDX, ASSOMBRADO_IDX)) {
            selCpu = BATUTA_IDX
        }""", """        if (modo == Modo.ARCADE) {
            // Direita mostra o proximo da escada (ou o
            // oponente da Sobrevivencia); na selecao, um
            // vizinho do cursor como previa
            selCpu = if (sobrevivenciaAtivo)
                sobrevivenciaOponente
                else outroLutador(selJogador)
        }
        // Treino: boneco livre (trocarCpu gira todos)""")
    # roleta com todos
    src = trocar(src, """                val sorteado = (if (escolhendoCpu())
                    listOf(BATUTA_IDX, ASSOMBRADO_IDX)
                    else listOf(DARKNESS_IDX)).random()""",
        """                val sorteado = ORDEM_SELECAO.filter {
                    it !in timeEmMontagem() }.random()""")
    src = trocar(src, """                if (escolhendoCpu())
                    selCpu = if (selCpu == BATUTA_IDX)
                        ASSOMBRADO_IDX else BATUTA_IDX
                else selJogador = DARKNESS_IDX""",
        """                if (escolhendoCpu())
                    selCpu = outroLutador(selCpu)
                else selJogador = outroLutador(selJogador)""")
    # attract com todos
    src = trocar(src, """        // Foco: demo e Darkness x Batuta (video)
        val dupla = listOf(DARKNESS_IDX, BATUTA_IDX)""",
        """        // 0.165.0 demo com todos: dupla sorteada dos 11
        // jogaveis, sem repetir a dupla anterior
        val dupla = INDICES_JOGAVEIS.shuffled()
            .take(2).let {
                if (it.toSet() == attractUltimaDupla)
                    listOf(it[1],
                        INDICES_JOGAVEIS.first { outro ->
                            outro !in it })
                else it }""")
    # formato volta a valer (treino segue 1v1)
    src = trocar(src, "        formatoN = 1 // foco: 1 VS 1 Darkness x oponente",
        """        // 0.165.0 formato escolhido vale (1/2/3); so o
        // Treino/Desafios e sempre 1 contra 1
        if (modo == Modo.TREINO) formatoN = 1""")
    src = trocar(src, "        selCpu = BATUTA_IDX\n        if (modo == Modo.ARCADE) {",
        "        selCpu = outroLutador(selJogador)\n"
        "        if (modo == Modo.ARCADE) {")
    # selecao: sem trava, treino escolhe o jogador
    src = trocar(src, """                    nome == "trocarCpu" -> {
                        // Foco: boneco Batuta <-> Sombra
                        selCpu = if (selCpu == BATUTA_IDX)
                            ASSOMBRADO_IDX else BATUTA_IDX
                        somMenu("mover")
                    }""", """                    nome == "trocarCpu" -> {
                        // 0.165.0 boneco gira TODOS os 12
                        selCpu = outroLutador(selCpu)
                        somMenu("mover")
                    }""")
    src = trocar(src, """                        val indice = nome.removePrefix("lutador").toInt()
                        // Foco 2026-12-22: outros em breve
                        // (DLC); jogavel so Darkness e
                        // oponente so Batuta/Sombra.
                        val permitidoFoco =
                            if (escolhendoCpu() ||
                                modo == Modo.TREINO)
                                indice == BATUTA_IDX ||
                                    indice == ASSOMBRADO_IDX ||
                                    indice == DARKNESS_IDX
                            else indice == DARKNESS_IDX
                        if (!permitidoFoco) {
                            selecaoBloqueioAvisoT = 2.6f
                            somMenu("erro")
                            return
                        }
                        if (modo == Modo.TREINO &&
                            indice != DARKNESS_IDX) {
                            selCpu = indice
                            sincronizarSelecao()
                            somSelecionar(indice, true)
                            return
                        }""",
        """                        val indice = nome.removePrefix("lutador").toInt()
                        // 0.165.0 TODOS jogaveis: qualquer
                        // celula da grade escolhe (treino
                        // incluido; boneco pelo trocarCpu)""")
    # grade sem selo EM BREVE/DLC; so CHEFAO no Sombra
    src = trocar(src, """                    desenharCelulaSelecao(c, def, skinEscolhida[indice], r)
                    if (ehFocoDlc(indice)) {
                        // Foco: visivel, em breve (DLC)
                        p.color = Color.argb(168, 4, 2, 12)
                        c.drawRect(r, p)
                        texto(c, "EM BREVE", r.centerX(),
                            r.centerY() + 2f, 13f,
                            Color.rgb(216, 180, 254))
                        texto(c, "DLC", r.centerX(),
                            r.centerY() + 18f, 11f,
                            Color.rgb(150, 130, 185),
                            negrito = false)
                    }
                    if (indice == BATUTA_IDX ||
                            indice == ASSOMBRADO_IDX) {
                        p.color = Color.rgb(220, 38, 38)
                        c.drawRect(r.left, r.top,
                            r.left + 52f, r.top + 15f, p)
                        texto(c, if (indice == BATUTA_IDX)
                            "OPONENTE" else "CHEFÃO",
                            r.left + 26f, r.top + 12f, 10f,
                            Color.WHITE)
                    }""",
        """                    desenharCelulaSelecao(c, def, skinEscolhida[indice], r)
                    if (indice == ASSOMBRADO_IDX) {
                        p.color = Color.rgb(220, 38, 38)
                        c.drawRect(r.left, r.top,
                            r.left + 52f, r.top + 15f, p)
                        texto(c, "CHEFÃO",
                            r.left + 26f, r.top + 12f, 10f,
                            Color.WHITE)
                    }""")
    # textos da selecao/menu
    src = trocar(src, """        texto(c, "DARKNESS jogável · BATUTA e SOMBRA " +
            "oponentes · outros em breve (DLC)",""",
        """        texto(c, "TODOS OS 12 JOGÁVEIS · novos com " +
            "arte provisória aguardando folha",""")
    src = trocar(src, '            "Batuta e depois o chefão Sombra"',
        '            "escada até o Darkness e o chefão"')
    src = trocar(src, '            "Batuta primeiro · Sombra chefão"',
        '            "Darkness penúltimo · Sombra chefão"')
    src = trocar(src, """            selecaoBloqueioAvisoT > 0f || cursorBloqueado ->
                "EM BREVE (DLC): agora só DARKNESS " +
                    "jogável, BATUTA e SOMBRA oponentes\"""",
        """            selecaoBloqueioAvisoT > 0f || cursorBloqueado ->
                "escolha qualquer um dos 12 lutadores\"""")
    src = trocar(src, """        val esqBloqueado = defEsq.nome == "ASSOMBRADO" &&
            !sombraLiberado() && (!ehPvp() || euEsquerda)
        val dirBloqueado = defDir.nome == "ASSOMBRADO" &&
            !sombraLiberado() && !silhuetaDir &&
            (!ehPvp() || !euEsquerda)""",
        """        // 0.165.0 ninguem bloqueado na selecao
        val esqBloqueado = false
        val dirBloqueado = false""")
    src = trocar(src, """    private val descricoesMenu = arrayOf(
        "Darkness × Batuta → Sombra chefão", "Batuta ou Sombra na Usina",
        "aprenda os golpes", "combos guiados",
        "ondas sem fim · cura ao vencer",""",
        """    private val descricoesMenu = arrayOf(
        "todos os 12 · escada até o chefão",
        "monte os dois times, qualquer um",
        "aprenda os golpes", "combos guiados",
        "ondas com todos · cura ao vencer",""")
    src = trocar(src, """                if (sombraLiberado())
                    " · SOMBRA jogável liberado"
                else " · SOMBRA bloqueado: zere o Arcade",""",
        """                " · SOMBRA jogável",""")

    # 3) intro em video ------------------------------------
    src = trocar(src, "import android.widget.EditText",
        "import android.widget.EditText\n"
        "import android.widget.FrameLayout\n"
        "import android.widget.TextView\n"
        "import android.widget.VideoView\n"
        "import android.net.Uri\n"
        "import android.view.Gravity")
    src = trocar(src, """class MainActivity : Activity() {
    // Anulavel (2026-12-20): se a construcao do JogoView""",
        """class MainActivity : Activity() {
    // 0.165.0 intro em video (Regra do Guigo 2026-12-22
    // 18:07: animacoes em video/GIF): MP4 480p em res/raw
    // tocado por cima do jogo na abertura, pulavel com
    // toque/START/Enter/A/B/voltar; fim ou erro cai na
    // tela de titulo. Sem biblioteca nova (VideoView).
    private var introVideo: VideoView? = null
    private var introDica: TextView? = null
    private var introRaiz: FrameLayout? = null
    private var introVideoAtiva = false
    private var introVideoPausada = false

    private fun iniciarIntroVideo(raiz: FrameLayout) {
        try {
            val vv = VideoView(this)
            vv.setBackgroundColor(Color.BLACK)
            vv.setVideoURI(Uri.parse(
                "android.resource://" + packageName +
                    "/" + R.raw.intro_aquela_galera))
            vv.setOnPreparedListener { mp ->
                mp.isLooping = false
                val volume = if (jogo?.somEstaLigado()
                        == false) 0f else 1f
                try { mp.setVolume(volume, volume) }
                catch (t: Throwable) { }
                if (introVideoAtiva) vv.start()
            }
            vv.setOnCompletionListener {
                encerrarIntroVideo() }
            vv.setOnErrorListener { _, _, _ ->
                LogJogo.registrar("AVISO",
                    "intro_video_erro", "caiu pro titulo")
                encerrarIntroVideo()
                true
            }
            val dica = TextView(this)
            dica.text = "Toque na tela ou aperte START " +
                "para pular"
            dica.setTextColor(Color.WHITE)
            dica.textSize = 14f
            dica.setShadowLayer(4f, 0f, 2f, Color.BLACK)
            dica.gravity = Gravity.CENTER
            val pular = View.OnTouchListener { _, ev ->
                if (ev.action == MotionEvent.ACTION_DOWN)
                    encerrarIntroVideo()
                true
            }
            vv.setOnTouchListener(pular)
            raiz.setOnTouchListener(pular)
            raiz.addView(vv, FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT,
                Gravity.CENTER))
            raiz.addView(dica, FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.WRAP_CONTENT,
                Gravity.BOTTOM or Gravity.CENTER_HORIZONTAL))
            introVideo = vv
            introDica = dica
            introRaiz = raiz
            introVideoAtiva = true
            jogo?.introVideoAtiva = true
            LogJogo.registrar("INFO", "intro_video", "comecou")
        } catch (t: Throwable) {
            LogJogo.erro("intro_video_falhou", t)
            encerrarIntroVideo()
        }
    }

    private fun encerrarIntroVideo() {
        if (!introVideoAtiva && introVideo == null) return
        introVideoAtiva = false
        introVideoPausada = false
        try { introVideo?.stopPlayback() }
        catch (t: Throwable) { }
        try {
            introRaiz?.setOnTouchListener(null)
            introRaiz?.removeView(introVideo)
            introRaiz?.removeView(introDica)
        } catch (t: Throwable) { }
        introVideo = null
        introDica = null
        introRaiz = null
        jogo?.encerrarIntroVideo()
    }

    // Anulavel (2026-12-20): se a construcao do JogoView""")
    src = trocar(src, """            jogo = JogoView(this)
            LogJogo.registrar("INFO", "jogo_view_criada",
                "ms=${SystemClock.uptimeMillis() - inicioMs}")
            setContentView(jogo)""",
        """            jogo = JogoView(this)
            LogJogo.registrar("INFO", "jogo_view_criada",
                "ms=${SystemClock.uptimeMillis() - inicioMs}")
            val raiz = FrameLayout(this)
            raiz.setBackgroundColor(Color.BLACK)
            raiz.addView(jogo, FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT))
            setContentView(raiz)
            iniciarIntroVideo(raiz)""")
    src = trocar(src, """                OnBackInvokedCallback {
                    if (jogo?.voltarAndroid() != true) finish()
                })""",
        """                OnBackInvokedCallback {
                    if (introVideoAtiva) encerrarIntroVideo()
                    else if (jogo?.voltarAndroid() != true)
                        finish()
                })""")
    src = trocar(src, """    override fun onBackPressed() {
        if (jogo?.voltarAndroid() != true) super.onBackPressed()
    }""",
        """    override fun onBackPressed() {
        if (introVideoAtiva) encerrarIntroVideo()
        else if (jogo?.voltarAndroid() != true)
            super.onBackPressed()
    }""")
    src = trocar(src, """    override fun dispatchKeyEvent(event: KeyEvent): Boolean {
        if (jogo?.teclaFisica(event.keyCode,""",
        """    override fun dispatchKeyEvent(event: KeyEvent): Boolean {
        // Intro em video: START/Enter/espaco/A/B pula
        if (introVideoAtiva &&
            event.action == KeyEvent.ACTION_DOWN &&
            event.keyCode in intArrayOf(
                KeyEvent.KEYCODE_BUTTON_START,
                KeyEvent.KEYCODE_ENTER,
                KeyEvent.KEYCODE_NUMPAD_ENTER,
                KeyEvent.KEYCODE_SPACE,
                KeyEvent.KEYCODE_BUTTON_A,
                KeyEvent.KEYCODE_BUTTON_B)) {
            encerrarIntroVideo()
            return true
        }
        if (jogo?.teclaFisica(event.keyCode,""")
    src = trocar(src, """    override fun onPause() {
        super.onPause()
        LogJogo.registrar("INFO", "activity_pausou")""",
        """    override fun onPause() {
        super.onPause()
        LogJogo.registrar("INFO", "activity_pausou")
        try {
            if (introVideoAtiva &&
                introVideo?.isPlaying == true) {
                introVideo?.pause()
                introVideoPausada = true
            }
        } catch (t: Throwable) { }""")
    src = trocar(src, """    override fun onResume() {
        super.onResume()
        LogJogo.registrar("INFO", "activity_retomou")""",
        """    override fun onResume() {
        super.onResume()
        LogJogo.registrar("INFO", "activity_retomou")
        try {
            if (introVideoAtiva && introVideoPausada) {
                introVideo?.start()
                introVideoPausada = false
            }
        } catch (t: Throwable) { }""")
    src = trocar(src, """    override fun onDestroy() {
        // 0.56.0: encerra loop/musica/efeitos/caches e rede""",
        """    override fun onDestroy() {
        try { introVideo?.stopPlayback() }
        catch (t: Throwable) { }
        // 0.56.0: encerra loop/musica/efeitos/caches e rede""")
    # JogoView: flag + encerramento + som
    src = trocar(src, """    private val VERSAO_JOGO = "0.164.0" // fonte unica da versao exibida""",
        """    private val VERSAO_JOGO = "0.165.0" // fonte unica da versao exibida
    // 0.165.0 intro em video tocando por cima (MainActivity):
    // splash/intro desenhada nao avancam nem tocam musica
    // por baixo; ao pular/terminar, cai direto no titulo
    var introVideoAtiva = false
    fun encerrarIntroVideo() {
        introVideoAtiva = false
        irPara(Tela.TITULO)
    }
    fun somEstaLigado(): Boolean = somLigado""")
    src = trocar(src, """    private fun atualizarFluxoArcade(dt: Float) {
        tempoTela += dt""",
        """    private fun atualizarFluxoArcade(dt: Float) {
        if (introVideoAtiva) return // video manda na abertura
        tempoTela += dt""")

    # 4) HUD do combo com emocao por marco -----------------
    src = trocar(src, """        val pop = (comboPopT / 0.18f).coerceIn(0f, 1f)
        val escalaPop = 1f + 0.22f * pop * pop""",
        """        val pop = (comboPopT / 0.18f).coerceIn(0f, 1f)
        // Emocao do narrador no HUD (Guigo): 3 entediado
        // (menor), 5 entusiasmo (normal), 7+ muito
        // empolgado (maior, cresce a cada marco)
        val emocao = when {
            comboHits >= 7 -> 1.18f +
                minOf((comboHits - 7) / 3, 3) * 0.05f
            comboHits >= 5 -> 1.0f
            else -> 0.82f
        }
        val escalaPop = (1f + 0.22f * pop * pop) * emocao""")
    src = trocar(src, """        p.color = Color.argb(215, 185, 18, 18)
        c.drawPath(caminhoTemp, p)""",
        """        p.color = Color.argb(
            if (comboHits >= 7) 235
            else if (comboHits >= 5) 215 else 150,
            185, 18, 18)
        c.drawPath(caminhoTemp, p)""")

    KT_PATH.write_text(src, encoding="utf-8")
    gradle = GRADLE.read_text(encoding="utf-8")
    gradle = trocar(gradle, "versionCode = 227", "versionCode = 228")
    gradle = trocar(gradle, 'versionName = "0.164.0"',
                    'versionName = "0.165.0"')
    GRADLE.write_text(gradle, encoding="utf-8")
    VIDEO_RAW.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(VIDEO_ORIGEM, VIDEO_RAW)
    print("0.165.0 aplicado; video em", VIDEO_RAW,
          VIDEO_RAW.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
