#!/usr/bin/env python3
"""Aplica 0.169.0: cards viráveis estilo folha nas FICHAS.

Frente = foto/ilustração do personagem (sprite idle já
existente/aprovado; novos provisórios sem rosto inventado,
com aviso). Toque no card grande gira animado (~0,45s,
scaleX = |cos| com troca de lado no meio) pro verso com as
informações; toque de novo gira de volta pra frente.
Galeria FICHAS e desbloqueio ao zerar o Arcade (bitmask
global + por slot) intocados. Bloqueado também vira, mas o
verso dele é só o cadeado, sem spoiler.

Uso: python3 tools/aplicar_cards_virar_2026_12_22.py
(backup prévio em tools/MainActivity-antes-cards-virar-*.bak)
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
README = os.path.join(RAIZ, "README.md")


def trocar(src, velho, novo, rotulo):
    n = src.count(velho)
    assert n == 1, f"{rotulo}: achei {n} ocorrências, esperado 1"
    print("OK  " + rotulo)
    return src.replace(velho, novo)


src = open(KT, encoding="utf-8").read()

# 1) versão exibida
src = trocar(src, 'private val VERSAO_JOGO = "0.168.1"',
             'private val VERSAO_JOGO = "0.169.0"', "versão exibida")

# 2) estado do giro do card
src = trocar(src, """    private var fichaPos = 0 // posicao na grade das fichas
    private var fichaDetalhe = false""",
"""    private var fichaPos = 0 // posicao na grade das fichas
    private var fichaDetalhe = false
    // 0.169.0 card viravel estilo folha: frente = ilustracao
    // do personagem, verso = informacoes. Toque no card
    // grande gira animado (~0,45s) e toque de novo gira de
    // volta. fichaVerso = lado alvo/atual; fichaGiroDeVerso =
    // lado de onde o giro atual partiu; fichaGiroInicio =
    // tempoGlobal do inicio do giro (-10 = parado).
    private var fichaVerso = false
    private var fichaGiroDeVerso = false
    private var fichaGiroInicio = -10f""", "estado do giro")

# 3) acessibilidade da tela de fichas (frente/verso, sem spoiler)
src = trocar(src, """        Tela.FICHAS -> "Fichas técnicas: " +
            "${Integer.bitCount(cardsDesbloqueados)} de " +
            "${LUTADORES.size} cards liberados\"""",
"""        Tela.FICHAS -> if (!fichaDetalhe)
            "Fichas técnicas: " +
            "${Integer.bitCount(cardsDesbloqueados)} de " +
            "${LUTADORES.size} cards liberados. " +
            "Toque num card pra abrir e virar"
        else {
            val idxFicha = ORDEM_SELECAO[fichaPos.coerceIn(
                ORDEM_SELECAO.indices)]
            if (!cardLiberado(idxFicha))
                "Card bloqueado. Zere o Arcade jogando " +
                "com este personagem pra liberar. " +
                "Toque no card pra virar"
            else "Card de " + nomeVisivelIdx(idxFicha) +
                if (fichaVerso)
                    ", verso com as informações. " +
                    "Toque no card pra voltar pra ilustração"
                else ", frente com a ilustração. " +
                    "Toque no card pra ver as informações"
        }""", "acessibilidade fichas")

# 4) subtítulo da galeria ensina o toque pra virar
src = trocar(src, """        cabecalhoMenu(c, "FICHAS",
            "zere o Arcade com o personagem pra liberar o " +
            "card dele · ${Integer.bitCount(cardsDesbloqueados)}" +
            " de ${LUTADORES.size} liberados")""",
"""        cabecalhoMenu(c, "FICHAS",
            "toque num card pra abrir e virar · liberado ao " +
            "zerar o Arcade com ele · " +
            "${Integer.bitCount(cardsDesbloqueados)}" +
            " de ${LUTADORES.size} liberados")""",
             "subtítulo da galeria")

# 5) detalhe vira card grande frente/verso com giro animado.
#    Substitui desenharFichaDetalhe inteiro (frente+info lado
#    a lado) pelas funções novas, mantendo fichaDados,
#    desenharIlustracaoCard e o desbloqueio como estavam.
inicio = src.index("    private fun desenharFichaDetalhe(c: Canvas) {")
fim = src.index("    private fun desenharFormato(c: Canvas) {")
assert inicio < fim
novo_detalhe = '''    /** 0.169.0 toque no card grande: gira pra outro lado.
     *  Se tocar no meio do giro, inverte na hora sem pulo
     *  (o progresso espelha: u vira 1-u e os lados trocam). */
    private fun virarCardFicha() {
        val dur = 0.45f
        val u = ((tempoGlobal - fichaGiroInicio) / dur)
            .coerceIn(0f, 1f)
        if (u < 1f) {
            val alvoAntigo = fichaVerso
            fichaVerso = fichaGiroDeVerso
            fichaGiroDeVerso = alvoAntigo
            fichaGiroInicio = tempoGlobal - (1f - u) * dur
        } else {
            fichaGiroDeVerso = fichaVerso
            fichaVerso = !fichaVerso
            fichaGiroInicio = tempoGlobal
        }
        somMenu("mover")
    }

    /** 0.169.0 volta o card pra frente, parado (abrir da
     *  galeria, voltar pra galeria e entrar nas FICHAS). */
    private fun resetarGiroCardFicha() {
        fichaVerso = false
        fichaGiroDeVerso = false
        fichaGiroInicio = -10f
    }

    /** 0.169.0 detalhe = card grande estilo folha no centro:
     *  frente com a ilustração do personagem, verso com as
     *  informações. O giro é scaleX = |cos(ângulo)| em torno
     *  do centro do card (troca o lado no meio, aos 90°),
     *  com leve subida e sombra do giro; texto nunca fica
     *  espelhado. Bloqueado vira igual, mas o verso dele é
     *  só o cadeado (sem spoiler), igual à galeria. */
    private fun desenharFichaDetalhe(c: Canvas) {
        val idx = ORDEM_SELECAO[fichaPos.coerceIn(
            ORDEM_SELECAO.indices)]
        val def = LUTADORES[idx]
        val liberado = cardLiberado(idx)
        cabecalhoMenu(c, "FICHA TÉCNICA",
            if (liberado) "card liberado · zerou o Arcade com ele"
            else "card bloqueado")
        val r = RectF(312f, 124f, 648f, 490f)
        botoes["cardVirar"] = r
        val dur = 0.45f
        val u = ((tempoGlobal - fichaGiroInicio) / dur)
            .coerceIn(0f, 1f)
        // smoothstep: giro acelera no começo e assenta no fim
        val e = u * u * (3f - 2f * u)
        val escX = max(0.03f,
            abs(cos(3.1415927f * e)))
        val mostrandoVerso = if (u < 0.5f) fichaGiroDeVerso
            else fichaVerso
        val levanta = if (u < 1f)
            sin(3.1415927f * u) * 10f else 0f
        // sombra no chão acompanha a largura aparente
        p.color = Color.argb(110, 0, 0, 0)
        val meiaSombra = r.width() * escX / 2f
        c.drawOval(RectF(r.centerX() - meiaSombra, 492f,
            r.centerX() + meiaSombra, 508f), p)
        c.save()
        c.translate(r.centerX(), r.centerY() - levanta)
        c.scale(escX, 1f)
        c.translate(-r.centerX(), -r.centerY())
        if (mostrandoVerso) desenharVersoCard(c, idx, r, liberado)
        else desenharFrenteCard(c, idx, r, liberado)
        if (u > 0f && u < 1f) {
            // sombra do giro: escurece perto dos 90 graus
            val alfa = (70f * sin(3.1415927f * u)).toInt()
            p.color = Color.argb(alfa, 0, 0, 0)
            c.drawRoundRect(r, 14f, 14f, p)
        }
        c.restore()
        if (liberado && ehNovoLutador(def.nome)) {
            texto(c, "ilustração provisória · rosto",
                156f, 292f, 14f, Color.rgb(252, 211, 77),
                negrito = false)
            texto(c, "aguardando folha aprovada",
                156f, 314f, 14f, Color.rgb(252, 211, 77),
                negrito = false)
        }
        texto(c, if (fichaVerso)
                "toque no card pra voltar pra ilustração ↻"
            else "toque no card pra ver as informações ↻",
            480f, 526f, 16f, Color.rgb(200, 180, 230),
            negrito = false)
        botaoVoltarMenu(c, "voltar", 150f, 500f, 190f)
    }

    /** 0.169.0 frente da folha: ilustração grande do
     *  personagem (sprite idle já existente/aprovado; novo
     *  provisório segue sem rosto inventado) sobre o brilho
     *  da aura dele, com placa de nome embaixo. Bloqueado =
     *  silhueta + ??? + cadeado, sem spoiler. */
    private fun desenharFrenteCard(c: Canvas, idx: Int,
            r: RectF, liberado: Boolean) {
        val def = LUTADORES[idx]
        painelInclinado(c, r.left, r.top, r.right, r.bottom,
            liberado, 18f)
        p.color = Color.argb(if (liberado) 64 else 26,
            Color.red(def.aura), Color.green(def.aura),
            Color.blue(def.aura))
        c.drawOval(RectF(r.left + 34f, r.top + 30f,
            r.right - 34f, r.bottom - 92f), p)
        desenharIlustracaoCard(c, idx,
            RectF(r.left + 16f, r.top + 14f, r.right - 16f,
                r.bottom - 86f), liberado)
        if (!liberado)
            texto(c, "🔒", r.centerX(), r.top + 128f, 44f,
                Color.WHITE)
        caixa(c, RectF(r.left + 16f, r.bottom - 78f,
            r.right - 16f, r.bottom - 14f),
            Color.argb(205, 10, 6, 24),
            if (liberado) Color.rgb(250, 204, 21)
            else Color.rgb(139, 92, 246), 10f)
        val nome = if (liberado) nomeVisivel(def) else "???"
        texto(c, nome, r.centerX(), r.bottom - 44f,
            if (nome.length > 15) 24f else 29f,
            if (liberado) Color.WHITE
            else Color.rgb(150, 140, 180))
        texto(c, if (liberado) def.apelido else "???",
            r.centerX(), r.bottom - 22f, 15f,
            Color.rgb(250, 204, 21))
    }

    /** Quebra texto do verso do card pela largura útil,
     *  medindo com a mesma fonte que o texto() desenha. */
    private fun quebrarTextoCard(s: String, tam: Float,
            larguraMax: Float, negrito: Boolean = true):
            List<String> {
        p.textSize = tam
        p.typeface = if (negrito) FONTE_ARCADE
            else Typeface.DEFAULT
        val linhas = mutableListOf<String>()
        var atual = ""
        for (palavra in s.split(" ")) {
            val teste = if (atual.isEmpty()) palavra
                else "$atual $palavra"
            if (atual.isNotEmpty() &&
                    p.measureText(teste) > larguraMax) {
                linhas.add(atual)
                atual = palavra
            } else atual = teste
        }
        if (atual.isNotEmpty()) linhas.add(atual)
        return linhas
    }

    /** 0.169.0 verso da folha: as informações do personagem
     *  (nome de luta, estilo, nome real, apelido, golpes,
     *  super e história). Bloqueado não mostra nada disso:
     *  só como liberar, sem spoiler. */
    private fun desenharVersoCard(c: Canvas, idx: Int,
            r: RectF, liberado: Boolean) {
        val def = LUTADORES[idx]
        painelInclinado(c, r.left, r.top, r.right, r.bottom,
            liberado, 18f)
        if (!liberado) {
            texto(c, "🔒", r.centerX(), r.top + 118f, 52f,
                Color.WHITE)
            texto(c, "CARD BLOQUEADO", r.centerX(),
                r.top + 168f, 26f, Color.WHITE)
            texto(c, "Zere o Arcade jogando com",
                r.centerX(), r.top + 212f, 18f,
                Color.rgb(230, 220, 250), negrito = false)
            texto(c, "este personagem pra liberar",
                r.centerX(), r.top + 238f, 18f,
                Color.rgb(230, 220, 250), negrito = false)
            texto(c, "a ficha técnica dele.",
                r.centerX(), r.top + 264f, 18f,
                Color.rgb(230, 220, 250), negrito = false)
            texto(c, "Sem spoiler: nome, golpes e",
                r.centerX(), r.top + 300f, 14f,
                Color.rgb(200, 180, 230), negrito = false)
            texto(c, "história só depois da zerada.",
                r.centerX(), r.top + 322f, 14f,
                Color.rgb(200, 180, 230), negrito = false)
            return
        }
        val (nomeReal, estilo, golpes) = fichaDados(idx)
        val x = r.left + 30f
        val util = r.width() - 60f
        val nome = nomeVisivel(def)
        texto(c, nome, r.centerX(), r.top + 34f,
            if (nome.length > 15) 23f else 27f, Color.WHITE)
        var y = r.top + 56f
        for (linha in quebrarTextoCard(estilo, 15f, util)) {
            texto(c, linha, r.centerX(), y, 15f,
                Color.rgb(250, 204, 21))
            y += 18f
        }
        p.color = Color.argb(160, 220, 38, 38)
        c.drawRect(x, y - 8f, r.right - 30f, y - 5f, p)
        y += 8f
        fun rotulo(s: String) {
            texto(c, s, x, y, 12f, Color.rgb(250, 204, 21),
                Paint.Align.LEFT)
            y += 20f
        }
        fun valor(s: String, tam: Float = 19f,
                cor: Int = Color.WHITE,
                negrito: Boolean = true, passo: Float = 22f) {
            for (linha in quebrarTextoCard(s, tam, util,
                    negrito)) {
                texto(c, linha, x, y, tam, cor,
                    Paint.Align.LEFT, negrito = negrito)
                y += passo
            }
        }
        rotulo("NOME REAL")
        valor(nomeReal)
        valor("APELIDO · " + def.apelido, 15f,
            Color.rgb(230, 220, 250), passo = 24f)
        rotulo("GOLPES E ESPECIAIS")
        for (golpe in golpes)
            valor("• $golpe", 16.5f, passo = 19f)
        valor("SUPER: " + nomeSuper(def), 17f,
            Color.rgb(134, 239, 172), passo = 24f)
        rotulo("HISTÓRIA")
        for (linha in textosEnding(idx))
            valor(linha, 13f, Color.rgb(230, 220, 250),
                negrito = false, passo = 15f)
    }

'''
src = src[:inicio] + novo_detalhe + src[fim:]
print("OK  detalhe frente/verso com giro")

# 6) toque: abrir reseta pra frente, tocar no card vira,
#    voltar reseta. Entrar nas FICHAS pelo menu também.
src = trocar(src, """                        "menu7" -> {
                            // 0.168.0 galeria de fichas/cards
                            fichaDetalhe = false
                            tela = Tela.FICHAS
                        }""",
"""                        "menu7" -> {
                            // 0.168.0 galeria de fichas/cards
                            fichaDetalhe = false
                            resetarGiroCardFicha()
                            tela = Tela.FICHAS
                        }""", "menu reseta giro")

src = trocar(src, """            Tela.FICHAS -> {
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
            }""",
"""            Tela.FICHAS -> {
                when {
                    // 0.169.0 tocar no card grande gira:
                    // frente ilustração <-> verso informações
                    nome == "cardVirar" -> virarCardFicha()
                    nome.startsWith("ficha") -> {
                        fichaPos = nome.removePrefix("ficha")
                            .toIntOrNull()?.coerceIn(0,
                                ORDEM_SELECAO.size - 1)
                            ?: fichaPos
                        fichaDetalhe = true
                        resetarGiroCardFicha()
                        somMenu("confirmar")
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        if (fichaDetalhe) {
                            fichaDetalhe = false
                            resetarGiroCardFicha()
                        } else tela = Tela.MENU
                    }
                }
            }""", "toque vira o card")

open(KT, "w", encoding="utf-8").write(src)

# 7) gradle: versionCode/versionName
g = open(GRADLE, encoding="utf-8").read()
g = trocar(g, "versionCode = 232", "versionCode = 233",
           "versionCode")
g = trocar(g, 'versionName = "0.168.1"',
           'versionName = "0.169.0"', "versionName")
open(GRADLE, "w", encoding="utf-8").write(g)

# 8) README: nota da versão no topo
r = open(README, encoding="utf-8").read()
nota = """> **0.169.0 LOCAL (CARDS VIRÁVEIS ESTILO FOLHA NAS FICHAS, 2026-12-22, sem subir, não declara pronto):** o detalhe da galeria FICHAS (existente desde a 0.168.0, desbloqueio ao zerar o Arcade com o personagem intocado — bitmask global + por slot, sem relock) deixou de ser ilustração e informações lado a lado e virou **card grande estilo folha**: **frente** com a ilustração do personagem (sprite idle já existente/aprovado sobre o brilho da aura dele, placa com nome de luta e apelido; os 5 novos seguem provisórios, sem rosto inventado, com aviso na tela; Kurtinho Gil com o nome que o Guigo definiu) e **verso** com as informações (nome de luta, estilo, nome real, apelido, golpes e especiais, super e história). **Tocar no card gira animado** (~0,45s, scaleX = |cos| em torno do centro, troca o lado aos 90°, leve subida/sombra, texto nunca espelhado; tocar no meio do giro inverte sem pulo) e tocar de novo gira de volta pra frente. Card bloqueado também vira, mas o verso dele é só o cadeado e como liberar, sem spoiler (silhueta + ??? na frente, igual à galeria). Abrir da galeria/voltar/entrar nas FICHAS sempre começa na frente; dica na tela e TalkBack dizem o lado atual. Sem PNG novo, sem tocar dano/frame data/caixas/save/PvP/replay. Teste `tools/testar_cards_virar_2026_12_22.py`; prova local no host `capturas-reais/2026-12-22-cards-virar.gif` + `capturas-reais/2026-12-22-cards-virar-folha.png` (simulação/render com os sprites reais, **não é captura de aparelho**). Sem Java/Kotlin local, sem CI/aparelho, sem upload — ainda não é a vez do Guigo testar.

"""
cabeca = "# Aquela Galera - The Fighting Game — Mobile\n\n"
assert r.startswith(cabeca)
r = cabeca + nota + r[len(cabeca):]
open(README, "w", encoding="utf-8").write(r)
print("OK  README")
print("Aplicado: 0.169.0 cards viráveis.")
