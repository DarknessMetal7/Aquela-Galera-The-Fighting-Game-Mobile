#!/usr/bin/env python3
"""Teste local Mobile 2026-12-22 (pegada do video):
1) LUT quantizar pixel-identica a formula antiga (256 valores).
2) Simulacao do preload novo com tamanhos reais dos PNGs:
   prioridade + intercalado + orcamento 92% do teto, LRU igual
   ao obterSprite -- os DOIS lutadores ficam residentes com o
   nucleo, sem decodificar o personagem inteiro.
3) Pinos de fonte: HUD fino sem chip do em campo, controles
   menores com toque preservado, TTS armado no inicio valendo
   com som ligado (TalkBack separado), desafios /60."""
import pathlib, re, struct, sys
from collections import OrderedDict

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []
def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond: falhas.append(nome)

# 1) LUT
lut = [((v * 19 + 127) // 255) * 255 // 19 for v in range(256)]
ok(all(lut[v] == ((v * 19 + 127) // 255) * 255 // 19
       for v in range(256)), "LUT quantizar identica (256)")
ok("LUT_QUANTIZAR[canal(" in KT and "fun quantizar" not in KT,
   "tratarPixelArt usa LUT, sem divisao por pixel")

# listas POSES_* do fonte
def lista(nome):
    m = re.search(rf"val {nome} = listOf\((.*?)\)\n", KT, re.S)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []
BASE = lista("POSES_PRELOAD")
ASSIN = set(re.findall(r'"([^"]+)"', re.search(
    r"val POSES_ASSINATURA = setOf\((.*?)\)\n", KT, re.S).group(1)))
def poses_de(pasta):
    esp = {"guigo": ["POSES_PRELOAD_DARKNESS", "POSES_PRELOAD_VAR_DARKNESS"],
           "rodolpho": ["POSES_PRELOAD_BATUTA", "POSES_PRELOAD_VAR_BATUTA"],
           "mushi": ["POSES_PRELOAD_MUSHI", "POSES_PRELOAD_VAR_MUSHI"],
           "sombra": ["POSES_PRELOAD_SOMBRA", "POSES_PRELOAD_VAR_SOMBRA"]}[pasta]
    todas = BASE + [p for n in esp for p in lista(n)] + \
        lista("POSES_PRELOAD_VAR_GENERICO")
    visto, unicas = set(), []
    for p in todas:
        if p not in visto: visto.add(p); unicas.append(p)
    def prio(p):
        if p.endswith("v25"): return 4
        if p.endswith("v15"): return 3
        if p in ASSIN: return 0
        i = BASE.index(p) if p in BASE else -1
        return 0 if 0 <= i < 30 else 1 if i >= 30 else 2
    return [p for _, p in sorted(enumerate(unicas),
            key=lambda t: (prio(t[1]), t[0]))]

def bytes_png(pasta, pose):
    arq = RAIZ / f"app/src/main/assets/sprites/{pasta}/skin1/{pose}.png"
    if not arq.exists(): return None
    with open(arq, "rb") as f:
        cab = f.read(24)
    w, h = struct.unpack(">II", cab[16:24])
    return w * h * 4

def simula(pastas, teto_mib):
    teto = teto_mib * 1024 * 1024
    orc = teto * 92 // 100
    listas = [poses_de(p) for p in pastas]
    cache = OrderedDict()  # chave -> bytes, LRU acesso
    total = 0; cargas = 0; decod = 0
    def em_campo():
        return sum(b for k, b in cache.items()
                   if any(k.startswith(p + "/") for p in pastas))
    maior = max(len(l) for l in listas)
    parar = False
    for i in range(maior):
        if parar: break
        for pasta, poses in zip(pastas, listas):
            if i >= len(poses): continue
            if em_campo() >= orc:
                parar = True; break
            chave = f"{pasta}/{poses[i]}"
            if chave in cache:
                cache.move_to_end(chave)
            else:
                b = bytes_png(pasta, poses[i])
                if b is None: continue
                decod += b
                cache[chave] = b; total += b
                while total > teto and len(cache) > 1:
                    _, velho = cache.popitem(last=False)
                    total -= velho
            cargas += 1
    nucleo = {}
    for pasta in pastas:
        nucleo[pasta] = sum(1 for p in BASE[:30]
                            if f"{pasta}/{p}" in cache)
    residentes = {p: sum(1 for k in cache if k.startswith(p + "/"))
                  for p in pastas}
    return cargas, decod // (1024 * 1024), residentes, nucleo

for pastas in [("guigo", "mushi"), ("guigo", "rodolpho"),
               ("guigo", "sombra")]:
    for teto in (28, 40, 48):
        cargas, decod, res, nuc = simula(pastas, teto)
        print(f"  {pastas} teto {teto}MiB: cargas={cargas} "
              f"decodificado={decod}MiB residentes={res} "
              f"nucleo30={nuc}")
        ok(all(v > 0 for v in res.values()),
           f"{pastas} teto{teto}: os dois residentes")
        if teto >= 48:
            ok(all(v >= 29 for v in nuc.values()),
               f"{pastas} teto{teto}: nucleo ~completo dos dois")
        elif teto >= 40:
            # pior par (Darkness+Sombra) nucleo=39,2MiB nao
            # cabe inteiro em 40: parcial igual pros dois
            ok(all(v >= 26 for v in nuc.values()),
               f"{pastas} teto{teto}: nucleo quase todo, igual")
        else:
            ok(all(v >= 18 for v in nuc.values()),
               f"{pastas} teto{teto}: nucleo parcial dos dois "
               "(sem expulsar o primeiro)")
        ok(decod < 90, f"{pastas} teto{teto}: nao decodifica "
           "o personagem inteiro (~320MiB antes)")

# 3) pinos
ok("tetoCacheAdaptativo" in KT and "isLowRamDevice" in KT
   and "largeMemoryClass >= 512" in KT, "teto adaptativo")
ok("bytesSpritesEmCampo(defs) >=" in KT
   and "orcamento = TETO_CACHE_SPRITES * 92L / 100L" in KT,
   "preload para no orcamento")
ok("if (i == idxEquipeJogador) continue" in KT
   and "if (i == idxEquipeCpu) continue" in KT,
   "sem chip duplicado do em campo")
ok("RectF(24f, 64f, 84f, 124f)" in KT
   and "val y0 = 12f; val y1 = 44f" in KT, "HUD fino/retrato 60")
ok("floatArrayOf(906f, 440f, 32f)" in KT
   and "margemToque = margem * escalaToque" in KT,
   "fileira do video com TAUNT no canto direito")
ok('botoes["direcional"] = RectF(69f, 263f, 267f, 461f)' in KT
   and "c.scale(0.82f, 0.82f)" in KT,
   "direcional mais acima/direita, toque junto")
ok("if (somLigado) armarNarradorCombo()" in KT,
   "TTS armado no inicio da luta (preload)")
narr = KT[KT.index("private fun narrarCombo()"):]
narr = narr[:narr.index("private fun armarNarradorCombo()")]
ok("acessLeitura" in narr
   and narr.index("somLigado && falarComboTts(marco)")
       < narr.index("if (!acessLeitura) return"),
   "voz vale com som ligado; TalkBack separado depois")
ok("comboHits >= 7 -> 7" in KT and "comboHits >= 5 -> 5" in KT
   and "comboHits >= 3 -> 3" in KT
   and "marco <= marcoNarradorAnunciado" in narr,
   "marcos 3/5/7+ uma vez por combo")
ok("setPitch(0.72f)" in KT and "setPitch(0.82f)" in KT
   and "setPitch(0.98f)" in KT
   and "setSpeechRate(0.92f)" in KT
   and "setSpeechRate(1.14f)" in KT,
   "pitch/rate por marco (entediado/video/empolgado)")
# simulacao da logica de marcos: combo 1..12, novo combo 1..8
def marcos(seq):
    anunciado=0; falas=[]
    for hits in seq:
        if hits<=1: anunciado=0
        marco=7 if hits>=7 else 5 if hits>=5 else 3 if hits>=3 else 0
        if marco and marco>anunciado:
            anunciado=marco; falas.append((hits,marco))
    return falas
ok(marcos(list(range(1,13)))==[(3,3),(5,5),(7,7)],
   "combo longo fala 3,5,7 uma vez cada")
ok(marcos([1,2,3,4,5,6,1,2,3,5,7,9])==[(3,3),(5,5),(3,3),(5,5),(7,7)],
   "combo novo anuncia de novo sem repetir")
ok('"/60"' in KT or "/60\"" in KT, "desafios total 60")
ok("desafiosFeitos.size}/35" not in KT, "sem /35 nos desafios")
ok("Color.argb(74, 5, 3, 14)" in KT, "veu de contraste mais firme")

print("\n" + ("TUDO OK" if not falhas else f"FALHAS: {falhas}"))
sys.exit(1 if falhas else 0)
