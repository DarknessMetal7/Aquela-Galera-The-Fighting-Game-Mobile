#!/usr/bin/env python3
"""Testes locais 0.169.0: cards viráveis estilo folha.

Sem Android/Java/Kotlin neste host: valida no código-fonte +
simula a matemática do giro e o orçamento de texto do verso
pros 12 lutadores (métricas PIL aproximando a fonte
condensada do jogo) + confere que desbloqueio/save das
fichas ficaram byte a byte iguais ao backup 0.168.1.
"""
import difflib
import math
import os
import re
import sys

from PIL import ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-cards-"
                   "virar-2026-12-22.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
gradle = open(GRADLE, encoding="utf-8").read()

# ---- versão consistente ----
ok('VERSAO_JOGO = "0.169.0"' in novo, "VERSAO_JOGO 0.169.0")
ok('versionName = "0.169.0"' in gradle, "versionName 0.169.0")
ok("versionCode = 233" in gradle, "versionCode 233 (era 232)")

# ---- galeria/opções existentes mantidas ----
ok('"REPLAYS", "PONTUAÇÕES", "FICHAS", "OPÇÕES"' in novo,
   "FICHAS segue no menu principal")
ok('botoes["ficha$pos"] = r' in novo and "pos % 6" in novo,
   "grade da galeria (6 colunas) mantida")
ok("cards de quem você zerou" in novo,
   "linha das opções sobre cards mantida")

# ---- desbloqueio/save intocados vs backup ----
def linhas_cards(src):
    return [l.strip() for l in src.splitlines()
            if "cardsDesbloqueados" in l or "slotsCards" in l
            or "cards_desbloqueados" in l or "_cards" in l
            or "cardsNovosAgora" in l]


import collections
_diff_cards = (collections.Counter(linhas_cards(novo)) -
               collections.Counter(linhas_cards(velho)))
ok(list(_diff_cards.elements()) ==
   ['"${Integer.bitCount(cardsDesbloqueados)}" +'],
   "desbloqueio ao zerar + save dos cards idênticos ao "
   "backup (só muda a frase do subtítulo da galeria)")
ok("val bit = 1 shl idxCard" in novo,
   "libera bit do personagem ao zerar (inalterado)")

# ---- estrutura frente/verso/giro ----
for trecho, msg in [
        ('botoes["cardVirar"] = r', "card grande é tocável"),
        ('nome == "cardVirar" -> virarCardFicha()',
         "toque no card chama o giro"),
        ("private fun desenharFrenteCard", "frente existe"),
        ("private fun desenharVersoCard", "verso existe"),
        ("desenharIlustracaoCard(c, idx,", "frente usa a "
         "ilustração (sprite idle existente)"),
        ("fichaDados(idx)", "verso usa os dados da ficha"),
        ("textosEnding(idx)", "verso mostra a história"),
        ("nomeSuper(def)", "verso mostra o super"),
        ("resetarGiroCardFicha()", "abrir/voltar reseta "
         "pra frente"),
        ("toque no card pra ver as informações",
         "dica na frente"),
        ("toque no card pra voltar pra ilustração",
         "dica no verso")]:
    ok(trecho in novo, msg)
ok(novo.count("resetarGiroCardFicha()") >= 4,
   "reset no menu, ao abrir e ao voltar "
   f"({novo.count('resetarGiroCardFicha()')} chamadas+def)")

# bloqueado: verso sem spoiler (retorna antes dos dados)
verso = novo[novo.index("private fun desenharVersoCard"):]
verso = verso[:verso.index("private fun desenharFormato")]
ok(verso.index("if (!liberado)") < verso.index("fichaDados"),
   "verso bloqueado retorna antes de ler os dados")
ok("CARD BLOQUEADO" in verso and "🔒" in verso,
   "verso bloqueado = cadeado + como liberar")
frente = novo[novo.index("private fun desenharFrenteCard"):]
frente = frente[:frente.index("private fun quebrarTextoCard")]
ok('"???"' in frente and "🔒" in frente,
   "frente bloqueada = ??? + cadeado")
ok("ColorMatrixColorFilter" in novo,
   "silhueta do bloqueado mantida (sem spoiler de rosto)")

# novos sem rosto inventado + nome do Gil
ok("ilustração provisória · rosto" in novo,
   "aviso de ilustração provisória dos novos na tela")
ok('"GIL" -> "KURTINHO GIL"' in novo,
   "nome de luta do Gil = KURTINHO GIL")
ok('nomeCompleto = "KURTINHO GIL"' in novo,
   "nomeCompleto do Gil = KURTINHO GIL")
ok('"Gil Marvila Junior"' in novo,
   "nome real do Gil no verso")

# sprites idle dos 12 existem (frente não inventa imagem)
pastas = ["guigo", "rodolpho", "nuscas", "piu", "mushi",
          "alex", "sombra", "joao", "jonathan", "rafael",
          "gil", "pv"]
faltando = [p for p in pastas if not os.path.exists(
    os.path.join(SPR, p, "skin1", "idle.png"))]
ok(not faltando, f"idle dos 12 em disco (faltando: {faltando})")

# ---- matemática do giro (réplica do Kotlin) ----
def giro(u, de_verso, alvo_verso):
    e = u * u * (3 - 2 * u)
    esc_x = max(0.03, abs(math.cos(math.pi * e)))
    lado = de_verso if u < 0.5 else alvo_verso
    return esc_x, lado


esc0, lado0 = giro(0.0, False, True)
esc_meio, _ = giro(0.5, False, True)
esc1, lado1 = giro(1.0, False, True)
ok(esc0 == 1.0 and lado0 is False, "giro começa na frente, largura cheia")
ok(esc_meio <= 0.031, f"meio do giro = folha de perfil (escX {esc_meio:.3f})")
ok(esc1 == 1.0 and lado1 is True, "giro termina no verso, largura cheia")
_, lado_antes = giro(0.49, False, True)
_, lado_depois = giro(0.51, False, True)
ok(lado_antes is False and lado_depois is True,
   "troca de lado exatamente no meio (90°)")
esc_volta, lado_volta = giro(1.0, True, False)
ok(esc_volta == 1.0 and lado_volta is False,
   "segundo toque gira de volta pra frente")
# inverter no meio sem pulo: u -> 1-u, lados trocados
continuo = True
for u in [0.1, 0.3, 0.49, 0.51, 0.7, 0.9]:
    esc_a, lado_a = giro(u, False, True)
    esc_b, lado_b = giro(1 - u, True, False)
    if abs(esc_a - esc_b) > 1e-9 or lado_a != lado_b:
        continuo = False
ok(continuo, "tocar no meio do giro inverte sem pulo de "
   "largura nem de lado")
ok("val dur = 0.45f" in novo, "duração do giro 0,45s no código")
ok("abs(cos(3.1415927f * e))" in novo,
   "scaleX = |cos| (texto nunca espelhado)")

# ---- orçamento de texto do verso pros 12 ----
# ordem/nomes/apelidos dos LutadorDef
defs = re.findall(r'LutadorDef\("([^"]+)",[^)]*?apelido = '
                  r'"([^"]+)"', novo, re.S)
ok(len(defs) == 12, f"12 lutadores parseados ({len(defs)})")
visivel = dict(re.findall(r'"(\w+)" -> "([^"]+)"',
                          novo[novo.index("fun nomeVisivel("):
                               novo.index("fun nomeVisivelIdx")]))
# fichaDados: nome -> (nomeReal, estilo, [golpes])
dados = {}
trecho = novo[novo.index("private fun fichaDados"):
              novo.index("private fun cardLiberado")]
for m in re.finditer(r'"([^"]+)" -> Triple\("([^"]+)",\s*'
                     r'"([^"]+)",\s*listOf\(([^)]*)\)\)',
                     trecho, re.S):
    dados[m.group(1)] = (m.group(2), m.group(3),
                         re.findall(r'"([^"]+)"', m.group(4)))
m = re.search(r'else -> Triple\("([^"]+)",\s*"([^"]+)",\s*'
              r'listOf\(([^)]*)\)\)', trecho, re.S)
dados["PV"] = (m.group(1), m.group(2),
               re.findall(r'"([^"]+)"', m.group(3)))
ok(len(dados) == 12, f"fichaDados dos 12 ({len(dados)})")
# super por nome
sup = dict(re.findall(r'"(\w+)" -> "([^"]+)"',
                      novo[novo.index("fun nomeSuper("):
                           novo.index("fun superSumido")]))
sup.setdefault("ASSOMBRADO", "GOLPE DE DESESPERO")
# história por índice (when(idx) do textosEnding)
hist = {}
trecho_h = novo[novo.index("fun textosEnding"):
                novo.index("// ---- desenhos do fluxo arcade")]
for m in re.finditer(r'(\d+|else) -> listOf\((.*?)\)\n',
                     trecho_h, re.S):
    idx = 0 if m.group(1) == "else" else int(m.group(1))
    hist[idx] = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2))
ok(len(hist) == 12, f"história dos 12 ({len(hist)})")

FONTE_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTE_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_cache = {}


def largura(s, tam, negrito=True):
    # sans-serif-condensed do Android ~0,80 da DejaVu Bold;
    # texto normal usa a fonte padrão ~ DejaVu regular
    chave = (tam, negrito)
    if chave not in _cache:
        _cache[chave] = ImageFont.truetype(
            FONTE_B if negrito else FONTE_R, int(tam * 4))
    f = _cache[chave]
    return f.getlength(s) / 4 * (0.80 if negrito else 0.92)


def quebrar(s, tam, util, negrito=True):
    linhas, atual = [], ""
    for palavra in s.split(" "):
        teste = palavra if not atual else atual + " " + palavra
        if atual and largura(teste, tam, negrito) > util:
            linhas.append(atual)
            atual = palavra
        else:
            atual = teste
    if atual:
        linhas.append(atual)
    return linhas


# card 312..648 x 124..490; útil = 336-60 = 276
TOPO, BASE, UTIL = 124.0, 490.0, 276.0
piores = []
for idx, (nome, apelido) in enumerate(defs):
    nome_luta = visivel.get(nome, nome)
    nome_real, estilo, golpes = dados[nome]
    y = TOPO + 56
    y += 18 * len(quebrar(estilo, 15, UTIL))
    y += 8                      # filete
    y += 20                     # rótulo NOME REAL
    y += 22 * len(quebrar(nome_real, 19, UTIL))
    y += 24 * len(quebrar("APELIDO · " + apelido, 15, UTIL))
    y += 20                     # rótulo GOLPES
    for g in golpes:
        y += 19 * len(quebrar("• " + g, 16.5, UTIL))
    y += 24 * len(quebrar("SUPER: " + sup[nome], 17, UTIL))
    y += 20                     # rótulo HISTÓRIA
    for linha in hist[idx]:
        y += 15 * len(quebrar(linha.replace('\\"', '"'),
                               13, UTIL, negrito=False))
    piores.append((y, nome_luta))
    # nome da frente cabe na placa (304 de largura)
    tam_nome = 24 if len(nome_luta) > 15 else 29
    ok(largura(nome_luta, tam_nome) <= 288,
       f"frente: nome {nome_luta} cabe na placa "
       f"({largura(nome_luta, tam_nome):.0f}px)")
piores.sort(reverse=True)
# y final já inclui o passo depois da última linha da
# história; a baseline dela é y-15
ok(piores[0][0] - 15 <= BASE - 10,
   "verso cabe no card pros 12 (pior: "
   f"{piores[0][1]}, última linha em "
   f"y={piores[0][0] - 15:.0f} de {BASE:.0f})")
print("     fim do verso por lutador:",
      ", ".join(f"{n} {y:.0f}" for y, n in
                sorted(piores, key=lambda t: -t[0])))

# ---- sanidade do fonte ----
ok(novo.count("{") == novo.count("}"),
   f"chaves balanceadas ({novo.count('{')})")
ok(novo.count("(") - novo.count(")") ==
   velho.count("(") - velho.count(")"),
   "parênteses: mesmo saldo do backup "
   f"({novo.count('(') - novo.count(')')}, vem de texto)")
diff = list(difflib.unified_diff(velho.splitlines(),
                                 novo.splitlines(), lineterm=""))
add = sum(1 for l in diff if l.startswith("+")
          and not l.startswith("+++"))
rem = sum(1 for l in diff if l.startswith("-")
          and not l.startswith("---"))
print(f"     delta MainActivity.kt: +{add} -{rem} linhas")
ok(add < 320 and rem < 90,
   "delta contido (só fichas/versão/acessibilidade)")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S):")
    for f in falhas:
        print(" -", f)
    sys.exit(1)
print("TODOS OS TESTES 0.169.0 PASSARAM")
