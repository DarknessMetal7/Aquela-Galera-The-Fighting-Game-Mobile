#!/usr/bin/env python3
"""AUDITORIA LOCAL V1611 (Mobile 0.161.1 code 221).

Conferência local das três versões: o HUD do combo do
Mobile duplicava a contagem ("N ACERTOS!" grande + frase
do narrador pequena), enquanto 3DS 0.154.0 e R36S 2.36.0
já mostravam só "Combinação de N golpes!". Agora o Mobile
mostra só a frase do narrador. Nome oficial com hífen
("Aquela Galera - The Fighting Game") no app_name,
créditos, TalkBack, README e workflow.

NÃO é o APK nem aparelho real; sem upload, sem declarar
100% nem igual ao vídeo.
"""
import pathlib

RAIZ = pathlib.Path.home() / 'workspace/jogo-luta-3ds/mobile'
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
WF = (RAIZ / '.github/workflows/build.yml').read_text()
STRINGS = (RAIZ / 'app/src/main/res/values/strings.xml').read_text()

falhas = []
total = 0


def ok(c, m):
    global total
    total += 1
    print(('OK  ' if c else 'FALHA ') + m)
    if not c:
        falhas.append(m)


ok('versionName = "0.161.1"' in GRADLE
   and 'versionCode = 221' in GRADLE
   and KT.count('VERSAO_JOGO = "0.161.1"') == 1
   and '0.161.1 (code 221)' in WF, 'versao 0.161.1/code221')
ok(README.startswith('# Aquela Galera - The Fighting Game')
   and '> **0.161.1 (AUDITORIA LOCAL' in README[:400],
   'README topo 0.161.1, nome oficial')
# narrador é o contador, sem duplicar "N ACERTOS!"
ok('"${comboHits} ACERTOS!"' not in KT,
   'sem contador ACERTOS duplicado no HUD')
ok('"Combinação de $comboHits golpes!"' in KT
   and 'textoNarradorCombo(),' in KT,
   'narrador pt-BR desenhado no HUD')
ok('comboHits < 5 || comboHits % 5 != 0' in KT,
   'anuncio TalkBack so nos marcos 5/10/15')
# nome oficial com hífen nos textos visíveis
ok('>Aquela Galera - The Fighting Game<' in STRINGS,
   'app_name oficial com hifen')
ok('"Aquela Galera The Fighting Game"' not in KT
   and 'Aquela Galera The Fighting Game.' not in KT,
   'sem nome sem hifen em creditos/TalkBack')
ok(KT.count('Aquela Galera - The Fighting Game') >= 4,
   'nome oficial presente no codigo visivel')
# regras que não podem regredir
ok('4 -> "Praça da Roldão"' in KT
   and '4 -> "PRAÇA DA ROLDÃO"' in KT, 'Praca da Roldao id4')
ok('private fun sombraLiberado(): Boolean =\n'
   '        arcadeZeradas > 0' in KT,
   'Sombra so depois de zerar')
ok('Carregar jogo salvo' in KT and 'IntArray(3)' in KT,
   '3 slots + Carregar jogo salvo')
ok('salvarJogoAutomaticamente()' in KT, 'autosave presente')
ok('skin2' not in KT and 'skin3' not in KT, 'uma skin so')

print(f'\n{total - len(falhas)}/{total} OK')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
