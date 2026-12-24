#!/usr/bin/env python3
"""0.190.0 remodelagem visual Mobile (2026-12-23, pedido do Guigo:
"tudo horrivel", remodelar da maneira do Darkness).

So desenho/texto de tela; nenhuma mecanica, caixa, dano, save,
replay ou PvP tocado:
1. Botao SOCO vermelho de verdade (miolo vermelho translucido,
   nao so o aro) -- pedido dele de 2026-12-22.
2. HUD da luta limpo: sai o nome do cenario no canto inferior
   direito, que ficava cortado atras da barra de energia
   ("USIN..." na captura real) -- excesso de informacao.
3. Olhos vermelhos em fenda so no Sombra (assombrado); na
   silhueta misteriosa do time da CPU na selecao eles caiam na
   testa do lutador (captura real) e pareciam defeito.
4. Celula de selecao dos 4 novos sem folha aprovada
   (Jhonatan/Rafael/Gil/PV) ganha selo PROVISORIO, igual ao
   card -- o mosaico le como provisao declarada, nao quebra.
   Jao fora (direcao aprovada); Jhonatan segue sem foto, sem
   rosto inventado.
5. Botao da selecao nao duplica o rotulo da silhueta:
   "TIME DA CPU" (rotulo) x "ESCOLHER CPU" (acao do botao).
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
KT = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = RAIZ / "app/build.gradle.kts"


def troca(s, velho, novo, rotulo):
    assert s.count(velho) == 1, f"{rotulo}: {s.count(velho)} ocorrencias"
    return s.replace(velho, novo)


def main():
    s = KT.read_text(encoding="utf-8")

    # versao
    s = troca(s, 'private val VERSAO_JOGO = "0.189.0"',
              'private val VERSAO_JOGO = "0.190.0"', "versao kt")
    s = troca(s, """    // 0.189.0 BATUTA_MORPHS_DEFORMADOS_2026_12_23:""",
              """    // 0.190.0 REMODELAGEM_MOBILE_2026_12_23 (Guigo:
    // "tudo horrivel", remodelar): SOCO vermelho de
    // verdade (miolo, nao so aro); HUD sem nome do
    // cenario cortado atras da barra de energia;
    // olhos em fenda so no Sombra (na silhueta da CPU
    // caiam na testa); selo PROVISORIO na celula dos
    // 4 novos sem folha aprovada; botao ESCOLHER CPU
    // sem duplicar o rotulo TIME DA CPU. So desenho/
    // texto: mecanica/caixas/save/replay/PvP intactos.
    // 0.189.0 BATUTA_MORPHS_DEFORMADOS_2026_12_23:""",
              "changelog kt")

    # 1. SOCO vermelho de verdade (miolo)
    s = troca(s, """        p.color = if (ativo) Color.argb(215, Color.red(cor),
            Color.green(cor), Color.blue(cor))
            else Color.argb(88, 10, 6, 24)
        c.drawCircle(cx, cy, raio, p)""",
              """        // 0.190.0 SOCO vermelho de verdade: miolo
        // vermelho translucido mesmo sem apertar
        // (pedido do Guigo), os outros seguem escuros
        p.color = if (ativo) Color.argb(215, Color.red(cor),
            Color.green(cor), Color.blue(cor))
            else if (nome == "soco")
                Color.argb(165, 185, 28, 28)
            else Color.argb(88, 10, 6, 24)
        c.drawCircle(cx, cy, raio, p)""", "soco vermelho")

    # 2. HUD limpo: sai nome do cenario cortado no canto
    s = troca(s, """        // Nome do cenario discreto no canto (sem poluir a luta)
        val nome = nomeCenario()
        texto(c, nome, 948f, 532f, 11f, Color.argb(120,255,255,255), Paint.Align.RIGHT, negrito=false)""",
              """        // 0.190.0 HUD limpo: sem nome do cenario no
        // canto -- ficava cortado atras da barra de
        // energia ("USIN..." na captura) e e excesso
        // de informacao na luta""", "hud limpo")

    # 3. Olhos em fenda so no Sombra
    s = troca(s, """        if (emSilhueta && !l.caido) {
            // Olhos em fenda na altura do rosto, olhar zangado""",
              """        // 0.190.0 olhos em fenda so no Sombra: na
        // silhueta misteriosa da CPU (selecao) eles
        // caiam na testa do lutador e pareciam defeito
        if (l.assombrado && !l.caido) {
            // Olhos em fenda na altura do rosto, olhar zangado""",
              "olhos sombra")

    # 4. Selo PROVISORIO na celula dos 4 novos sem folha aprovada
    s = troca(s, """        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(220, 220, 228, 255)
        c.drawRect(r, p)
        p.style = Paint.Style.FILL
    }

    /** Nome grande com contorno colorido, como na referencia. */""",
              """        // 0.190.0 selo PROVISORIO na celula de quem
        // nao tem folha aprovada (igual ao card): o
        // visual provisorio le como provisao declarada,
        // nao como quebra. Jao fora (direcao aprovada);
        // Jhonatan sem foto, sem rosto inventado.
        if (def.nome in listOf(
                "JONATHAN", "RAFAEL", "GIL", "PV")) {
            p.color = Color.argb(215, 8, 5, 20)
            c.drawRect(r.left + 1f, r.top + 1f,
                r.right - 1f, r.top + 14f, p)
            texto(c, "PROVISÓRIO", r.centerX(),
                r.top + 11f, 9f, Color.rgb(252, 211, 77))
        }
        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(220, 220, 228, 255)
        c.drawRect(r, p)
        p.style = Paint.Style.FILL
    }

    /** Nome grande com contorno colorido, como na referencia. */""",
              "selo celula")

    # 5. Botao sem duplicar o rotulo da silhueta
    s = troca(s, """                "TIME DA CPU ▶\"""",
              """                "ESCOLHER CPU ▶\"""", "botao cpu")

    KT.write_text(s, encoding="utf-8")

    g = GRADLE.read_text(encoding="utf-8")
    g = troca(g, "versionCode = 252", "versionCode = 253", "code")
    g = troca(g, 'versionName = "0.189.0"', 'versionName = "0.190.0"',
              "name")
    GRADLE.write_text(g, encoding="utf-8")
    print("OK 0.190.0 remodelagem mobile aplicada")


if __name__ == "__main__":
    main()
