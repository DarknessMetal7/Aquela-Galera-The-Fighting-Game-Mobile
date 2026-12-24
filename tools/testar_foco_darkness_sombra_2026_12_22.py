#!/usr/bin/env python3
"""Pinos do foco Darkness+Batuta+Sombra (2026-12-22)."""
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
kt = (BASE / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text()
falhas = []
def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)
checa("BATUTA_IDX + ehFocoDlc", "val BATUTA_IDX" in kt and
      "fun ehFocoDlc" in kt)
checa("arcade Batuta -> chefao", "arcadeOponentes = listOf(BATUTA_IDX)" in kt)
checa("selecao 1v1 Darkness x Batuta",
      "selJogador = DARKNESS_IDX" in kt and "selCpu = BATUTA_IDX" in kt)
checa("DLC visivel EM BREVE", '"EM BREVE"' in kt and '"DLC"' in kt)
checa("selos oponente/chefao", '"OPONENTE"' in kt and '"CHEFÃO"' in kt)
checa("chefao na Usina", "chefeAtivo) return 2" in kt)
checa("attract Darkness x Batuta",
      "val dupla = listOf(DARKNESS_IDX, BATUTA_IDX)" in kt)
checa("outros nao apagados", all(n in kt for n in
      ['"NUSCAS"', '"ALEX"', '"PIU"', '"MUSHI"', '"JOÃO"', '"PV"']))
checa("toque DLC bloqueado", "permitidoFoco" in kt)
checa("sombra copia so foco", kt.count("listOf(DARKNESS_IDX, BATUTA_IDX).random()") == 2)
raise SystemExit(1 if falhas else 0)
