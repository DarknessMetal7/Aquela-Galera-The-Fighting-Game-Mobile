#!/usr/bin/env python3
"""Foco do Guigo 2026-12-22: so Darkness jogavel, Batuta
animado e Sombra chefao como oponentes na Usina; os
outros ficam visiveis na selecao como EM BREVE (DLC),
sem apagar ninguem. Arcade: Darkness x Batuta -> Sombra.
Mecanicas/animações existentes reaproveitadas."""
from pathlib import Path
import sys
KT = Path(__file__).resolve().parent.parent / \
    "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
s = KT.read_text(); falhas = []
def troca(a, b, nome, vezes=1):
    global s
    if s.count(a) != vezes:
        falhas.append(f"{nome}: {s.count(a)} != {vezes}"); return
    s = s.replace(a, b)

troca("""val ASSOMBRADO_IDX by lazy { LUTADORES.indexOfFirst { it.nome == "ASSOMBRADO" } }""",
"""val ASSOMBRADO_IDX by lazy { LUTADORES.indexOfFirst { it.nome == "ASSOMBRADO" } }

/** Foco 2026-12-22 (Guigo): so o Darkness jogavel agora;
 *  Batuta animado e o chefao Sombra sao os oponentes;
 *  os outros esperam como DLC, sem apagar ninguem. */
val BATUTA_IDX by lazy { LUTADORES.indexOfFirst { it.nome == "BATUTA" } }
fun ehFocoDlc(idx: Int): Boolean =
    idx != DARKNESS_IDX && idx != BATUTA_IDX &&
        idx != ASSOMBRADO_IDX""", "constantes foco")

# Sombra oponente liberado pra testar contra (nao jogavel)
troca("""    private fun sombraBloqueadoIdx(idx: Int):
            Boolean = idx == ASSOMBRADO_IDX &&
        !sombraLiberado()""",
"""    // Foco 2026-12-22: Sombra e o chefao pra testar
    // contra, liberado como oponente; jogavel so o
    // Darkness (trava na selecao, nao aqui).
    private fun sombraBloqueadoIdx(idx: Int):
            Boolean = false""", "sombra oponente")

# Arcade curto: Batuta -> Sombra chefao
import re
m = re.search(r"    private fun montarEscadaArcade\(\) \{.*?\n    \}\n", s, re.S)
if not m: falhas.append("montarEscadaArcade nao achei")
else:
    s = s[:m.start()] + """    private fun montarEscadaArcade() {
        // Foco 2026-12-22: Arcade direto igual ao video --
        // Darkness x Batuta e depois o chefao Sombra
        // (etapa final existente). Outros = DLC depois.
        arcadeOponentes = listOf(BATUTA_IDX)
        arcadeTimesCpu = listOf(listOf(BATUTA_IDX))
        arcadeEtapa = 0
        chefeAtivo = false
    }
""" + s[m.end():]

troca("""            sobrevivenciaFila.addAll(
                INDICES_JOGAVEIS.shuffled())
            sobrevivenciaFila.add(ASSOMBRADO_IDX)""",
"""            // Foco: Batuta e Sombra alternando
            sobrevivenciaFila.addAll(
                listOf(BATUTA_IDX, ASSOMBRADO_IDX))""", "sobrevivencia foco")

# Usina e o palco do foco (chefao incluso)
troca("if (modo == Modo.ARCADE && chefeAtivo) return 3",
      "if (modo == Modo.ARCADE && chefeAtivo) return 2 // chefao na Usina (foco)", "chefao usina")
troca("""        if (sobrevivenciaAtivo && modo == Modo.ARCADE)
            return if (sobrevivenciaVitorias % 2 == 0) 4 else 2
        if (modo == Modo.ARCADE &&
            arcadeEtapa == arcadeTimesCpu.size - 1)
            return 4
        return listOf(1, 2, 4).random()""",
"""        // Foco 2026-12-22: apresentacao na Usina do Metal
        return 2""", "palco usina")

# Selecao preparada no foco, 1v1
troca("""        selFase = 0
        equipeJogador.clear(); equipeSkinsJogador.clear()
        equipeCpu.clear(); equipeSkinsCpu.clear()
        idxEquipeJogador = 0; idxEquipeCpu = 0
        equipeVencedora = -1
        selCpu = outroLutador(selJogador)""",
"""        selFase = 0
        formatoN = 1 // foco: 1 VS 1 Darkness x oponente
        equipeJogador.clear(); equipeSkinsJogador.clear()
        equipeCpu.clear(); equipeSkinsCpu.clear()
        idxEquipeJogador = 0; idxEquipeCpu = 0
        equipeVencedora = -1
        selJogador = DARKNESS_IDX
        selCpu = BATUTA_IDX""", "preparar selecao foco")

# sincronizar: arcade mostra Batuta, treino boneco do foco
troca("""        if (modo == Modo.ARCADE) {
            // Silhueta da direita: um amigo fora do seu time
            selCpu = INDICES_JOGAVEIS.firstOrNull {
                it != selJogador && it !in equipeJogador
            } ?: outroLutadorLivre(selJogador)
        } else if (modo == Modo.TREINO &&
            (selCpu == selJogador ||
                sombraBloqueadoIdx(selCpu))) {
            // 0.152.0 boneco do treino tambem nao e o
            // Sombra bloqueado
            selCpu = outroLutadorLivre(selJogador)
        }""",
"""        if (modo == Modo.ARCADE) {
            selCpu = if (sobrevivenciaAtivo)
                sobrevivenciaOponente else BATUTA_IDX
        } else if (modo == Modo.TREINO &&
            selCpu !in listOf(BATUTA_IDX, ASSOMBRADO_IDX)) {
            selCpu = BATUTA_IDX
        }""", "sincronizar foco")

# trocar boneco do treino: Batuta <-> Sombra
troca("""                    nome == "trocarCpu" -> {
                        // 0.152.0 boneco pula o bloqueado
                        do { selCpu =
                            outroLutadorLivre(selCpu)
                        } while (selCpu == selJogador)
                        somMenu("mover")
                    }""",
"""                    nome == "trocarCpu" -> {
                        // Foco: boneco Batuta <-> Sombra
                        selCpu = if (selCpu == BATUTA_IDX)
                            ASSOMBRADO_IDX else BATUTA_IDX
                        somMenu("mover")
                    }""", "trocar cpu foco")

# toque na grade: DLC nao seleciona; jogador so Darkness;
# CPU so Batuta/Sombra
troca("""                    nome.startsWith("lutador") -> {
                        val indice = nome.removePrefix("lutador").toInt()""",
"""                    nome.startsWith("lutador") -> {
                        val indice = nome.removePrefix("lutador").toInt()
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
                        }""", "toque grade foco")

# roleta so dentro do foco
troca("""                val sorteado = LUTADORES.indices
                    .filter { it !in timeEmMontagem() &&
                        !sombraBloqueadoIdx(it) }
                    .random()""",
"""                val sorteado = (if (escolhendoCpu())
                    listOf(BATUTA_IDX, ASSOMBRADO_IDX)
                    else listOf(DARKNESS_IDX)).random()""", "roleta foco")
troca("""                if (escolhendoCpu())
                    selCpu = outroLutadorLivre(selCpu)
                else selJogador =
                    outroLutadorLivre(selJogador)""",
"""                if (escolhendoCpu())
                    selCpu = if (selCpu == BATUTA_IDX)
                        ASSOMBRADO_IDX else BATUTA_IDX
                else selJogador = DARKNESS_IDX""", "roleta giro foco")

# attract: Darkness x Batuta na Usina
troca("""        val candidatos = INDICES_JOGAVEIS.filter {
            it !in attractUltimaDupla }
        val dupla = candidatos.shuffled().take(2)""",
"""        // Foco: demo e Darkness x Batuta (video)
        val dupla = listOf(DARKNESS_IDX, BATUTA_IDX)""", "attract foco")
troca("""        cenarioOpcao = listOf(1, 2, 4).filter {
            it != attractUltimoCenario }.random()""",
"""        cenarioOpcao = 2 // Usina do Metal""", "attract usina")

# ---- apresentacao da selecao ----
troca("""        val silhuetaDir = modo == Modo.ARCADE ||
            (modo == Modo.VERSUS && selFase == 0)""",
"""        val silhuetaDir = modo == Modo.VERSUS && selFase == 0""",
      "selecao mostra batuta")
troca("""        texto(c, "Arcade zerado: $arcadeZeradas " +
            (if (arcadeZeradas == 1) "vez" else "vezes") +
            if (sombraLiberado())
                " · SOMBRA jogável liberado"
            else " · SOMBRA bloqueado: zere o Arcade",
            480f, 124f, 14f, Color.rgb(200, 180, 230),
            negrito = false)""",
"""        texto(c, "DARKNESS jogável · BATUTA e SOMBRA " +
            "oponentes · outros em breve (DLC)",
            480f, 124f, 14f, Color.rgb(200, 180, 230),
            negrito = false)""", "selecao foco texto")
# celulas DLC apagadas com selo; oponentes com selo
troca("""                    if (sombraBloqueadoIdx(indice)) {
                        // 0.152.0 celula do Sombra travada
                        p.color = Color.argb(150, 0, 0, 0)
                        c.drawRect(r, p)
                        texto(c, "🔒", r.centerX(),
                            r.centerY() + 9f, 22f,
                            Color.rgb(250, 204, 21))
                    }""",
"""                    if (ehFocoDlc(indice)) {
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
                    }""", "celulas foco")
troca("""            selecaoBloqueioAvisoT > 0f || cursorBloqueado ->
                "🔒 SOMBRA bloqueado: zere o Arcade " +
                    "pra liberar ele!\"""",
"""            selecaoBloqueioAvisoT > 0f || cursorBloqueado ->
                "EM BREVE (DLC): agora só DARKNESS " +
                    "jogável, BATUTA e SOMBRA oponentes\"""",
      "aviso foco")
troca('''            "Darkness penúltimo · Sombra chefão"''',
      '''            "Batuta primeiro · Sombra chefão"''', "texto escada foco")
troca('''                "times da escada + chefão no final"''',
      '''                "Batuta e depois o chefão Sombra"''', "texto arcade foco")

# menus descrevem o foco
troca('''        "1v1 · 2v2 · 3v3 + chefão", "CPU ou jogador",''',
      '''        "Darkness × Batuta → Sombra chefão", "Batuta ou Sombra na Usina",''',
      "menu foco desc")

if falhas:
    print("FALHAS:"); [print(" -", f) for f in falhas]; sys.exit(1)
KT.write_text(s); print("OK foco Darkness+Batuta+Sombra")
