#!/usr/bin/env python3
# 0.181.0 LIMPO (Guigo 2026-12-23): dificuldade/selecao/luta
# com pouca informacao, igual ao conceito. So desenho de
# tela/HUD: nenhuma mecanica, dano, caixa, frame data,
# save, PvP ou replay muda.
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = RAIZ / "app/build.gradle.kts"
CAPTURA = RAIZ / "tools/captura-real/app/src/test/java/br/com/darknessmetal7/guigofighters/CapturaRealTest.kt"

s = KT.read_text(encoding="utf-8")
assert 'VERSAO_JOGO = "0.180.0"' in s, "versao inesperada; abortando"

def troca(velho, novo, n=1):
    global s
    achou = s.count(velho)
    assert achou == n, f"esperava {n}, achei {achou}: {velho[:90]!r}"
    s = s.replace(velho, novo)

def corta(inicio, fim, novo=""):
    """Substitui de `inicio` (incluso) ate `fim` (excluso)."""
    global s
    i = s.index(inicio)
    j = s.index(fim, i)
    s = s[:i] + novo + s[j:]

# ---------- versao ----------
troca('VERSAO_JOGO = "0.180.0"', 'VERSAO_JOGO = "0.181.0"')

# ---------- DIFICULDADE: so titulo + 3 opcoes ----------
corta("    /** 0.168.0 DIFICULDADE depois de escolher o modo",
      "    /** 0.168.0 dados da ficha tecnica",
'''    /** 0.181.0 DIFICULDADE limpa (Guigo 2026-12-23):
     *  so o titulo e as tres opcoes, sem descricao,
     *  sem subtitulo e sem aviso pequeno. A escolha
     *  continua a mesma dificuldade 0..2 salva. */
    private fun desenharDificuldade(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        cabecalhoMenu(c, "DIFICULDADE", "")
        val nomes = listOf("FÁCIL", "NORMAL", "DIFÍCIL")
        for (i in 0..2) {
            val x0 = 52f + i * 296f
            val destaque = i == dificuldade
            val sobe = (1f - entradaMenu(i * 0.09f)) * 30f
            val topo = 170f - (if (destaque) 7f else 0f) + sobe
            botoes["dif$i"] = RectF(x0, 160f, x0 + 272f, 400f)
            painelInclinado(c, x0, topo, x0 + 272f, 400f + sobe,
                destaque, 22f)
            textoInclinado(c, nomes[i], x0 + 136f, topo + 92f,
                44f, Color.WHITE)
            for (k in 0..2)
                texto(c, if (k <= i) "★" else "☆",
                    x0 + 136f + (k - 1) * 48f, topo + 158f, 38f,
                    if (k <= i) Color.rgb(250, 204, 21)
                    else Color.rgb(120, 110, 150))
        }
        botaoVoltarMenu(c, "voltar", 480f, 495f)
    }

''')

# ---------- SELECAO: grade limpa ----------
# estilo/comando resumido sai da tela (funcao removida)
corta("    /** 0.52.0 estilo/comando resumido",
      "    private fun desenharSelecao(c: Canvas) {")
# listaTime nao e mais desenhada
corta("        fun listaTime(time: List<Int>): String =",
      "        val defEsq =")
# infinito + linha do modo + "TODOS OS 12..." -> instrucao curta
corta("        // Infinito desenhado",
      "        // Lado bloqueado",
'''        // 0.181.0 selecao limpa: uma instrucao curta,
        // sem linha de modo/formato nem aviso pequeno
        texto(c, when {
            ehPvp() -> "VS JOGADOR"
            desafiosAtivo -> "DESAFIOS"
            modo == Modo.TREINO -> "TREINO"
            sobrevivenciaAtivo -> "SOBREVIVÊNCIA"
            escolhendoCpu() -> "ESCOLHA O " +
                "${min(formatoN, equipeCpu.size + 1)}º DA CPU"
            formatoN > 1 -> "ESCOLHA O " +
                "${min(formatoN, equipeJogador.size + 1)}º DO SEU TIME"
            else -> "ESCOLHA SEU LUTADOR"
        }, 480f, 96f, 22f, Color.rgb(216, 180, 254))
''')
# ninguem bloqueado: variaveis mortas saem
corta("        // Lado bloqueado = o meu",
      "        // Nome grande embaixo")
# placas do topo (nome repetido + roupa) saem: fica o nome grande
# (o bloco das placas ficava entre o comentario removido acima e
# o nome grande; se ainda existir, corta aqui)
if "        // Placas do topo" in s:
    corta("        // Placas do topo", "        // Nome grande embaixo")
# apelido/titulo + estilo/SUPER alternando (dica minuscula) saem
corta('        texto(c, "${defEsq.apelido} · ${defEsq.titulo}"',
      "        // 0.162.0 grade 4x3 legivel")
# selo CHEFAO na celula sai (o nome SOMBRA ja esta na grade)
corta("                    if (indice == ASSOMBRADO_IDX) {",
      "                    if (ehEliminacao() && indice in equipeJogador) {")
# linha de status longa -> so roleta/PvP, curta
corta("        texto(c, when {\n            selecaoBloqueioAvisoT",
      "        val rLutar = RectF(350f, 468f, 610f, 520f)",
'''        val statusSelecao = when {
            roletaAtiva -> "ROLETA GIRANDO..."
            ehPvp() && pvpProntoEu && pvpProntoAmigo ->
                "COMEÇANDO..."
            ehPvp() && pvpProntoEu -> "AGUARDANDO O AMIGO..."
            ehPvp() && pvpProntoAmigo -> "APERTE PRONTO!"
            else -> ""
        }
        if (statusSelecao.isNotEmpty())
            texto(c, statusSelecao, 480f, 460f, 18f,
                Color.rgb(200, 180, 230))
''')
# nome curto na celula (completo fica no nome grande):
# JHONATAN BEAT BOX sobrepunha a celula vizinha
troca('''                texto(c, nomeVisivel(def), r.centerX(),
                    r.bottom - 4f, 12f, Color.WHITE)''',
'''                // 0.181.0 nome curto na celula (o completo
                // fica no nome grande do lado): sem
                // sobrepor a celula vizinha
                texto(c, nomeVisivel(def).substringBefore(" "),
                    r.centerX(), r.bottom - 4f, 12f, Color.WHITE)''')
# "VS" encostava no botao ALEATORIO
troca('''        textoContornoSelecao(c, "VS", 480f, 442f, 36f,
            Color.rgb(250, 204, 21), Color.rgb(109, 40, 217))
''', "")
# versao na selecao sai
troca('''        texto(c, "versão " + VERSAO_JOGO, 480f, 533f, 12f,
            Color.rgb(150, 130, 185), negrito = false)

''', "")
# paineis JOGADOR 1/2 de baixo (retrato+nome repetidos) saem
corta("        // Player 1 / Player 2 nos cantos de baixo",
      "        if (ehPvp() && (pvpAguardandoAmigo ||")

# ---------- LUTA / HUD: vida, retrato, nome, timer, energia ----------
# filetes GUARDA/TONTURA saem do HUD (mecanicas intactas)
corta("        // 0.44.0 barra fina GUARDA logo sob a vida",
      "        // Timer central grande")
# etapa/pontos, formato/luta e VS JOGADOR saem
corta('        if (modo == Modo.ARCADE) texto(c, "ARCADE ',
      "        // 0.161.1 narrador e o contador")
# painel do treino (boneco/status/dano/historico COMANDOS) sai
corta("        // 0.74.0 HUD do TREINO PROFISSIONAL",
      "        // Retrato pequeno no canto")
# "O Chefao" sob o nome sai
troca('''        if (j2.assombrado && j2.chefeForte) texto(c,
            "O Chefão", 868f, 116f, 15f,
            Color.rgb(248, 113, 113), Paint.Align.RIGHT, negrito = false)
''', "")
# pilha MAX ao lado da energia sai (aviso MODO MAX continua)
troca('''        // 0.46.0 pilha MAX + tempo ao lado da energia
        desenharMaxHud(c, j1, esquerda = true)
        desenharMaxHud(c, j2, esquerda = false)
''', "")
# chips do time: so o retrato (sem nome minusculo/cortado)
troca("            val r = RectF(x, 128f, x + 92f, 164f)",
      "            val r = RectF(x, 128f, x + 40f, 164f)")
troca('''            desenharRetrato(c, LUTADORES[indice], skin,
                RectF(x + 3f, 131f, x + 31f, 161f))''',
'''            desenharRetrato(c, LUTADORES[indice], skin,
                RectF(x + 3f, 131f, x + 37f, 161f))''')
corta("            texto(c, nomeVisivelIdx(indice), x + 34f, 150f,",
      "            if (caiu) {\n                p.style = Paint.Style.STROKE")
troca('''            if (caiu) {
                p.style = Paint.Style.STROKE; p.strokeWidth = 2.5f
                p.color = Color.rgb(239, 68, 68)
                c.drawLine(x + 33f, 146f, x + 89f, 146f, p)
                p.style = Paint.Style.FILL
                texto(c, "✕", x + 17f, 154f, 20f,
                    Color.rgb(239, 68, 68))
            }''',
'''            if (caiu)
                texto(c, "✕", x + 20f, 154f, 22f,
                    Color.rgb(239, 68, 68))''')
# % de vida sai (forma J1/J2 da acessibilidade fica)
troca('''            val pct = (frac * 100f).roundToInt()
            val rotulo = (if (esquerda) "▲ J1 "
                else "■ J2 ") + pct + "%"''',
'''            val rotulo = if (esquerda) "▲ J1" else "■ J2"''')
# SUPER PRONTO escrito + rotulo ENERGIA xN saem (marca dourada fica)
corta("        if (l.energia >= 70f &&\n                (tempoGlobal * 2.5f) % 1f < 0.68f) {",
      "    /** Pilha MAX (0.46.0)", "    }\n\n")
# botao roxo chama ESPECIAL (nome do golpe era longo/cortado)
troca('''        val defLocal = if (ehConvidadoPvp()) j2.def else j1.def
''', "")
troca('''        // 2026-12-22 pedido do Guigo: botao vermelho
        // escrito SOCO pra todos (o Darkness continua
        // lutando de garras; so o rotulo muda). O
        // especial roxo segue com o nome do golpe.
        val rotulos = arrayOf(
            "SOCO",
            "CHUTE", defLocal.botaoEspecial, "TAUNT")''',
'''        // 2026-12-22 pedido do Guigo: botao vermelho
        // escrito SOCO pra todos (o Darkness continua
        // lutando de garras; so o rotulo muda).
        // 0.181.0: o roxo chama ESPECIAL pra todos,
        // igual ao conceito (nome do golpe cortava).
        val rotulos = arrayOf(
            "SOCO", "CHUTE", "ESPECIAL", "TAUNT")''')
# desafios: sem contador e sem dica minuscula cortada
troca('''        val feitosLutador = (0..4).count {
            (selJogador to it) in desafiosFeitos }
''', "")
troca('''        texto(c, "✓ $feitosLutador/5 · " +
            "${min(desafiosFeitos.size, 60)}/60", 344f, 172f,
            15f, Color.rgb(134, 239, 172),
            Paint.Align.RIGHT)
''', "")
troca('''        texto(c, "${desafioIdx + 1}/5 " +
            desafio.nome, 28f, 172f, 16f,''',
'''        texto(c, "${desafioIdx + 1}/5 " +
            desafio.nome, 28f, 172f, 18f,''')
corta("        // Dica em ate 2 linhas curtas (fonte pequena)",
      "        if (!pausado && fase == 1) {")
# super: sem a linha pequena GOLPE DE DESESPERO
troca('''            texto(c, "GOLPE DE DESESPERO", 480f, 420f, 15f,
                Color.rgb(216, 180, 254), negrito = false)
''', "")
# attract: sem DEMONSTRACAO duplicando o DEMO
troca('''            texto(c, "DEMONSTRAÇÃO", 480f, 128f, 16f,
                Color.rgb(216, 180, 254), negrito = false)
''', "")
# anuncio do chefao sem a frase longa embaixo
troca('''            if (chefeAtivo && fase == 0) texto(c,
                "O Chefão — ele copia o estilo dos outros lutadores!",
                480f, 296f, 24f, Color.rgb(216, 180, 254))
''', "")

# ---------- VS: lutadores, nomes e VS ----------
troca('''            texto(c, if (l.assombrado) "O CHEFÃO" else l.def.titulo,
                cx, 506f, 16f, Color.rgb(216, 180, 254),
                negrito = false)
''', "")
corta("        when {\n            chefeAtivo -> texto(c, \"CHEFÃO FINAL · \" +",
      "    /** Ajuda de comandos (pausa > COMANDOS), pt-BR. */",
'''        if (attractAtivo &&
                (tempoGlobal * 1.4f) % 1f < 0.72f)
            texto(c, "DEMO · TOQUE PARA JOGAR", 480f, 532f,
                20f, Color.rgb(250, 204, 21))
    }

''')

# ---------- fim de luta: sem linha de time/pontos nem frase longa ----------
corta('                texto(c, rotuloFormato() + " · " +',
      "                val espaco = when (timeVenc.size) {")
corta("                // 0.152.0 aviso ao desbloquear + contador",
      "                if (ehPvp()) texto(c, when {",
'''                if (campeao && sombraDesbloqueadoAgora) texto(c,
                    "🔓 SOMBRA LIBERADO!", 480f, 152f, 24f,
                    Color.rgb(134, 239, 172))
''')
troca('''                if (ehPvp()) texto(c, when {
                    pvpDenovoEu && pvpDenovoAmigo ->
                        "os dois querem revanche, começando..."
                    pvpDenovoEu ->
                        "aguardando o amigo apertar DENOVO..."
                    pvpDenovoAmigo ->
                        "o amigo quer revanche! aperte DENOVO"
                    else -> "revanche só se os dois apertarem DENOVO"
                }, 480f, 152f, 18f, Color.rgb(200, 180, 230),
                    negrito = false)''',
'''                if (ehPvp()) texto(c, when {
                    pvpDenovoEu && pvpDenovoAmigo -> "COMEÇANDO..."
                    pvpDenovoEu -> "AGUARDANDO O AMIGO..."
                    pvpDenovoAmigo -> "APERTE DENOVO!"
                    else -> ""
                }, 480f, 152f, 20f, Color.rgb(200, 180, 230))''')
corta('                if (!venc.assombrado) texto(c, when (venc.def.nome) {',
      "            // 0.59.0 rever a luta que acabou de fechar",
      "            }\n")

# ---------- pausa: sem a lista gigante de COMANDOS ----------
troca('''                val itens = if (ehPvp()) listOf(
                    "continuar" to "CONTINUAR",
                    "comandos" to "COMANDOS",
                    "sair" to "SAIR PRO MENU")''',
'''                // 0.181.0 pausa limpa: sem a lista
                // gigante de COMANDOS (Guigo 2026-12-23)
                val itens = if (ehPvp()) listOf(
                    "continuar" to "CONTINUAR",
                    "sair" to "SAIR PRO MENU")''')
troca('''                    !desafiosAtivo) listOf(
                    "continuar" to "CONTINUAR",
                    "comandos" to "COMANDOS",
                    "resetarTreino" to "RESETAR POSIÇÃO",''',
'''                    !desafiosAtivo) listOf(
                    "continuar" to "CONTINUAR",
                    "resetarTreino" to "RESETAR POSIÇÃO",''')
troca('''                else listOf("continuar" to "CONTINUAR", "comandos" to "COMANDOS", "reiniciar" to "REINICIAR LUTA", "opcoesPausa" to "OPÇÕES", "sair" to "SAIR PRO MENU")''',
'''                else listOf("continuar" to "CONTINUAR", "reiniciar" to "REINICIAR LUTA", "opcoesPausa" to "OPÇÕES", "sair" to "SAIR PRO MENU")''')
troca('''                val y0 = if (ehPvp()) 190f
                    else if (itens.size > 6) 122f
                    else if (itens.size > 5) 128f else 140f''',
'''                val y0 = if (ehPvp()) 210f
                    else if (itens.size > 5) 128f else 180f''')
# SELECT fisico tambem nao abre mais a lista
troca('''            pausado && !mostrandoComandos &&
                keyCode == KeyEvent.KEYCODE_BUTTON_SELECT ->
                apertar("comandos")
''', "")

KT.write_text(s, encoding="utf-8")

g = GRADLE.read_text(encoding="utf-8")
assert "versionCode = 244" in g and 'versionName = "0.180.0"' in g
GRADLE.write_text(g.replace("versionCode = 244", "versionCode = 245")
                     .replace('versionName = "0.180.0"', 'versionName = "0.181.0"'),
                  encoding="utf-8")

# ---------- harness de captura: dificuldade entra no caminho ----------
c = CAPTURA.read_text(encoding="utf-8")
velho = '''        quadros(20); tocarBotao("menu1")
        assertEquals("FORMATO", tela())
        quadros(20); tocarBotao("formato1")
        assertEquals("SELECAO", tela())'''
novo = '''        quadros(20); tocarBotao("menu1")
        assertEquals("FORMATO", tela())
        quadros(20); tocarBotao("formato1")
        // 0.168.0+ formato -> DIFICULDADE -> selecao;
        // 0.181.0 foto real da dificuldade limpa tambem
        assertEquals("DIFICULDADE", tela())
        quadros(20)
        run {
            val fotoDif = Bitmap.createBitmap(
                largura, altura, Bitmap.Config.ARGB_8888)
            jogo.draw(Canvas(fotoDif))
            val arqDif = File(saida.removeSuffix(".png") +
                "-dificuldade.png")
            arqDif.parentFile?.mkdirs()
            FileOutputStream(arqDif).use { out ->
                fotoDif.compress(
                    Bitmap.CompressFormat.PNG, 100, out)
            }
            println("CAPTURA_DIFICULDADE ${arqDif.absolutePath}")
        }
        tocarBotao("dif1")
        assertEquals("SELECAO", tela())'''
assert c.count(velho) == 1
CAPTURA.write_text(c.replace(velho, novo), encoding="utf-8")
print("OK 0.181.0 limpo aplicado")
