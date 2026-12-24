#!/usr/bin/env python3
"""Mobile 0.168.0 (Guigo 2026-12-22 19:43-19:48):
1) DIFICULDADE depois de escolher o modo: tela propria apos o
   formato do Arcade/VS CPU e apos Sobrevivencia (vs CPU);
   PvP/Treino/Desafios nao pedem. Mesma var dificuldade 0..2
   das Opcoes, salva na hora; fluxo/save/PvP intactos.
2) FICHAS tecnicas em card (menu FICHAS): card do personagem
   libera ao ZERAR o Arcade jogando com ele (quem entrou em
   campo no time), persistente no save/slots sem relock
   (bitmask cards_desbloqueados + por slot, uniao na leitura;
   save antigo sem a chave = nenhum card, nada inventado).
   Bloqueado: silhueta + ??? sem spoiler. Liberado: ilustracao,
   nome de luta, nome real completo, apelido, estilo,
   golpes/especiais/super e historia resumida pt-BR. Novos com
   ilustracao provisoria marcada (sem rosto inventado).
   Sombra segue liberando apos a 1a zerada (contador intacto).
3) Nomes de luta dos novos definidos pelo Guigo 19:48, exatos:
   Rafael Magrao, Jhonatan Beat Box, Kurtinho Gil, Jao
   Sequela, PV Pvoi (nome real completo fica na ficha).
   Nome interno (save/replay/PvP/mecanica) nao muda: exibicao
   passa por nomeVisivel/nomeCompleto.
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/darknessmetal7/"
                  "guigofighters/MainActivity.kt")
src = open(KT, encoding="utf-8").read()


def troca(velho, novo, n=1):
    global src
    assert src.count(velho) >= n, f"nao achei: {velho[:90]!r}"
    src = src.replace(velho, novo, n)


# ---- telas novas ----
troca("""enum class Tela { SPLASH, INTRO, TITULO, MENU, FORMATO, SELECAO,
    LUTA, OPCOES, CREDITOS, PVP, ATTRACT, PONTUACOES, ENDING,
    CUTSCENE_FINAL, // 0.54.0 cutscene do final do Arcade
    REPLAYS } // 0.83.0 biblioteca de replays""",
      """enum class Tela { SPLASH, INTRO, TITULO, MENU, FORMATO, SELECAO,
    LUTA, OPCOES, CREDITOS, PVP, ATTRACT, PONTUACOES, ENDING,
    CUTSCENE_FINAL, // 0.54.0 cutscene do final do Arcade
    REPLAYS, // 0.83.0 biblioteca de replays
    DIFICULDADE, // 0.168.0 apos escolher modo vs CPU
    FICHAS } // 0.168.0 cards/fichas tecnicas desbloqueaveis""")

# ---- nomes de luta dos novos (Guigo 19:48, exatos) ----
troca('''    LutadorDef("JOÃO", "Zoner técnico · arte provisória",
        apelido = "Sequela, O Agente Seco",
        nomeCompleto = "JOÃO SEQUELA, O AGENTE SECO",''',
      '''    LutadorDef("JOÃO", "Zoner técnico · grunge/geek",
        apelido = "O Agente Seco",
        nomeCompleto = "JÃO SEQUELA",''')
troca('skins = listOf("Provisório · aguardando folha"),\n'
      '        vidaMax = 104f',
      'skins = listOf("Flanela xadrez + fone"),\n'
      '        vidaMax = 104f')
troca('''    LutadorDef("JONATHAN", "Grappler · arte provisória",
        apelido = "Coutinho, O Tanque Trabalhador",
        nomeCompleto = "JONATHAN COUTINHO",''',
      '''    LutadorDef("JONATHAN", "Grappler · beatbox e ritmo",
        apelido = "O Tanque Trabalhador",
        nomeCompleto = "JHONATAN BEAT BOX",''')
troca('skins = listOf("Provisório · aguardando folha"),\n'
      '        vidaMax = 128f',
      'skins = listOf("Colete refletivo + boné"),\n'
      '        vidaMax = 128f')
troca('''    LutadorDef("RAFAEL", "Keepaway · arte provisória",
        apelido = "Nazário, O Magrão Chato",
        nomeCompleto = "RAFAEL NAZARIO",''',
      '''    LutadorDef("RAFAEL", "Keepaway · membros longos",
        apelido = "O Magrão Chato",
        nomeCompleto = "RAFAEL MAGRÃO",''')
troca('skins = listOf("Provisório · aguardando folha"),\n'
      '        vidaMax = 100f, velocidade = 455f',
      'skins = listOf("Cachecol listrado"),\n'
      '        vidaMax = 100f, velocidade = 455f')
troca('''    LutadorDef("GIL", "All-rounder provisório",
        apelido = "Marvila Junior",
        nomeCompleto = "GIL MARVILA JUNIOR",''',
      '''    LutadorDef("GIL", "All-rounder de ritmo · provisório",
        apelido = "Marvila Junior",
        nomeCompleto = "KURTINHO GIL",''')
troca('skins = listOf("Provisório · aguardando folha"),\n'
      '        vidaMax = 108f',
      'skins = listOf("Gorro listrado · provisório"),\n'
      '        vidaMax = 108f')
troca('''    LutadorDef("PV", "Rushdown provisório",
        apelido = "Paulo Vitor",
        nomeCompleto = "PAULO VITOR, O PV",''',
      '''    LutadorDef("PV", "Rushdown veloz · provisório",
        apelido = "Paulo Vitor",
        nomeCompleto = "PV PVOI",''')
troca('skins = listOf("Provisório · aguardando folha"),\n'
      '        vidaMax = 96f, velocidade = 500f',
      'skins = listOf("Faixa vermelha · provisório"),\n'
      '        vidaMax = 96f, velocidade = 500f')

# nome de exibicao (selecao/HUD/VS/vitoria via nomeVisivel)
troca('''    private fun nomeVisivel(def: LutadorDef): String =
        if (def.nome == "ASSOMBRADO") "SOMBRA"
        else def.nome''',
      '''    /** Nome de luta na tela. Interno (save/replay/PvP/
     *  mecanica) nao muda; novos com o nome definido pelo
     *  Guigo em 2026-12-22 19:48, exatamente como ele falou. */
    private fun nomeVisivel(def: LutadorDef): String =
        when (def.nome) {
            "ASSOMBRADO" -> "SOMBRA"
            "JOÃO" -> "JÃO SEQUELA"
            "JONATHAN" -> "JHONATAN BEAT BOX"
            "RAFAEL" -> "RAFAEL MAGRÃO"
            "GIL" -> "KURTINHO GIL"
            "PV" -> "PV PVOI"
            else -> def.nome
        }''')

# supers com os nomes novos
troca('"JONATHAN" -> "TURNO COMPLETO"',
      '"JONATHAN" -> "TURNO NO BEAT"')
troca('"GIL" -> "MARVILA TOTAL"', '"GIL" -> "KURTINHO TOTAL"')
troca('"PV" -> "PV NO TALO"', '"PV" -> "PVOI NO TALO"')

# finais com os nomes novos (nome real segue na ficha)
troca('"João Sequela, o Agente Seco, diagnosticou"',
      '"Jão Sequela, o Agente Seco, diagnosticou"')
troca('"Jonathan Coutinho trabalhou o turno todo:"',
      '"Jhonatan Beat Box trabalhou o turno todo,"')
troca('"abraço de obra, ombro sem mimimi e a"',
      '"no beat: abraço de obra, ombro sem mimimi"')
troca('"Rafael Nazário cutucou de longe, com os"',
      '"Rafael Magrão cutucou de longe, com os"')
troca('"Gil Marvila Junior entrou no ritmo da"',
      '"Kurtinho Gil entrou no ritmo da"')
troca('"Marvila total, vitória de todo mundo.")',
      '"Kurtinho total, vitória de todo mundo.")')
troca('"Paulo Vitor, o PV, acelerou do começo"',
      '"PV Pvoi acelerou do começo"')
troca('"PV no talo, sem tirar o pé:"',
      '"Pvoi no talo, sem tirar o pé:"')

# ---- menu: FICHAS apos PONTUACOES ----
troca('''        "suas lutas guardadas", "recordes",
        "tempo, som e jogo salvo", "quem fez o jogo")''',
      '''        "suas lutas guardadas", "recordes",
        "cards de quem você zerou",
        "tempo, som e jogo salvo", "quem fez o jogo")''')
troca("private val iconesMenu = intArrayOf(0, 1, 2, 10,\n"
      "        11, 9, 3, 4, 5) // canonico: REPLAYS 6o item",
      "private val iconesMenu = intArrayOf(0, 1, 2, 10,\n"
      "        11, 9, 3, 12, 4, 5) // 0.168.0 FICHAS = 12")
troca('''    private val opcoesMenu = listOf("ARCADE", "VS",
        "TREINO", "DESAFIOS", "SOBREVIVÊNCIA",
        "REPLAYS", "PONTUAÇÕES", "OPÇÕES",
        "CRÉDITOS")''',
      '''    private val opcoesMenu = listOf("ARCADE", "VS",
        "TREINO", "DESAFIOS", "SOBREVIVÊNCIA",
        "REPLAYS", "PONTUAÇÕES", "FICHAS", "OPÇÕES",
        "CRÉDITOS")''')
troca('''        val passoMenu = when {
            itensMenu.size > 8 -> 36f''',
      '''        val passoMenu = when {
            itensMenu.size > 9 -> 32f
            itensMenu.size > 8 -> 36f''')
troca('''        val yMenu0 = when {
            itensMenu.size > 8 -> 188f''',
      '''        val yMenu0 = when {
            itensMenu.size > 9 -> 182f
            itensMenu.size > 8 -> 188f''')
troca('''        val alturaMenu = when {
            itensMenu.size > 8 -> 31f''',
      '''        val alturaMenu = when {
            itensMenu.size > 9 -> 28f
            itensMenu.size > 8 -> 31f''')
troca("val itensMenu = opcoesMenu // canonico 9 fixos",
      "val itensMenu = opcoesMenu // 0.168.0: 10 com FICHAS")
troca("val itens = opcoesMenu // canonico 9 fixos",
      "val itens = opcoesMenu // 0.168.0: 10 com FICHAS")

# icone 12 = card/ficha
troca('''            1 -> for (lado in 0..1) {''',
      '''            12 -> { // card/ficha tecnica
                retTemp.set(cx - 11f * esc, cy - 15f * esc,
                    cx + 11f * esc, cy + 15f * esc)
                c.drawRoundRect(retTemp, 3f, 3f, p)
                c.drawLine(cx - 6f * esc, cy - 8f * esc,
                    cx + 6f * esc, cy - 8f * esc, p)
                c.drawLine(cx - 6f * esc, cy - 1f * esc,
                    cx + 6f * esc, cy - 1f * esc, p)
                c.drawLine(cx - 6f * esc, cy + 6f * esc,
                    cx + 2f * esc, cy + 6f * esc, p)
            }
            1 -> for (lado in 0..1) {''')

# ---- estado: dificuldade pendente + cards ----
troca("    private var dificuldade = 1   // 0 facil, 1 normal, 2 dificil",
      """    private var dificuldade = 1   // 0 facil, 1 normal, 2 dificil
    // 0.168.0 tela de dificuldade apos escolher o modo vs CPU:
    // 0 = Arcade (veio do formato), 1 = VS CPU, 2 = Sobrevivencia
    private var dificuldadeDestino = 0""")
troca("""    private val slotsZeradas = IntArray(3)
    private val slotsSalvoEm = LongArray(3)""",
      """    private val slotsZeradas = IntArray(3)
    private val slotsSalvoEm = LongArray(3)
    // 0.168.0 FICHAS/cards: bitmask por indice do lutador.
    // Libera ao zerar o Arcade jogando com ele; global + por
    // slot, uniao na leitura = nunca relocka. Save antigo sem
    // a chave comeca zerado (nada inventado na migracao)
    private var cardsDesbloqueados = 0
    private val slotsCards = IntArray(3)
    private var cardsNovosAgora = listOf<Int>()
    private var fichaPos = 0 // posicao na grade das fichas
    private var fichaDetalhe = false""")

# ---- leitura do save (migracao) ----
troca("""            jogoSalvoZeradas = max(jogoSalvoZeradas,
                slotsZeradas.maxOrNull() ?: 0)""",
      """            jogoSalvoZeradas = max(jogoSalvoZeradas,
                slotsZeradas.maxOrNull() ?: 0)
            // 0.168.0 cards: global e por slot; vale a UNIAO
            // (carregar slot vazio/antigo nunca relocka card)
            cardsDesbloqueados = lerInt(
                "cards_desbloqueados", 0)
                .coerceIn(0, (1 shl LUTADORES.size) - 1)
            for (i in 0..2) {
                slotsCards[i] = lerInt(
                    "jogo_salvo_slot${i + 1}_cards", 0)
                    .coerceIn(0, (1 shl LUTADORES.size) - 1)
                cardsDesbloqueados =
                    cardsDesbloqueados or slotsCards[i]
            }""")

# ---- gravacao do save ----
troca("""                .putInt("jogo_salvo_slot" +
                    "${slotAtivo + 1}_zeradas",
                    slotsZeradas[slotAtivo])
                .putInt("jogo_salvo_slot_ativo",
                    slotAtivo)
                .commit()""",
      """                .putInt("jogo_salvo_slot" +
                    "${slotAtivo + 1}_zeradas",
                    slotsZeradas[slotAtivo])
                .putInt("cards_desbloqueados",
                    cardsDesbloqueados)
                .putInt("jogo_salvo_slot" +
                    "${slotAtivo + 1}_cards",
                    slotsCards[slotAtivo])
                .putInt("jogo_salvo_slot_ativo",
                    slotAtivo)
                .commit()""")
troca("""            for (i in 0..2) {
                editor.putInt("jogo_salvo_slot" +
                    "${i + 1}_zeradas", slotsZeradas[i])
                editor.putLong("jogo_salvo_slot" +
                    "${i + 1}_em", slotsSalvoEm[i])
            }""",
      """            editor.putInt("cards_desbloqueados",
                cardsDesbloqueados)
            for (i in 0..2) {
                editor.putInt("jogo_salvo_slot" +
                    "${i + 1}_zeradas", slotsZeradas[i])
                editor.putLong("jogo_salvo_slot" +
                    "${i + 1}_em", slotsSalvoEm[i])
                editor.putInt("jogo_salvo_slot" +
                    "${i + 1}_cards", slotsCards[i])
            }""")

# ---- desbloqueio ao zerar (quem entrou em campo) ----
troca("""                slotsZeradas[slotAtivo] =
                    (slotsZeradas[slotAtivo] + 1)
                        .coerceAtMost(999999)
                salvarZeradas()""",
      """                slotsZeradas[slotAtivo] =
                    (slotsZeradas[slotAtivo] + 1)
                        .coerceAtMost(999999)
                // 0.168.0 FICHA/card de quem zerou jogando:
                // libera pra quem entrou em campo no time
                // (1v1 = ele; time = quem lutou), na mesma
                // escrita sincrona da zerada, sem relock
                val novosCards = mutableListOf<Int>()
                for (idxCard in equipeJogador.take(
                        idxEquipeJogador + 1)) {
                    val bit = 1 shl idxCard
                    if (cardsDesbloqueados and bit == 0)
                        novosCards.add(idxCard)
                    cardsDesbloqueados =
                        cardsDesbloqueados or bit
                    slotsCards[slotAtivo] =
                        slotsCards[slotAtivo] or bit
                }
                cardsNovosAgora = novosCards
                salvarZeradas()""")
# campanha nova limpa o aviso de card novo
troca("""            zeradaContadaNestaCampanha = false
            sombraDesbloqueadoAgora = false""",
      """            zeradaContadaNestaCampanha = false
            sombraDesbloqueadoAgora = false
            cardsNovosAgora = emptyList()""")

# aviso no final
troca("""        texto(c, if (sombraDesbloqueadoAgora)
            "🔓 SOMBRA LIBERADO! Agora ele é jogável."
            else "Arcade zerado: $arcadeZeradas " +
                if (arcadeZeradas == 1) "vez" else "vezes",""",
      """        texto(c, when {
            cardsNovosAgora.isNotEmpty() ->
                "🃏 FICHA LIBERADA: " + cardsNovosAgora
                    .joinToString(" · ") {
                        nomeVisivelIdx(it) } +
                    " (menu FICHAS)"
            sombraDesbloqueadoAgora ->
                "🔓 SOMBRA LIBERADO! Agora ele é jogável."
            else -> "Arcade zerado: $arcadeZeradas " +
                if (arcadeZeradas == 1) "vez" else "vezes"
            },""")

# ---- fluxo: menu/formato -> dificuldade -> selecao ----
troca("""                        "menu4" -> {
                            // 0.78.0 Sobrevivencia: 1
                            // contra 1 sem formato,
                            // direto pra selecao
                            desafiosAtivo = false
                            sobrevivenciaAtivo = true
                            formatoN = 1
                            modo = Modo.ARCADE
                            prepararSelecao()
                        }""",
      """                        "menu4" -> {
                            // 0.78.0 Sobrevivencia: 1
                            // contra 1 sem formato.
                            // 0.168.0 dificuldade depois
                            // do modo, antes da selecao
                            desafiosAtivo = false
                            sobrevivenciaAtivo = true
                            formatoN = 1
                            modo = Modo.ARCADE
                            dificuldadeDestino = 2
                            tela = Tela.DIFICULDADE
                        }""")
troca("""                        "menu7" -> {
                            opcoesDeLuta = false
                            paginaOpcoes = 0
                            tela = Tela.OPCOES
                        }
                        "menu8" -> tela = Tela.CREDITOS""",
      """                        "menu7" -> {
                            // 0.168.0 galeria de fichas/cards
                            fichaDetalhe = false
                            tela = Tela.FICHAS
                        }
                        "menu8" -> {
                            opcoesDeLuta = false
                            paginaOpcoes = 0
                            tela = Tela.OPCOES
                        }
                        "menu9" -> tela = Tela.CREDITOS""")
troca("""                        when {
                            formatoParaArcade -> {
                                modo = Modo.ARCADE
                                prepararSelecao()
                            }
                            vsContraJogador -> {
                                modo = Modo.PVP
                                pvpEtapa = 0
                                tela = Tela.PVP
                            }
                            else -> {
                                modo = Modo.VERSUS
                                prepararSelecao()
                            }
                        }""",
      """                        when {
                            formatoParaArcade -> {
                                // 0.168.0 dificuldade depois
                                // do modo/formato (vs CPU)
                                modo = Modo.ARCADE
                                dificuldadeDestino = 0
                                tela = Tela.DIFICULDADE
                            }
                            vsContraJogador -> {
                                // PvP: sem dificuldade
                                modo = Modo.PVP
                                pvpEtapa = 0
                                tela = Tela.PVP
                            }
                            else -> {
                                modo = Modo.VERSUS
                                dificuldadeDestino = 1
                                tela = Tela.DIFICULDADE
                            }
                        }""")

# apertar: telas novas (antes de Tela.PVP no when)
troca("""            Tela.PVP -> {
                somMenu(if (nome == "pvpVoltar" ||""",
      """            Tela.DIFICULDADE -> {
                when {
                    nome.startsWith("dif") -> {
                        dificuldade = nome.removePrefix("dif")
                            .toIntOrNull()?.coerceIn(0, 2)
                            ?: dificuldade
                        salvarOpcoes()
                        somMenu("confirmar")
                        prepararSelecao()
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        tela = if (dificuldadeDestino == 2)
                            Tela.MENU else Tela.FORMATO
                    }
                }
            }
            Tela.FICHAS -> {
                when {
                    nome.startsWith("ficha") -> {
                        fichaPos = nome.removePrefix("ficha")
                            .toIntOrNull()?.coerceIn(0,
                                ORDEM_SELECAO.size - 1)
                            ?: fichaPos
                        fichaDetalhe = true
                        somMenu("confirmar")
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        if (fichaDetalhe) fichaDetalhe = false
                        else tela = Tela.MENU
                    }
                }
            }
            Tela.PVP -> {
                somMenu(if (nome == "pvpVoltar" ||""")

# dispatch de desenho + acessibilidade
troca("            Tela.REPLAYS -> desenharBibliotecaReplays(canvas)",
      """            Tela.REPLAYS -> desenharBibliotecaReplays(canvas)
            Tela.DIFICULDADE -> desenharDificuldade(canvas)
            Tela.FICHAS -> desenharFichas(canvas)""")
troca('''        Tela.CREDITOS -> "Créditos"''',
      '''        Tela.CREDITOS -> "Créditos"
        Tela.DIFICULDADE -> "Escolha a dificuldade: " +
            listOf("fácil", "normal", "difícil")[dificuldade]
        Tela.FICHAS -> "Fichas técnicas: " +
            "${Integer.bitCount(cardsDesbloqueados)} de " +
            "${LUTADORES.size} cards liberados"''')

# ---- telas novas + dados da ficha (antes de desenharFormato) ----
telas = '''
    /** 0.168.0 DIFICULDADE depois de escolher o modo (Guigo
     *  2026-12-22): Arcade/VS CPU apos o formato e
     *  Sobrevivencia direto do menu. Mesma dificuldade 0..2
     *  das Opcoes (sincronizada e salva na hora); PvP, Treino
     *  e Desafios nao passam aqui. */
    private fun desenharDificuldade(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        val modoTxt = when (dificuldadeDestino) {
            0 -> "ARCADE"
            1 -> "VS CPU"
            else -> "SOBREVIVÊNCIA"
        }
        cabecalhoMenu(c, "DIFICULDADE",
            "$modoTxt · escolha o quanto a CPU aperta")
        val nomes = listOf("FÁCIL", "NORMAL", "DIFÍCIL")
        val desc = listOf(
            "pra aprender os golpes sem apanhar muito",
            "o jogo do jeito que ele foi pensado",
            "CPU lê seus golpes e pune os erros")
        for (i in 0..2) {
            val x0 = 52f + i * 296f
            val destaque = i == dificuldade
            val sobe = (1f - entradaMenu(i * 0.09f)) * 30f
            val topo = 150f - (if (destaque) 7f else 0f) + sobe
            botoes["dif$i"] = RectF(x0, 140f, x0 + 272f, 400f)
            painelInclinado(c, x0, topo, x0 + 272f, 400f + sobe,
                destaque, 22f)
            textoInclinado(c, nomes[i], x0 + 136f, topo + 62f,
                40f, Color.WHITE)
            // estrelas do nivel
            for (k in 0..2)
                texto(c, if (k <= i) "★" else "☆",
                    x0 + 136f + (k - 1) * 44f, topo + 116f, 34f,
                    if (k <= i) Color.rgb(250, 204, 21)
                    else Color.rgb(120, 110, 150))
            val palavras = desc[i].split(" ")
            var linha = ""; var ly = topo + 162f
            for (palavra in palavras) {
                if ((linha + " " + palavra).length > 24) {
                    texto(c, linha, x0 + 136f, ly, 16f,
                        Color.rgb(200, 180, 230),
                        negrito = false)
                    ly += 24f; linha = palavra
                } else linha = if (linha.isEmpty()) palavra
                    else "$linha $palavra"
            }
            if (linha.isNotEmpty())
                texto(c, linha, x0 + 136f, ly, 16f,
                    Color.rgb(200, 180, 230), negrito = false)
            if (destaque)
                texto(c, "atual nas Opções", x0 + 136f,
                    386f + sobe, 14f, Color.rgb(134, 239, 172),
                    negrito = false)
        }
        botaoVoltarMenu(c, "voltar", 480f, 495f)
    }

    /** 0.168.0 dados da ficha tecnica: nome real completo,
     *  estilo e golpes. Historia resumida reaproveita o final
     *  do personagem (textosEnding). */
    private fun fichaDados(idx: Int):
            Triple<String, String, List<String>> =
        when (LUTADORES[idx].nome) {
            "DARKNESS" -> Triple("Guilherme Ferreira (Guigo)",
                "Garras das trevas · rushdown sombrio",
                listOf("Garra Cruzada", "Garra Baixa",
                    "Gancho Ascendente", "Teleporte Sombrio"))
            "BATUTA" -> Triple("Rodolpho Motta",
                "Força bruta · death metal punk",
                listOf("Soco Pesado", "Ombrada com Armadura",
                    "Agarrão Forte", "Punho Sísmico"))
            "NUSCAS" -> Triple("Lucas Arveres",
                "Giro rápido · samambaia",
                listOf("Chute Rodado", "Giro Troca-Lado",
                    "Giro Avançando", "Recuo Girando"))
            "PIU" -> Triple("Victor Saga",
                "Esforçado · rap bobo",
                listOf("Chute Rodado Esforçado",
                    "Crítico Atrapalhado", "Tropeço na Recuperação",
                    "Quack do Nada"))
            "MUSHI" -> Triple("Daniel Sales",
                "Judô · talento e drama",
                listOf("Agarrão de Judô", "Projeção Pesada",
                    "Contra-Ataque de Agarrão", "Palma do Drama"))
            "ALEX" -> Triple("Alex Freire",
                "Preciso · dramático",
                listOf("Avanço Baixo", "Sumiço Curto",
                    "Corte pelas Costas", "Soco Preciso"))
            "ASSOMBRADO" -> Triple("O Sombra, o Chefão",
                "Sombra que copia o estilo dos outros",
                listOf("Copia qualquer lutador",
                    "Versão das trevas, olhos vermelhos",
                    "Golpes do estilo copiado"))
            "JOÃO" -> Triple("João Monteiro",
                "Zoner técnico · grunge/geek de PC",
                listOf("Diagnóstico Seco", "Upgrade Forçado",
                    "Sem Mimimi Técnico"))
            "JONATHAN" -> Triple("Jonathan Coutinho",
                "Grappler pesado · beatbox e ritmo",
                listOf("Abraço de Obra", "Ombro Sem Mimimi",
                    "Pisada de Pai", "Beat Box no Turno"))
            "RAFAEL" -> Triple("Rafael Nazario",
                "Keepaway · membros longos",
                listOf("Cutucada Infinita", "Perna de Compasso",
                    "Fala Mais"))
            "GIL" -> Triple("Gil Marvila Junior",
                "All-rounder de ritmo (provisório)",
                listOf("Passo da Marvila", "Subida Limpa",
                    "Virada de Ritmo"))
            else -> Triple("Paulo Vitor",
                "Rushdown veloz (provisório)",
                listOf("PV Acelerado", "Troca de Marcha",
                    "Corte de PV"))
        }

    private fun cardLiberado(idx: Int): Boolean =
        cardsDesbloqueados and (1 shl idx) != 0

    /** 0.168.0 FICHAS: galeria de cards. Bloqueado = silhueta
     *  + ??? sem spoiler; liberado ao zerar o Arcade com o
     *  personagem. Toque abre a ficha tecnica completa. */
    private fun desenharFichas(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        if (fichaDetalhe) {
            desenharFichaDetalhe(c)
            return
        }
        cabecalhoMenu(c, "FICHAS",
            "zere o Arcade com o personagem pra liberar o " +
            "card dele · ${Integer.bitCount(cardsDesbloqueados)}" +
            " de ${LUTADORES.size} liberados")
        for ((pos, idx) in ORDEM_SELECAO.withIndex()) {
            val col = pos % 6; val lin = pos / 6
            val x0 = 40f + col * 148f; val y0 = 138f + lin * 178f
            val r = RectF(x0, y0, x0 + 136f, y0 + 166f)
            botoes["ficha$pos"] = r
            val liberado = cardLiberado(idx)
            painelInclinado(c, r.left, r.top, r.right, r.bottom,
                liberado, 14f)
            desenharIlustracaoCard(c, idx,
                RectF(r.left + 8f, r.top + 6f, r.right - 8f,
                    r.bottom - 34f), liberado)
            texto(c, if (liberado) nomeVisivelIdx(idx)
                else "???", r.centerX(), r.bottom - 12f,
                if (liberado && nomeVisivelIdx(idx).length > 13)
                    13f else 16f,
                if (liberado) Color.WHITE
                else Color.rgb(150, 140, 180))
        }
        botaoVoltarMenu(c, "voltar", 480f, 515f)
    }

    /** Ilustracao do card: sprite idle inteiro; bloqueado vira
     *  silhueta escura (sem spoiler de rosto/roupa). */
    private fun desenharIlustracaoCard(c: Canvas, idx: Int,
            r: RectF, liberado: Boolean) {
        val def = LUTADORES[idx]
        val bmp = obterSprite(def, 1, "idle") ?: return
        val alt = r.height()
        val larg = alt * bmp.width / bmp.height
        val dst = RectF(r.centerX() - larg / 2f, r.bottom - alt,
            r.centerX() + larg / 2f, r.bottom)
        p.isFilterBitmap = true
        p.colorFilter = if (liberado) null
            else ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, 26f,
                0f, 0f, 0f, 0f, 14f,
                0f, 0f, 0f, 0f, 48f,
                0f, 0f, 0f, 1f, 0f)))
        c.drawBitmap(bmp, null, dst, p)
        p.colorFilter = null
        p.isFilterBitmap = false
    }

    private fun desenharFichaDetalhe(c: Canvas) {
        val idx = ORDEM_SELECAO[fichaPos.coerceIn(
            ORDEM_SELECAO.indices)]
        val def = LUTADORES[idx]
        val liberado = cardLiberado(idx)
        cabecalhoMenu(c, "FICHA TÉCNICA",
            if (liberado) "card liberado · zerou o Arcade com ele"
            else "card bloqueado")
        // card grande a esquerda
        painelInclinado(c, 52f, 138f, 372f, 478f, liberado, 20f)
        desenharIlustracaoCard(c, idx,
            RectF(68f, 150f, 356f, 424f), liberado)
        texto(c, if (liberado) nomeVisivel(def) else "???",
            212f, 458f, 26f,
            if (liberado) Color.WHITE
            else Color.rgb(150, 140, 180))
        if (!liberado) {
            texto(c, "🔒 Zere o Arcade jogando com", 640f, 240f,
                24f, Color.WHITE)
            texto(c, "este personagem pra liberar", 640f, 276f,
                24f, Color.WHITE)
            texto(c, "a ficha técnica dele.", 640f, 312f, 24f,
                Color.WHITE)
            texto(c, "Sem spoiler: nome, golpes e história",
                640f, 356f, 17f, Color.rgb(200, 180, 230),
                negrito = false)
            texto(c, "só aparecem depois da zerada.", 640f,
                382f, 17f, Color.rgb(200, 180, 230),
                negrito = false)
            botaoVoltarMenu(c, "voltar", 640f, 495f)
            return
        }
        val (nomeReal, estilo, golpes) = fichaDados(idx)
        var y = 162f
        fun linhaFicha(rotulo: String, valor: String,
                tam: Float = 19f) {
            texto(c, rotulo, 412f, y, 14f,
                Color.rgb(250, 204, 21), Paint.Align.LEFT)
            texto(c, valor, 412f, y + 22f, tam, Color.WHITE,
                Paint.Align.LEFT, negrito = tam > 19f)
            y += 46f
        }
        linhaFicha("NOME DE LUTA", nomeVisivel(def), 27f)
        linhaFicha("NOME REAL", nomeReal)
        linhaFicha("APELIDO", def.apelido)
        linhaFicha("ESTILO", estilo)
        texto(c, "GOLPES E ESPECIAIS", 412f, y, 14f,
            Color.rgb(250, 204, 21), Paint.Align.LEFT)
        y += 24f
        for (golpe in golpes) {
            texto(c, "• $golpe", 412f, y, 17f, Color.WHITE,
                Paint.Align.LEFT, negrito = false)
            y += 22f
        }
        texto(c, "SUPER: " + nomeSuper(def), 412f, y + 2f, 19f,
            Color.rgb(134, 239, 172), Paint.Align.LEFT)
        val historia = textosEnding(idx).firstOrNull()
        if (historia != null)
            texto(c, historia, 412f, y + 26f, 14f,
                Color.rgb(230, 220, 250), Paint.Align.LEFT,
                negrito = false)
        if (ehNovoLutador(def.nome))
            texto(c, "ilustração provisória · rosto aguardando " +
                "folha aprovada", 212f, 500f, 13f,
                Color.rgb(252, 211, 77), negrito = false)
        botaoVoltarMenu(c, "voltar", 640f, 515f)
    }

'''
troca("    private fun desenharFormato(c: Canvas) {",
      telas + "    private fun desenharFormato(c: Canvas) {")

# versao
troca('private val VERSAO_JOGO = "0.167.0"',
      'private val VERSAO_JOGO = "0.168.0"')

open(KT, "w", encoding="utf-8").write(src)
print("patch dificuldade/fichas/nomes aplicado")
