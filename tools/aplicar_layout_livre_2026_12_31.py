#!/usr/bin/env python3
# 2026-12-31: layout livre de toque (arrastar/escala fina/salvar/restaurar)
# + CLIP_ANDAR/CLIP_CORRER genericos com todos os quadros reais wc/cr.
import os, shutil, sys

P = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
src = open(P, encoding='utf-8').read()
orig = src

def troca(velho, novo, nome):
    global src
    n = src.count(velho)
    assert n == 1, f'{nome}: {n} ocorrencias'
    src = src.replace(velho, novo)
    print('ok', nome)

# ---------- 1. estado do layout livre ----------
troca('''    // Tamanho do direcional: 0 pequeno 1 normal 2 grande
    private var tamanhoDirecionalOpcao = 1''',
'''    // Tamanho do direcional: 0 pequeno 1 normal 2 grande
    private var tamanhoDirecionalOpcao = 1
    // 2026-12-31 LAYOUT LIVRE (pedido do Guigo): alem dos
    // presets, OPCOES > TOQUE > "Editar layout" abre um
    // editor onde ele ARRASTA o direcional e cada botao
    // pra onde quiser e aumenta/diminui cada grupo com
    // -/+ em passos de 5% (escala fina 70%..160%). Fica
    // salvo no aparelho; "Restaurar toque" volta tudo ao
    // padrao e trocar de preset desliga o livre (o preset
    // manda de novo). Posicoes em px da tela virtual
    // 960x540, sempre limitadas a area segura.
    private var layoutLivreAtivo = false
    private var dirLivreX = -1f // centro absoluto; -1 = preset
    private var dirLivreY = -1f
    private var dirEscalaFina = 1f
    private var botoesEscalaFina = 1f
    // deslocamento (dx,dy) de cada uma das 4 casas
    private val botoesLivres = FloatArray(8)
    private var editorLayoutAtivo = false
    // alvo do editor: 0 = direcional, 1..4 = casa do botao
    private var editorAlvo = 0
    private var editorPonteiro = -1
    private var editorPegaDX = 0f
    private var editorPegaDY = 0f
    private fun restaurarLayoutLivre() {
        layoutLivreAtivo = false
        dirLivreX = -1f; dirLivreY = -1f
        dirEscalaFina = 1f; botoesEscalaFina = 1f
        botoesLivres.fill(0f)
    }''', 'estado')

# ---------- 2. centro/escala/posicoes leem o livre ----------
troca('''    private fun centroDirecionalX(): Float = when (layoutToqueOpcao) {
        1 -> 178f; 3 -> 168f; 4 -> 755f; else -> 205f }
    private fun centroDirecionalY(): Float = when (layoutToqueOpcao) {
        1 -> 386f; 2 -> 322f; 3 -> 398f; else -> 368f }
    private fun escalaDirecional(): Float =
        (when (layoutToqueOpcao) { 1 -> 0.95f; else -> 1.22f }) *
        when (tamanhoDirecionalOpcao) {
            0 -> 0.88f; 2 -> 1.16f; else -> 1f }''',
'''    private fun centroDirecionalX(): Float =
        if (layoutLivreAtivo && dirLivreX >= 0f) dirLivreX
        else when (layoutToqueOpcao) {
            1 -> 178f; 3 -> 168f; 4 -> 755f; else -> 205f }
    private fun centroDirecionalY(): Float =
        if (layoutLivreAtivo && dirLivreY >= 0f) dirLivreY
        else when (layoutToqueOpcao) {
            1 -> 386f; 2 -> 322f; 3 -> 398f; else -> 368f }
    private fun escalaDirecional(): Float =
        (when (layoutToqueOpcao) { 1 -> 0.95f; else -> 1.22f }) *
        when (tamanhoDirecionalOpcao) {
            0 -> 0.88f; 2 -> 1.16f; else -> 1f } *
        if (layoutLivreAtivo) dirEscalaFina else 1f''', 'centro/escala')

# posicoes: aplica deslocamentos no fim da funcao
troca('''            else -> arrayOf(
                floatArrayOf(652f, 440f, 26f),
                floatArrayOf(736f, 440f, 30f),
                floatArrayOf(820f, 440f, 32f),
                floatArrayOf(900f, 440f, 36f))
        }''',
'''            else -> arrayOf(
                floatArrayOf(652f, 440f, 26f),
                floatArrayOf(736f, 440f, 30f),
                floatArrayOf(820f, 440f, 32f),
                floatArrayOf(900f, 440f, 36f))
        }.also { casas ->
            // 2026-12-31 layout livre: cada casa anda o
            // deslocamento que ele arrastou no editor
            if (layoutLivreAtivo) for (i in casas.indices) {
                casas[i][0] = (casas[i][0] +
                    botoesLivres[i * 2]).coerceIn(40f, 920f)
                casas[i][1] = (casas[i][1] +
                    botoesLivres[i * 2 + 1]).coerceIn(120f, 500f)
            }
        }''', 'posicoes livres')

# escala fina dos botoes no desenho (toque acompanha: raio+margem)
troca('''        val escalaToque = when (tamanhoToqueOpcao) {
            0 -> 0.88f; 2 -> 1.12f; else -> 1f }''',
'''        val escalaToque = when (tamanhoToqueOpcao) {
            0 -> 0.88f; 2 -> 1.12f; else -> 1f } *
            if (layoutLivreAtivo) botoesEscalaFina else 1f''', 'escala fina botoes')

# ancorarDirecional: com layout livre a metade e a do centro livre
troca('''        val invertido = layoutToqueOpcao == 4
        val naMetade = if (invertido) x > 490f else x < 470f''',
'''        val invertido = layoutToqueOpcao == 4
        val naMetade = if (layoutLivreAtivo)
            abs(x - centroDirecionalX()) < 300f
            else if (invertido) x > 490f else x < 470f''', 'ancora livre')

# ---------- 3. persistencia ----------
troca('''            fun lerLong(chave: String, padrao: Long):
                    Long =
                try { prefs.getLong(chave, padrao) }
                catch (e: Exception) { padrao }''',
'''            fun lerLong(chave: String, padrao: Long):
                    Long =
                try { prefs.getLong(chave, padrao) }
                catch (e: Exception) { padrao }
            fun lerFloat(chave: String, padrao: Float):
                    Float =
                try { prefs.getFloat(chave, padrao) }
                catch (e: Exception) { padrao }''', 'lerFloat')

troca('''            tamanhoDirecionalOpcao = lerInt(
                "op_tamanho_direcional", 1).coerceIn(0, 2)''',
'''            tamanhoDirecionalOpcao = lerInt(
                "op_tamanho_direcional", 1).coerceIn(0, 2)
            // 2026-12-31 layout livre: so aceita valores
            // na faixa segura; qualquer coisa estranha
            // desliga o livre e o preset volta a mandar
            layoutLivreAtivo = lerBool(
                "op_layout_livre", false)
            dirLivreX = lerFloat("op_dir_livre_x", -1f)
            dirLivreY = lerFloat("op_dir_livre_y", -1f)
            dirEscalaFina = lerFloat(
                "op_dir_escala_fina", 1f).coerceIn(0.7f, 1.6f)
            botoesEscalaFina = lerFloat(
                "op_botoes_escala_fina", 1f)
                .coerceIn(0.7f, 1.6f)
            val livresSalvos = lerTexto(
                "op_botoes_livres")?.takeIf { it.length <= 128 }
                ?.split(",")?.map { it.trim().toFloatOrNull() }
            if (livresSalvos != null &&
                    livresSalvos.size == 8 &&
                    livresSalvos.all { it != null &&
                        it in -420f..420f })
                for (i in 0..7)
                    botoesLivres[i] = livresSalvos[i]!!
            if (dirLivreX !in 60f..900f ||
                    dirLivreY !in 140f..480f) {
                dirLivreX = -1f; dirLivreY = -1f
            }''', 'carregar livre')

troca('''                .putInt("op_tamanho_direcional",
                    tamanhoDirecionalOpcao)''',
'''                .putInt("op_tamanho_direcional",
                    tamanhoDirecionalOpcao)
                .putBoolean("op_layout_livre",
                    layoutLivreAtivo)
                .putFloat("op_dir_livre_x", dirLivreX)
                .putFloat("op_dir_livre_y", dirLivreY)
                .putFloat("op_dir_escala_fina",
                    dirEscalaFina.coerceIn(0.7f, 1.6f))
                .putFloat("op_botoes_escala_fina",
                    botoesEscalaFina.coerceIn(0.7f, 1.6f))
                .putString("op_botoes_livres",
                    botoesLivres.joinToString(","))''', 'salvar livre')

# ---------- 4. linha nova nas OPCOES > TOQUE ----------
troca('''                linhas.add(Triple("toque7",
                    "Restaurar toque", "padrão"))''',
'''                linhas.add(Triple("toque7",
                    "Restaurar toque", "padrão"))
                linhas.add(Triple("toque8",
                    "Editar layout (arrastar)",
                    if (layoutLivreAtivo) "personalizado"
                    else "abrir"))''', 'linha toque8')

troca('''            "toque7" -> "volta os controles de toque ao layout e tamanhos padrão"''',
'''            "toque7" -> "volta os controles de toque ao layout e tamanhos padrão"
            "toque8" -> "arraste o direcional e os botões pra onde quiser e ajuste o tamanho de cada um; fica salvo"''',
'explicacao toque8')

troca('''                            5 -> layoutToqueOpcao =
                                (layoutToqueOpcao + 1) % 5
                            6 -> tamanhoDirecionalOpcao =
                                (tamanhoDirecionalOpcao + 1) % 3
                            7 -> {
                                for (j in mapaToque.indices)
                                    mapaToque[j] = j
                                tamanhoToqueOpcao = 1
                                layoutToqueOpcao = 0
                                tamanhoDirecionalOpcao = 1
                            }''',
'''                            5 -> {
                                layoutToqueOpcao =
                                    (layoutToqueOpcao + 1) % 5
                                // preset novo manda: o
                                // livre sai de cena
                                restaurarLayoutLivre()
                            }
                            6 -> tamanhoDirecionalOpcao =
                                (tamanhoDirecionalOpcao + 1) % 3
                            7 -> {
                                for (j in mapaToque.indices)
                                    mapaToque[j] = j
                                tamanhoToqueOpcao = 1
                                layoutToqueOpcao = 0
                                tamanhoDirecionalOpcao = 1
                                restaurarLayoutLivre()
                            }
                            8 -> {
                                // entra no editor ja com o
                                // livre ligado a partir de
                                // onde os controles estao
                                if (!layoutLivreAtivo) {
                                    layoutLivreAtivo = true
                                    dirLivreX =
                                        centroDirecionalX()
                                    dirLivreY =
                                        centroDirecionalY()
                                }
                                editorLayoutAtivo = true
                                editorAlvo = 0
                                editorPonteiro = -1
                            }''', 'acao toque8')

# ---------- 5. desenho do editor ----------
troca('''    private fun desenharOpcoes(c: Canvas) {
        desenharFundoMenu(c, comLua = false)''',
'''    /** 2026-12-31 EDITOR DE LAYOUT: os controles de
     *  verdade desenhados onde vao ficar na luta, com
     *  anel no selecionado; arrastar move, -/+ muda o
     *  tamanho do grupo (direcional ou botoes) em 5%.
     *  SALVAR grava e volta; RESTAURAR volta ao padrao. */
    private fun desenharEditorLayout(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        texto(c, "EDITAR LAYOUT", 480f, 44f, 34f,
            Color.WHITE)
        texto(c, "arraste o direcional e os botões · toque num controle pra selecionar",
            480f, 72f, 17f, Color.rgb(200, 180, 230),
            negrito = false)
        desenharControles(c)
        // anel do selecionado
        p.style = Paint.Style.STROKE; p.strokeWidth = 4f
        p.color = Color.rgb(250, 204, 21)
        if (editorAlvo == 0) {
            val esc = escalaDirecional()
            c.drawCircle(centroDirecionalX(),
                centroDirecionalY(), 108f * esc, p)
        } else {
            val casa = posicoesBotoesToque()[editorAlvo - 1]
            c.drawCircle(casa[0], casa[1],
                (casa[2] + 16f) * botoesEscalaFina, p)
        }
        p.style = Paint.Style.FILL
        val nomeAlvo = if (editorAlvo == 0) "Direcional"
            else "Botão ${editorAlvo}ª casa"
        val pct = ((if (editorAlvo == 0) dirEscalaFina
            else botoesEscalaFina) * 100f).toInt()
        texto(c, "$nomeAlvo · tamanho $pct%",
            480f, 108f, 21f, Color.rgb(250, 204, 21))
        // barra de botoes do editor (topo, longe dos
        // controles que moram embaixo)
        fun botaoEditor(nome: String, x0: Float,
                rotulo: String) {
            botoes[nome] = RectF(x0, 122f, x0 + 150f, 164f)
            painelInclinado(c, x0, 122f, x0 + 150f, 164f,
                false, 12f)
            texto(c, rotulo, x0 + 75f, 150f, 20f,
                Color.WHITE)
        }
        botaoEditor("editorMenos", 60f, "− MENOR")
        botaoEditor("editorMais", 226f, "+ MAIOR")
        botaoEditor("editorRestaurar", 534f, "RESTAURAR")
        botaoEditor("editorSalvar", 700f, "SALVAR ✓")
        texto(c, "o tamanho vale pro grupo do selecionado (direcional ou botões) · fica salvo no aparelho",
            480f, 190f, 15f, Color.rgb(200, 180, 230),
            negrito = false)
    }

    private fun desenharOpcoes(c: Canvas) {
        if (editorLayoutAtivo) {
            desenharEditorLayout(c); return }
        desenharFundoMenu(c, comLua = false)''', 'desenho editor')

# ---------- 6. toque do editor (antes do despacho normal) ----------
troca('''    private fun onTouchEventJogo(event: MotionEvent): Boolean {
        val escala = min(width / VW, height / VH)''',
'''    /** 2026-12-31 toque do editor de layout: DOWN
     *  seleciona o controle mais perto (ou aperta um
     *  botao da barra), MOVE arrasta o selecionado,
     *  UP solta e ja salva. Nunca vaza pra luta/menu. */
    private fun toqueEditorLayout(
            event: MotionEvent): Boolean {
        val escala = min(width / VW, height / VH)
        val ox = (width - VW * escala) / 2f
        val oy = (height - VH * escala) / 2f
        fun conv(px: Float, py: Float) =
            Pair((px - ox) / escala, (py - oy) / escala)
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN,
            MotionEvent.ACTION_POINTER_DOWN -> {
                val idx = event.actionIndex
                val (vx, vy) = conv(event.getX(idx),
                    event.getY(idx))
                val barra = listOf("editorMenos",
                    "editorMais", "editorRestaurar",
                    "editorSalvar").firstOrNull {
                    botoes[it]?.contains(vx, vy) == true }
                if (barra != null) {
                    when (barra) {
                        "editorMenos", "editorMais" -> {
                            val passo = if (barra ==
                                "editorMais") 0.05f else -0.05f
                            if (editorAlvo == 0)
                                dirEscalaFina = (dirEscalaFina +
                                    passo).coerceIn(0.7f, 1.6f)
                            else botoesEscalaFina =
                                (botoesEscalaFina + passo)
                                    .coerceIn(0.7f, 1.6f)
                            somMenu("mover")
                        }
                        "editorRestaurar" -> {
                            restaurarLayoutLivre()
                            layoutLivreAtivo = true
                            dirLivreX = centroDirecionalX()
                            dirLivreY = centroDirecionalY()
                            somMenu("voltar")
                        }
                        else -> {
                            editorLayoutAtivo = false
                            somMenu("confirmar")
                        }
                    }
                    salvarOpcoes()
                    return true
                }
                // controle mais perto do dedo
                var melhor = 0
                var melhorDist = Float.MAX_VALUE
                val dDir = (vx - centroDirecionalX()) *
                    (vx - centroDirecionalX()) +
                    (vy - centroDirecionalY()) *
                    (vy - centroDirecionalY())
                melhorDist = dDir
                val casas = posicoesBotoesToque()
                for (i in casas.indices) {
                    val d = (vx - casas[i][0]) *
                        (vx - casas[i][0]) +
                        (vy - casas[i][1]) *
                        (vy - casas[i][1])
                    if (d < melhorDist) {
                        melhorDist = d; melhor = i + 1 }
                }
                editorAlvo = melhor
                editorPonteiro = event.getPointerId(idx)
                if (melhor == 0) {
                    editorPegaDX = vx - centroDirecionalX()
                    editorPegaDY = vy - centroDirecionalY()
                } else {
                    editorPegaDX = vx - casas[melhor - 1][0]
                    editorPegaDY = vy - casas[melhor - 1][1]
                }
            }
            MotionEvent.ACTION_MOVE -> {
                for (i in 0 until event.pointerCount) {
                    if (event.getPointerId(i) !=
                            editorPonteiro) continue
                    val (vx, vy) = conv(event.getX(i),
                        event.getY(i))
                    if (editorAlvo == 0) {
                        dirLivreX = (vx - editorPegaDX)
                            .coerceIn(90f, 870f)
                        dirLivreY = (vy - editorPegaDY)
                            .coerceIn(240f, 460f)
                    } else {
                        // deslocamento em relacao a casa
                        // do preset (sem o livre aplicado)
                        val livreAntes = layoutLivreAtivo
                        layoutLivreAtivo = false
                        val base = posicoesBotoesToque()
                            [editorAlvo - 1]
                        layoutLivreAtivo = livreAntes
                        botoesLivres[(editorAlvo - 1) * 2] =
                            (vx - editorPegaDX - base[0])
                                .coerceIn(-420f, 420f)
                        botoesLivres[(editorAlvo - 1) * 2 + 1] =
                            (vy - editorPegaDY - base[1])
                                .coerceIn(-320f, 120f)
                    }
                }
            }
            MotionEvent.ACTION_UP,
            MotionEvent.ACTION_POINTER_UP,
            MotionEvent.ACTION_CANCEL -> {
                if (event.getPointerId(event.actionIndex) ==
                        editorPonteiro) {
                    editorPonteiro = -1
                    salvarOpcoes() // arrastou = ja ficou salvo
                }
            }
        }
        return true
    }

    private fun onTouchEventJogo(event: MotionEvent): Boolean {
        if (editorLayoutAtivo)
            return toqueEditorLayout(event)
        val escala = min(width / VW, height / VH)''', 'toque editor')

# ---------- 7. CLIP_ANDAR / CLIP_CORRER com todos os quadros reais ----------
def interp(chaves, n):
    # chaves: dict idx(1-based)->tuple; interpola os que faltam (loop)
    out = {}
    ks = sorted(chaves)
    for i in range(1, n + 1):
        if i in chaves:
            out[i] = chaves[i]; continue
        antes = max([k for k in ks if k < i], default=ks[-1] - n)
        depois = min([k for k in ks if k > i], default=ks[0] + n)
        a = chaves[antes if antes in chaves else antes + n]
        b = chaves[depois if depois in chaves else depois - n]
        f = (i - antes) / (depois - antes)
        out[i] = tuple(a[j] + (b[j] - a[j]) * f for j in range(len(a)))
    return out

# andar: (dy, rot, hurtH) das chaves impares de sempre
andar_chaves = {1:(0,0.8,322),3:(-0.75,1.19,319),5:(-2.25,1.19,319),
 7:(-3,0.8,316),9:(-2.25,0.41,302),11:(-0.75,0.41,309),13:(0,0.8,322),
 15:(-0.75,1.19,319),17:(-2.25,1.19,319),19:(-3,0.8,316),
 21:(-2.25,0.41,302),23:(-0.75,0.41,309)}
andar = interp(andar_chaves, 24)
linhas = []
for i in range(1, 25):
    dy, rot, h = andar[i]
    linhas.append(f'    QuadroAnim("wc{i:02d}", 2, dy = {dy:.3f}f, rot = {rot:.3f}f, ghost = 0f, hurt = HURT_PE.copy(h={h:.1f}f))')
novo_andar = '''// Andar (2026-12-31): TODOS os 24 quadros reais
// wc01..wc24 (antes so os impares, 3-5 ticks cada =
// pose pulando); 2 ticks por quadro somam os MESMOS
// 48 ticks do ciclo, dy/rot/hurtbox dos pares
// interpolados entre as chaves impares de sempre --
// duracao, fase do passo e caixa por fase iguais,
// passada alternada pe a pe sem tremida nem mudanca
// de tamanho (canvas/ancora dos wc conferidos iguais
// nos 12 lutadores). Recuar toca ao contrario.
val CLIP_ANDAR by lazy { ClipAnim("andar", listOf(
''' + ',\n'.join(linhas) + ')) }'

import re
m = re.search(r'// Andar \(0\.66\.0\).*?val CLIP_ANDAR by lazy \{ ClipAnim\("andar", listOf\(.*?\)\) \}',
              src, re.S)
assert m, 'clip andar nao achado'
src = src[:m.start()] + novo_andar + src[m.end():]
print('ok clip andar')

# correr: (dy, rot, hurtX, hurtH)
correr_chaves = {1:(0,2.6,-46,302),3:(-2.892,3.043,-40,304),
 4:(-5.25,2.99,-32,306),5:(-6.789,2.754,-45,308),7:(-5.25,2.21,-45,306),
 9:(-0.819,2.311,-46,304),10:(0,2.6,-46,302),11:(-0.819,2.889,-40,304),
 13:(-5.25,2.99,-32,306),15:(-6.789,2.446,-45,308),
 16:(-5.25,2.21,-45,306),17:(-2.892,2.157,-46,304)}
correr = interp(correr_chaves, 18)
singles = {3, 7, 12, 16}  # 18 quadros em 32 ticks (total de sempre)
linhas = []
for i in range(1, 19):
    dy, rot, hx, h = correr[i]
    t = 1 if i in singles else 2
    linhas.append(f'    QuadroAnim("cr{i:02d}", {t}, dx = 0f, dy = {dy:.3f}f, rot = {rot:.3f}f, smear = 0f, ghost = 0f, hurt = HURT_PE.copy(x = {hx:.1f}f, h = {h:.1f}f))')
assert sum(1 if i in singles else 2 for i in range(1,19)) == 32
novo_correr = '''// Correr (2026-12-31): TODOS os 18 quadros reais
// cr01..cr18 (antes 12, faltavam cr02/06/08/12/14/18);
// ticks somam os MESMOS 32 do ciclo, dy/rot/hurtbox
// dos novos interpolados entre as chaves de sempre.
// dx=0 igual ao andar: pe de apoio nao desliza.
val CLIP_CORRER by lazy { ClipAnim("correr", listOf(
''' + ',\n'.join(linhas) + ')) }'
m = re.search(r'// Correr: 18 quadros.*?val CLIP_CORRER by lazy \{ ClipAnim\("correr", listOf\(.*?\)\) \}',
              src, re.S)
assert m, 'clip correr nao achado'
src = src[:m.start()] + novo_correr + src[m.end():]
print('ok clip correr')

# backup + escrita atomica
bak = P + '.bak-antes-layout-livre-2026-12-31'
if not os.path.exists(bak):
    shutil.copy2(P, bak)
tmp = P + '.tmp-layout-livre'
open(tmp, 'w', encoding='utf-8').write(src)
os.replace(tmp, P)
print('gravado', len(orig), '->', len(src))
