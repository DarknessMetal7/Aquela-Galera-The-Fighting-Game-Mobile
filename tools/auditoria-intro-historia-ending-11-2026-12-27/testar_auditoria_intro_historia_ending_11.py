#!/usr/bin/env python3
"""Auditoria intro de cada personagem + historia + ending dos 11
(2026-12-27): presenca, ordem, texto, animacao sem travar/cortar/
trocar personagem nas tres versoes. Jhonatan fora."""
import re, pathlib, sys
H = pathlib.Path.home()
MOB = (H/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS  = (H/"workspace/jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (H/"workspace/r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond: falhas.append(msg)

# --- historia: clip proprio de 24 poses distintas x 15 ticks = 360
for nome in re.findall(r'val (CLIP_HISTORIA_\w+) by lazy', MOB):
    seg = MOB[MOB.index("val "+nome):][:6000]
    poses = re.findall(r'QuadroAnim\("([^"]+)",\s*(\d+)', seg)[:24]
    chk(len(poses) == 24 and len(set(p for p, _ in poses)) == 24
        and all(t == "15" for _, t in poses),
        "Mobile %s 24 poses distintas x15" % nome)
for nome in ["DARK","BATUTA","NUSCAS","ALEX","PIU","MUSHI","SOMBRA",
             "RAFAEL","GIL","JAO","PV"]:
    m = re.search(r'CLIP_CENA_HISTORIA_%s\[24\]=\{(.*?)\};' % nome, DS, re.S)
    frames = re.findall(r'CQ\((\w+),15,', m.group(1)) if m else []
    chk(len(frames) == 24 and len(set(frames)) == 24,
        "3DS historia %s 24 quadros distintos x15 (%d)" % (nome, len(frames)))
    m = re.search(r'CENA_HISTORIA_%s\[24\]=\{([^}]*)\}' % nome, R36)
    poses = m.group(1).split(",") if m else []
    chk(len(poses) == 24 and len(set(poses)) == 24,
        "R36S historia %s 24 slots distintos" % nome)

# --- duracoes historia/interludio iguais: 360/240 nas tres
chk("(if (historiaInterludio) 4f else 6f)" in MOB, "Mobile historia 6s/interludio 4s")
chk("(historiaInterludio?240:360)" in DS, "3DS historia 360/interludio 240")
chk("(historiaInterludio?240:360)" in R36, "R36S historia 360/interludio 240")

# --- intro de cada personagem na cena: clip de ENTRADA, nao taunt
chk('"entrada" -> when (LUTADORES[idx].nome)' in MOB
    and MOB.count("CLIP_ENTRADA_") >= 11, "Mobile entrada propria dos 11")
chk("tipo==CENA_ENTRADA?CLIP_ENTRADA:" in DS, "3DS cena entrada usa CLIP_ENTRADA")
seg = R36[R36.index("static void desenhaClipCena"):]
seg = seg[:3000]
chk("SEQ_ENTRADA_CENA" in seg,
    "R36S cena entrada tem ramo proprio (nao cai no taunt)")
chk("POSE_IDLE3,POSE_TAUNT," in seg or "SEQ_ENTRADA" in seg,
    "R36S cena entrada usa sequencia de entrada da luta")

# --- ending: 4 cenas, duracoes canonicas 300/360/300/270, baloes 138/246
chk("duracoesCutscene = listOf(5f, 6f, 5f, 4.5f)" in MOB,
    "Mobile ending 5/6/5/4,5s")
chk("ENDING_DUR[4]={300,360,300,270}" in DS, "3DS ending 300/360/300/270")
m = re.search(r'FINAL_CENA_INICIO\[FINAL_CENAS\+1\]=\{([^}]*)\}', R36)
ini = [int(x) for x in m.group(1).split(",")] if m else []
dur = [ini[i+1]-ini[i] for i in range(len(ini)-1)]
chk(dur == [300, 360, 300, 270], "R36S ending 300/360/300/270 (atual %s)" % dur)
chk("#define ENDING_BALAO1 138" in DS and "#define ENDING_BALAO2 246" in DS,
    "3DS baloes do final em 138/246")
m = re.search(r'static int finalBalao\(int t\)\{[^}]*\}', R36)
chk(bool(m) and "u<138" in m.group(0) and "u<246" in m.group(0),
    "R36S baloes do final em 138/246 (atual %s)" % (m.group(0)[-90:] if m else "?"))
chk("cutsceneT >= 4.1f" in MOB, "Mobile 2o balao aos 4,1s=246f")

# --- elenco do final: turma inteira, campeao no centro, Jhonatan fora
chk("val amigos = INDICES_JOGAVEIS" in MOB, "Mobile elenco final = jogaveis")
chk("static const int amigos[10]={0,1,2,3,4,5,7,9,10,11}" in DS,
    "3DS elenco final 10 amigos sem Jhonatan")
chk("elencoFinal(chBase" in R36 and "N_ATIVOS" in R36,
    "R36S elenco final pelos ativos")

# --- textos historia/final/baloes iguais (reusa a frente anterior)
import subprocess
r = subprocess.run([sys.executable, str(H/"workspace/jogo-luta-3ds/mobile/tools/auditoria-historia-final-personagem-2026-12-27/testar_auditoria_historia_final_personagem.py")],
                   capture_output=True, text=True)
chk(r.returncode == 0, "textos historia/final/baloes iguais nas tres (frente anterior)")

print("\nFALHAS %d" % len(falhas))
sys.exit(1 if falhas else 0)
