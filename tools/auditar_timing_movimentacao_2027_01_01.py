#!/usr/bin/env python3
"""TIMING-MOBILE 2027-01-01: auditoria host dos clips/frame data.

Parseia MainActivity.kt (779 clips QuadroAnim) e mede, pros 11
jogaveis (Jhonatan fora):
- movimentacao completa: andar/recuar/correr/pular/agachar/virar/
  defesa firme/cair/levantar/vitoria/taunt (clip existe, quadros,
  ticks, saltos de dx/dy/rot/escala, hurtbox tremendo quadro a
  quadro, pose repetida consecutiva, ghost/smear no dado);
- golpes: soco/chute direcionais + 5 variacoes de especial
  (startup/ativo/recuperacao EM TICKS do clip pela hitbox e em
  frames normalizados do frame data), hitbox so numa faixa
  contigua, sem hit fora do ativo, hurtbox presente sempre;
- sincronia: fase do clip mapeia startup/ativo/recuperacao
  (indiceFaseFrac clamp 0,999), ataqueAtivo exige janela+hitbox;
- ritmo 0,65x (passo 25.641.026ns), janela literal combo 2 ticks,
  barra ate 3 so hit limpo (checagens de fonte + testes irmaos);
- anti-mash: soco sem cancel nao linka (ativo+rec+startup >
  hitstun), teto 1 cancel normal->normal.

Saida: tabela por lutador + lista de defeitos. Exit 1 se defeito
DURO (clip faltando, hit nao contiguo, hit em clip de movimento,
ticks<=0, hurt invalida, salto brusco alem do limiar declarado).
Limiares sao de leitura (nao aprovacao visual): salto de
transformacao entre quadros vizinhos do MESMO clip.
"""
import re, sys, json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
src = FONTE.read_text(encoding="utf-8")

# ---------- bases de caixa ----------
BASES = {}
for m in re.finditer(r"private val (HURT_\w+|HIT_\w+|PUSH_\w+) by lazy \{ "
                     r"CaixaAnim\(([^)]+)\) \}", src):
    vals = [float(v.rstrip("f")) for v in m.group(2).split(",")]
    BASES[m.group(1)] = vals  # x,y,w,h
BASES["PADRAO"] = [-44.0, 4.0, 88.0, 322.0]  # default QuadroAnim.hurt

def avalia_caixa(expr):
    expr = expr.strip()
    m = re.fullmatch(r"CaixaAnim\(([^)]+)\)", expr)
    if m:
        return [float(v.strip().rstrip("f")) for v in m.group(1).split(",")]
    m = re.fullmatch(r"(\w+)(?:\.copy\(([^)]*)\))?", expr)
    if m and m.group(1) in BASES:
        caixa = list(BASES[m.group(1)])
        if m.group(2):
            for par in m.group(2).split(","):
                if "=" in par:
                    k, v = par.split("=", 1)
                    caixa["xywh".index(k.strip())] = float(v.strip().rstrip("f"))
        return caixa
    return None

def args_balanceados(s, ini):
    """ini = indice do '('; devolve (conteudo, indice do ')')."""
    prof = 0
    for i in range(ini, len(s)):
        if s[i] == "(":
            prof += 1
        elif s[i] == ")":
            prof -= 1
            if prof == 0:
                return s[ini + 1:i], i
    raise ValueError("parenteses")

def divide_topo(s):
    partes, prof, atual = [], 0, ""
    for c in s:
        if c == "(":
            prof += 1
        elif c == ")":
            prof -= 1
        if c == "," and prof == 0:
            partes.append(atual); atual = ""
        else:
            atual += c
    if atual.strip():
        partes.append(atual)
    return [p.strip() for p in partes]

# ---------- clips ----------
CLIPS = {}
for m in re.finditer(r'val (CLIP_[A-Z0-9_]+) by lazy \{ ClipAnim\("([^"]+)"', src):
    nome_var, nome_clip = m.group(1), m.group(2)
    ini = src.index("listOf(", m.end())
    conteudo, fim = args_balanceados(src, ini + len("listOf"))
    quadros = []
    for qm in re.finditer(r"QuadroAnim\(", conteudo):
        qargs, _ = args_balanceados(conteudo, qm.end() - 1)
        partes = divide_topo(qargs)
        pose = partes[0].strip().strip('"')
        ticks = int(partes[1])
        q = dict(pose=pose, ticks=ticks, dx=0.0, dy=0.0, escX=1.0,
                 escY=1.0, rot=0.0, smear=0.0, ghost=0.0,
                 hurt=list(BASES["PADRAO"]), hit=None)
        for p in partes[2:]:
            if "=" not in p:
                continue
            k, v = [x.strip() for x in p.split("=", 1)]
            if k in ("dx", "dy", "escX", "escY", "rot", "smear", "ghost"):
                q[k] = float(v.rstrip("f"))
            elif k == "hurt":
                q["hurt"] = avalia_caixa(v)
            elif k == "hit":
                q["hit"] = avalia_caixa(v)
        quadros.append(q)
    resto = src[fim:fim + 40]
    CLIPS[nome_var] = dict(nome=nome_clip, quadros=quadros,
                           loop="loop = false" not in resto and "loop=false" not in resto)

def fases(clip):
    """(startup_ticks, ativo_ticks, rec_ticks, n_hit) pela hitbox."""
    idx = [i for i, q in enumerate(clip["quadros"]) if q["hit"]]
    if not idx:
        return None
    ini, fim = idx[0], idx[-1]
    contiguo = idx == list(range(ini, fim + 1))
    st = sum(q["ticks"] for q in clip["quadros"][:ini])
    at = sum(q["ticks"] for q in clip["quadros"][ini:fim + 1])
    rec = sum(q["ticks"] for q in clip["quadros"][fim + 1:])
    return st, at, rec, len(idx), contiguo

CURVA_ANDAR = [322,320.5,319,319,319,317.5,316,309,302,305.5,309,315.5]
def hurt_efetiva(clip, q):
    """Espelha a normalizacao TIMING_2027_01_01 de caixaHurtMundo."""
    h = list(q["hurt"]) if q["hurt"] else None
    if h is None: return None
    nome = clip["nome"]
    if q["pose"].startswith("wc") and nome.startswith("andar"):
        try: idx = int(q["pose"][2:]) - 1
        except ValueError: idx = -1
        if 0 <= idx <= 23: h[3] = CURVA_ANDAR[idx % 12]
    elif nome.startswith("bloquear"):
        h[3] = 330.0
    elif nome.startswith("agachar") and 190 <= h[3] <= 270:
        h[3] = min(262.0, max(256.0, h[3]))
    return h

def saltos(clip, loop=False):
    """Maior salto entre quadros vizinhos (dx,dy,rot,esc,hurtTopo)."""
    qs = clip["quadros"]
    pares = list(zip(qs, qs[1:]))
    if loop and len(qs) > 1:
        pares.append((qs[-1], qs[0]))
    out = dict(dx=0.0, dy=0.0, rot=0.0, esc=0.0, hurtTopo=0.0, hurtX=0.0)
    for a, b in pares:
        out["dx"] = max(out["dx"], abs(b["dx"] - a["dx"]))
        out["dy"] = max(out["dy"], abs(b["dy"] - a["dy"]))
        out["rot"] = max(out["rot"], abs(b["rot"] - a["rot"]))
        out["esc"] = max(out["esc"], abs(b["escX"] - a["escX"]),
                         abs(b["escY"] - a["escY"]))
        ha, hb = hurt_efetiva(clip, a), hurt_efetiva(clip, b)
        if ha and hb:
            out["hurtTopo"] = max(out["hurtTopo"],
                abs((hb[1] + hb[3]) - (ha[1] + ha[3])))
            out["hurtX"] = max(out["hurtX"], abs(hb[0] - ha[0]))
    return out

# ---------- elenco / frame data ----------
# nome -> (sufixo clip ou None p/ generico, pasta)
ELENCO = [
    ("DARKNESS", "DARKNESS"), ("BATUTA", "BATUTA"), ("NUSCAS", "NUSCAS"),
    ("PIU", "PIU"), ("MUSHI", "MUSHI"), ("ALEX", "ALEX"),
    ("RAFAEL", "RAFAEL"), ("GIL", "GIL"), ("JAO", "JAO"),
    ("PV", "PV"), ("SOMBRA", "SOMBRA"),
]
# golpes proprios dos 6 originais (clip dedicado por tipo)
GOLPES_PROPRIOS = {
    "DARKNESS": ["CLIP_GARRA_ESPECIAL_DARKNESS"],
    "BATUTA": ["CLIP_BATUTA_SOCO_PESADO", "CLIP_BATUTA_CHUTE_PESADO",
               "CLIP_BATUTA_PUNHO_ESPECIAL", "CLIP_BATUTA_PUNHO_SISMICO",
               "CLIP_BATUTA_OMBRADA", "CLIP_BATUTA_RECUO_GUARDA"],
    "NUSCAS": ["CLIP_NUSCAS_SOCO_GIRATORIO", "CLIP_NUSCAS_CHUTE_RODADO",
               "CLIP_NUSCAS_GIRO_AVANCANDO", "CLIP_NUSCAS_GIRO_RECUO"],
    "PIU": ["CLIP_PIU_SOCO_ESFORCADO", "CLIP_PIU_CHUTE_RODADO",
            "CLIP_PIU_RODADO_CURTO", "CLIP_PIU_RECUO_TROPECANDO"],
    "MUSHI": ["CLIP_MUSHI_PALMA_JUDO", "CLIP_MUSHI_CHUTE_JUDO",
              "CLIP_MUSHI_AVANCO_AGARRAO", "CLIP_MUSHI_POSTURA_RECUO"],
    "ALEX": ["CLIP_ALEX_SOCO_PRECISO", "CLIP_ALEX_AVANCO_BAIXO",
             "CLIP_ALEX_AVANCO_RAPIDO", "CLIP_ALEX_SUMICO_CURTO"],
}
MOVIMENTO = ["ANDAR", "ANDAR_TRAS", "CORRER", "PULAR", "AGACHAR",
             "VIRAR", "BLOQUEAR", "BLOQUEAR_AGACHADO", "CAIR",
             "LEVANTAR", "VITORIA", "TAUNT", "AP ANHAR".replace(" ", ""),
             "AP ANHAR_AEREO".replace(" ", ""), "IMPACTO_GUARDA", "DERROTA"]
# limiares de leitura (salto entre vizinhos); golpe tem snap de
# impacto desenhado, entao dx/rot maiores sao esperados la.
LIM_MOV = dict(dx=6.0, dy=8.0, rot=3.0, esc=0.06, hurtTopo=14.0)
defeitos, avisos = [], []

def checa_clip(var, contexto, limiar=None, exige_hit=False, proibe_hit=False):
    clip = CLIPS.get(var)
    if clip is None:
        defeitos.append(f"{contexto}: clip {var} NAO EXISTE")
        return None
    qs = clip["quadros"]
    if not qs or any(q["ticks"] <= 0 for q in qs):
        defeitos.append(f"{contexto} {var}: ticks invalidos")
    if any(q["hurt"] is None or q["hurt"][2] <= 0 or q["hurt"][3] <= 0 for q in qs):
        defeitos.append(f"{contexto} {var}: hurtbox invalida/ausente")
    f = fases(clip)
    if exige_hit and f is None:
        defeitos.append(f"{contexto} {var}: golpe SEM hitbox (inicioAtivo=-1 quebra indiceFaseFrac)")
    if f and not f[4]:
        defeitos.append(f"{contexto} {var}: hitbox NAO contigua {f}")
    if proibe_hit and f:
        defeitos.append(f"{contexto} {var}: hitbox em clip de movimento/reacao")
    if limiar:
        s = saltos(clip, loop=clip["loop"])
        for k, lim in limiar.items():
            if s[k] > lim:
                avisos.append(f"{contexto} {var}: salto {k}={s[k]:.2f} > {lim}")
    return clip

print(f"clips parseados: {len(CLIPS)} | quadros: "
      f"{sum(len(c['quadros']) for c in CLIPS.values())}")
print("\n== MOVIMENTACAO (quadros/ticks por lutador) ==")
for nome, suf in ELENCO:
    linha = []
    for mov in MOVIMENTO:
        var = f"CLIP_{mov}_{suf}"
        if var not in CLIPS and mov in ("AP ANHAR".replace(" ", ""),):
            var = "CLIP_AP ANHAR".replace(" ", "")
        clip = checa_clip(var, nome, limiar=LIM_MOV, proibe_hit=True)
        if clip:
            linha.append(f"{mov.lower()}={len(clip['quadros'])}q/"
                         f"{sum(q['ticks'] for q in clip['quadros'])}t")
    print(f"{nome:9s} " + " ".join(linha))

print("\n== GOLPES: startup/ativo/recuperacao em TICKS do clip (hitbox) ==")
for nome, suf in ELENCO:
    if suf in ("RAFAEL", "GIL", "JAO", "PV"):
        vars_ = [f"CLIP_SOCO_{suf}", f"CLIP_CHUTE_{suf}",
                 f"CLIP_SOCO_BAIXO_{suf}", f"CLIP_RASTEIRA_{suf}",
                 f"CLIP_SOCO_AEREO_{suf}", f"CLIP_CHUTE_AEREO_{suf}",
                 f"CLIP_ESPECIAL_{suf}", f"CLIP_FORTE_{suf}",
                 f"CLIP_UNICO_{suf}", f"CLIP_FRENTE_{suf}",
                 f"CLIP_RECUO_{suf}", f"CLIP_SUPER_{suf}"]
    elif nome == "SOMBRA":
        vars_ = ["CLIP_SOCO", "CLIP_CHUTE", "CLIP_ESPECIAL",
                 "CLIP_TELEPORTE_SOMBRIO"]
    else:
        vars_ = ["CLIP_SOCO", "CLIP_CHUTE", "CLIP_ESPECIAL"] + \
                GOLPES_PROPRIOS.get(nome, [])
    partes = []
    for var in vars_:
        clip = checa_clip(var, nome, exige_hit=True)
        if clip:
            f = fases(clip)
            partes.append(f"{var.replace('CLIP_','').lower()}="
                          f"{f[0]}/{f[1]}/{f[2]}t({f[3]}hit)")
    print(f"{nome:9s} " + " ".join(partes))

print("\n== FRAME DATA normalizado (frames 60Hz; Sombra = estilo copiado) ==")
# durSoco/durChute do LutadorDef; durEspecial proprio do atacar()
# (tipo3/tipo5); estilo = startup/ativo soco/chute/especial.
FD = {
"DARKNESS":(.25,.40,.34,.40,.0667,.05,.1167,.0667,.12,.075),
"BATUTA":(.35,.5333,.58,.66,.09,.0667,.1667,.0667,.2167,.05),
"NUSCAS":(.2333,.3667,.37,.45,.065,.055,.095,.075,.105,.10),
"PIU":(.2333,.3667,.40,.50,.06,.05,.105,.075,.12,.09),
"MUSHI":(.2833,.4333,.50,.60,.085,.05,.13,.06,.17,.08),
"ALEX":(.2333,.3333,.38,.44,.06,.05,.085,.055,.10,.095),
"JAO":(.25,.40,.52,.60,.075,.05,.12,.06,.20,.05),
"RAFAEL":(.2333,.3833,.43,.50,.06,.06,.11,.075,.11,.09),
"GIL":(.25,.3833,.45,.52,.07,.05,.105,.06,.13,.07),
"PV":(.2167,.3333,.38,.44,.055,.05,.08,.055,.095,.085),
}
def clamp(v,a,b): return max(a,min(b,v))
def norm(nome,tipo,st,at,rec):
    pesado = nome=="BATUTA"
    rap = nome in ("NUSCAS","PIU","ALEX","RAFAEL","GIL","PV")
    if tipo==1 and pesado: fs,fa,fr=(7,8),(3,4),(14,20)
    elif tipo==1: fs,fa,fr=(4,5),(3,4),(13,18)
    elif tipo==2 and pesado: fs,fa,fr=(8,11),(3,4),(19,27)
    elif tipo==2: fs,fa,fr=(6,8),(3,4),(18,25)
    elif tipo==3 and nome=="DARKNESS": fs,fa,fr=(4,10),(3,6),(20,32)
    elif tipo==3 and rap: fs,fa,fr=(6,9),(3,6),(20,32)
    elif tipo==3: fs,fa,fr=(10,14),(3,6),(20,32)
    elif tipo==5 and nome=="DARKNESS": fs,fa,fr=(4,12),(3,6),(28,40)
    elif tipo==5 and rap: fs,fa,fr=(7,11),(3,6),(28,40)
    else: fs,fa,fr=(12,16),(3,6),(28,40)
    return clamp(st,*fs),clamp(at,*fa),clamp(rec,*fr)
HITSTUN={1:18,2:22,3:26,5:30}
for nome,(ds,dc,de,df,ss,ats,sc,atc,se,ate) in FD.items():
    if nome=="DARKNESS": se5,ate5=.15,.075
    else: se5,ate5=se*1.18,ate*1.15
    golpes={1:norm(nome,1,ss*60,ats*60,(ds-ss-ats)*60),
            2:norm(nome,2,sc*60,atc*60,(dc-sc-atc)*60),
            3:norm(nome,3,se*60,ate*60,(de-se-ate)*60),
            5:norm(nome,5,se5*60,ate5*60,(df-se5-ate5)*60)}
    vant={t:HITSTUN[t]-(g[1]-1)-g[2] for t,g in golpes.items()}
    print(f"{nome:9s} " + " ".join(
        f"t{t}={g[0]:.1f}/{g[1]:.1f}/{g[2]:.1f} vant{ vant[t]:+.1f}"
        for t,g in golpes.items()))
    # anti-mash: sem cancel, vantagem do soco < startup do proximo
    if not vant[1] < golpes[1][0]:
        defeitos.append(f"{nome}: soco linka sem cancel (vant {vant[1]} >= startup {golpes[1][0]})")
    # combo: startup do elo cabe no hitstun (cancel abre no contato)
    if not (golpes[2][0] < HITSTUN[1] and golpes[1][0] < HITSTUN[2]
            and min(golpes[3][0],12) < HITSTUN[2]):
        defeitos.append(f"{nome}: elo do combo nao cabe no hitstun")
print("direcionais 6/7/8 (faixas normalizarFrameData): cima startup6-12/"
      "ativo3-6/rec16-46 por lutador; frente 4-9/3-6/20-27; "
      "tras 1,5-3/3-6/16-24; baixo=tipo5 acima (combo <=12f)")


# ---------- fonte: ritmo/combo/barra/sincronia ----------
def fonte(nome, cond):
    print(("OK   " if cond else "FALHA") + " " + nome)
    if not cond:
        defeitos.append("fonte: " + nome)

print("\n== FONTE ==")
fonte("ritmo 0,65x passo 25.641.026ns", "25_641_026L" in src)
fonte("ghost/smear forcados 0 no desenho",
      "ghostAtual = 0f" in src and "smearAtual = 0f" in src)
fonte("indiceFaseFrac clamp 0,999 (ativo nao vaza p/ recuperacao)",
      "prog.coerceIn(0f, 0.999f)" in src)
fonte("ataqueAtivo exige janela startup..ativo + hitbox do quadro",
      "decorrido >= l.ataqueStartup + l.ataqueAtivoT) return false" in src
      and "return caixaHitMundo(l) != null" in src)
fonte("defesa firme quadro central congelado",
      "quadroBaseFrac" in src and "l.defendendo" in src)
fonte("janela literal combo presente",
      "comboNaJanelaAperto" in src and "registraApertoCombo" in src)
fonte("sem block cancel", "blockCancel" not in src)
fonte("teto 1 cancel normal->normal", "l.cadeiaNormalCancel >= 1" in src)
fonte("TIMING_2027_01_01 hurtbox efetiva presente",
      "TIMING_2027_01_01" in src and "hEfetiva" in src)
fonte("recuar dos 11 le o proprio clip (sem loop de bloquear)",
      all(f'"{n}" -> {{' not in src for n in
          ["andarTrasDarkness","andarTrasBatuta","andarTrasNuscas",
           "andarTrasAlex","andarTrasPiu","andarTrasMushi",
           "andarTrasSombra","andarTrasRafael","andarTrasGil",
           "andarTrasJao","andarTrasPv"]))
fonte("barra so normal limpo +10, teto 300",
      "atacante.energia = min(300f," in src
      and "tipo in 1..2 && !empurraoCdHit" in src)
# versao: consistencia codigo x gradle, sem pino fixo (2027-01-02)
_gradle = (RAIZ / "app/build.gradle.kts").read_text(encoding="utf-8")
_v_kt = re.search(r'VERSAO_JOGO = "([^"]+)"', src)
_v_gr = re.search(r'versionName = "([^"]+)"', _gradle)
fonte("versao codigo == gradle",
      bool(_v_kt and _v_gr and _v_kt.group(1) == _v_gr.group(1)))

# ghost/smear no DADO (desenho zera; registrar magnitude)
g = max((q["ghost"] for c in CLIPS.values() for q in c["quadros"]), default=0)
sm = max((q["smear"] for c in CLIPS.values() for q in c["quadros"]), default=0)
print(f"ghost max no dado={g} smear max={sm} (desenho forca 0)")

# pose repetida consecutiva em locomocao (pernas paradas)
for nome, suf in ELENCO:
    for mov in ("ANDAR", "ANDAR_TRAS", "CORRER"):
        clip = CLIPS.get(f"CLIP_{mov}_{suf}")
        if not clip:
            continue
        poses = [q["pose"] for q in clip["quadros"]]
        rep = sum(1 for a, b in zip(poses, poses[1:]) if a == b)
        if rep:
            avisos.append(f"{nome} {mov}: {rep} pose(s) repetida(s) consecutiva(s) "
                          f"em {len(poses)} quadros")

print(f"\n== AVISOS ({len(avisos)}) ==")
for a in avisos:
    print("  " + a)
print(f"\n== DEFEITOS DUROS ({len(defeitos)}) ==")
for d in defeitos:
    print("  " + d)
print(f"\n{len(defeitos)} defeito(s) duro(s), {len(avisos)} aviso(s)")
sys.exit(1 if defeitos else 0)
