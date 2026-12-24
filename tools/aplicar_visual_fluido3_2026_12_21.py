#!/usr/bin/env python3
"""Parte 3: veu roxo/magenta do palco (referencia) no passe
visual/fluidez Mobile 2026-12-21. Ver partes 1 e 2."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ALVO = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
src = ALVO.read_text(encoding="utf-8")
velho = """        p.style = Paint.Style.FILL
        // Tubos verticais de neon nas duas laterais + halo
"""
novo = """        p.style = Paint.Style.FILL
        // Veu roxo/magenta da cena (a referencia e roxa; o
        // verde do letreiro da Usina vira acento, nao a cor
        // do palco inteiro). Terror fica frio e leve.
        p.color = when (cenario) {
            3 -> Color.argb(16, 70, 110, 200)
            4 -> Color.argb(14, 150, 70, 220)
            else -> Color.argb(30, 124, 42, 205)
        }
        c.drawRect(0f, 0f, VW, VH, p)
        // Brilho magenta/roxo vindo das laterais do bar
        for (lado in 0..1) {
            val x = if (lado == 0) 0f else VW
            for (k in 0..4) {
                p.color = Color.argb(16 - k * 3,
                    if (lado == 0) nr else mr,
                    if (lado == 0) ng else mg,
                    if (lado == 0) nb else mb)
                val larg = 150f - k * 26f
                c.drawRect(if (lado == 0) x else x - larg, 0f,
                    if (lado == 0) x + larg else x, VH, p)
            }
        }
        // Tubos verticais de neon nas duas laterais + halo
"""
assert src.count(velho) == 1
ALVO.write_text(src.replace(velho, novo), encoding="utf-8")
print("parte 3 ok")
