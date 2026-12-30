#!/usr/bin/env python3
"""Paridade triplo9 Darkness: 3DS 0/24 e R36S 0/24 (atlas/slots do
Darkness esgotados, precedente triplo8; poses dk9_* ficam pra frente
de atlas novo, declarado). So bump de versao. Idempotente."""
import json
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
R36 = BASE.parent / "r36s-ports/aquela-galera"
main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO9_DARKNESS_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.318.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.318.0"',
        '#define VERSAO_JOGO "0.319.0" /* TRIPLO9_DARKNESS_2026_12_27: 0/24 poses dk9_* do Darkness '
        'Mobile 0.336.0 aplicadas (atlas darkness var/meio/f/extra esgotado, sem slot livre; '
        'ficam pra frente de atlas novo, declarado), Darkness 240->264 no Mobile, '
        'sem tocar levas anteriores nem tick/caixa; Jhonatan fora; local sem subir, nao pronto */ /* 0.318.0', 1)
    main3.write_text(s); print("3ds bump 0.319.0")
main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO9_DARKNESS_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.214.0"') == 1
    s = s.replace('#define VERSAO "2.214.0"',
        '#define VERSAO "2.215.0" /* TRIPLO9_DARKNESS_2026_12_27: 0/24 poses dk9_* do Darkness '
        'Mobile 0.336.0 aplicadas (sem slot livre utilizavel, bases preservadas pelos pinos; '
        'ficam pra frente de atlas novo, declarado), Darkness 240->264 no Mobile, '
        'sem tocar levas anteriores nem tick/caixa; Jhonatan fora; local sem subir, nao pronto */ /* 2.214.0', 1)
    n = s.count('"2.214.0"')
    s = s.replace('"2.214.0"', '"2.215.0"')
    main.write_text(s); print("r36s bump pinos", n)
(Path(__file__).parent / "paridade.json").write_text(json.dumps(
    {"aplicadas_3ds": 0, "aplicadas_r36s": 0,
     "motivo": "atlas/slots do Darkness esgotados; dk9_* pra frente de atlas novo"},
    ensure_ascii=False, indent=1), encoding="utf-8")
print("paridade 0/24 declarada")
