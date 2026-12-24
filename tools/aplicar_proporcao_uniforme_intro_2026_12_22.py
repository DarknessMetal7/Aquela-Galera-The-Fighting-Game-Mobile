#!/usr/bin/env python3
"""0.167.0 (Guigo 2026-12-22 19:04): escala UNIFORME sem deformar.

Antes: alturaEscala 1.02 pra todos (idle desenhado 355px de altura
pra todos), MAS larguraEscala 0.69-0.85 apertava so a largura:
idle desenhado variava 173-222px contra 198px do Darkness e o
sprite deformava (aperto horizontal de 15-31%).
Agora: larguraEscala = 1.0 pra todos e nenhum desenho multiplica
larguraEscala -- mesma altura desenhada (355px idle) e aspecto
natural do sprite aprovado preservado (escala uniforme).
Largura natural do idle passa a ser a do desenho aprovado
(198-292px conforme a pose/braco de cada um); igualar tambem a
largura exigiria apertar (deformar) ou redesenhar o sprite.

Clips: levantar.png e copia byte a byte de cair6.png em 10 dos
12 (todos menos Darkness/Sombra). CLIP_LEVANTAR generico e os
solo Batuta/Nuscas/Piu/Mushi/Alex passam a usar a variante
levantarv25 (distinta, mesma tela 354 e mesmo fatorPose 0.805),
sem inventar rosto/roupa.

Novos (provisorios): poses de assinatura ganham fatorPose do
especial/taunt que substituem (0.97/0.98), sem salto de altura.

Intro: legenda 'A TURMA NO SHOW' removida em gerar_intro.py
(ver esse arquivo); cena da lua/titulo final mantida.
Idempotente.
"""
import re, pathlib
KT = pathlib.Path("app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt")
src = KT.read_text()
orig = src

# versao
src = src.replace('private val VERSAO_JOGO = "0.166.0"',
                  'private val VERSAO_JOGO = "0.167.0" // 0.167.0 escala uniforme sem deformar + levantar v25 + intro sem legenda (Guigo 2026-12-22)')
# larguraEscala = 1.0 pra todos (campo mantido por compatibilidade)
src = re.sub(r'larguraEscala = [0-9.]+f', 'larguraEscala = 1.0f', src)
# desenhos nao multiplicam mais larguraEscala
src = src.replace("""        val largura = altura * bmp.width / bmp.height *
            LUTADORES[idx].larguraEscala // proporcao do Darkness""",
"""        // 0.167.0 escala uniforme: aspecto natural, sem aperto
        val largura = altura * bmp.width / bmp.height""")
src = src.replace("""            val largura = altura * bmp.width / bmp.height *
                r.def.larguraEscala // proporcao do Darkness""",
"""            // 0.167.0 escala uniforme: aspecto natural
            val largura = altura * bmp.width / bmp.height""")
src = src.replace("var escalaX = escXAnim * l.def.larguraEscala",
                  "var escalaX = escXAnim // 0.167.0 uniforme, sem aperto de largura")
src = src.replace("""                c.scale(viradoEspecial * escalaX *
                    (defEspecial.larguraEscala /
                        max(0.5f, l.def.larguraEscala)),
                    escalaY)""",
"""                c.scale(viradoEspecial * escalaX, escalaY)""")
# comentario do def
src = src.replace("""    // Proporcao UNICA do Darkness pra turma toda (0.30.3,
    // pedido do Guigo): alturaEscala 1.02 pra TODOS (355px de
    // idle na luta) e larguraEscala que iguala a largura do
    // idle a do Darkness (sprite-fonte 201x440): o fator e
    // 201 / largura do idle de cada um. Sprite aprovado sem
    // alteracao de rosto/roupa, so a escala na tela aperta.""",
"""    // Proporcao do Darkness pra turma toda (0.167.0, Guigo
    // 2026-12-22): alturaEscala 1.02 pra TODOS (355px de idle
    // desenhado na luta, mesma altura do Darkness) e escala
    // UNIFORME -- larguraEscala 1.0, sem apertar so a largura
    // (antes 0.69-0.85 deformava o sprite e a largura do idle
    // variava 173-222px contra 198px do Darkness). Aspecto
    // natural do sprite aprovado preservado; rosto/roupa/
    // corpo sem alteracao. Campo mantido por compatibilidade.""")

def trocar_no_clip(src, var, de, para):
    m = re.search(r'val ' + var + r' by lazy \{ ClipAnim\("', src)
    if not m:
        raise SystemExit(f"clip nao achado: {var}")
    i = m.end(); d = 1
    # acha o fim do ClipAnim(...) balanceando parenteses a partir de ClipAnim(
    j = src.index('ClipAnim(', m.start()) + len('ClipAnim(')
    d = 1; k = j
    while d > 0:
        d += (src[k] == '(') - (src[k] == ')'); k += 1
    bloco = src[m.start():k]
    novo = bloco.replace(f'QuadroAnim("{de}"', f'QuadroAnim("{para}"')
    return src[:m.start()] + novo + src[k:]

# levantar duplicado de cair6 -> variante v25 distinta
src = trocar_no_clip(src, "CLIP_LEVANTAR", "levantar", "levantarv25")
for var, pref in [("CLIP_LEVANTAR_BATUTA", "b_"), ("CLIP_LEVANTAR_NUSCAS", "n_"),
                  ("CLIP_LEVANTAR_PIU", "p_"), ("CLIP_LEVANTAR_MUSHI", "m_"),
                  ("CLIP_LEVANTAR_ALEX", "a_")]:
    src = trocar_no_clip(src, var, "levantar", pref + "levantarv25")

# fatorPose das assinaturas dos novos (sem salto de altura)
sig = '''        "levantar" -> 0.805f
        // 0.167.0 assinaturas provisorias dos novos: fator do
        // especial/taunt que substituem, sem salto de altura
        "js_placa", "js_upgrade", "jc_abraco", "jc_turno",
        "rn_fala", "rn_compasso", "gm_ritmo", "gm_passo",
        "pv_acelerado", "pv_marcha" -> 0.97f
        "js_diagnostico", "jc_pisada", "rn_cutucada",
        "gm_subida", "pv_corte" -> 0.98f'''
if '"js_placa", "js_upgrade"' not in src:
    assert '        "levantar" -> 0.805f\n' in src
    src = src.replace('        "levantar" -> 0.805f\n', sig + '\n', 1)

KT.write_text(src)
print("MainActivity alterado:", src != orig)

g = pathlib.Path("app/build.gradle.kts"); t = g.read_text()
t = t.replace("versionCode = 229", "versionCode = 230")
t = t.replace('versionName = "0.166.0"', 'versionName = "0.167.0"')
g.write_text(t)
print("gradle:", "0.167.0" in t and "230" in t)
