#!/usr/bin/env python3
"""Move j29_soco_prep/j29_chute_volta de slots com hit escondido
atras de copy( (teste balanceado pegou) pra referencia repetida
sem hit em vizinho declarado, restaurando o token original."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT_P = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
kt = KT_P.read_text()
MOVES = [("j29_soco_prep","j8_soco_saida",
          ["CLIP_DERROTA_JAO","CLIP_TAUNT_JAO","CLIP_VITORIA_JAO","CLIP_ENTRADA_JAO"],0.1),
         ("j29_chute_volta","j7_chute_prep",
          ["CLIP_DERROTA_JAO","CLIP_TAUNT_JAO","CLIP_VITORIA_JAO","CLIP_ENTRADA_JAO"],0.9)]
def params_balanceado(s, ini):
    k=ini; d=1
    while d and k<len(s):
        if s[k]=='(': d+=1
        elif s[k]==')': d-=1
        k+=1
    return s[ini:k-1], k-1
clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
for pose, orig, vizinhos, frac in MOVES:
    m = re.search(r'QuadroAnim\("'+pose+r'",\s*\d+', kt)
    assert m, pose
    params,_ = params_balanceado(kt, m.end())
    if "hit" not in params:
        print(pose,"ja sem hit"); continue
    # restaurar token original no slot com hit
    kt = kt[:m.start()] + kt[m.start():].replace(f'QuadroAnim("{pose}"', f'QuadroAnim("{orig}"', 1)
    clips = {mm.group(1):(mm.start(2),mm.end(2)) for mm in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)')
    achou=None
    for cname in vizinhos:
        ini,fim = clips[cname]
        frames=list(frame_re.finditer(kt[ini:fim]))
        cont=Counter(fm.group(1) for fm in frames)
        cand=[]
        for i,fm in enumerate(frames):
            token=fm.group(1)
            if cont[token]<2 or token.startswith("j29_"): continue
            p,_e=params_balanceado(kt, ini+fm.end())
            if "hit" in p: continue
            cand.append((abs(i/max(1,len(frames)-1)-frac), ini+fm.start(1), token, cname, i))
        if cand:
            cand.sort(); achou=cand[0]; break
    assert achou, pose
    _,pos,token,cname,idx = achou
    assert kt[pos:pos+len(token)]==token
    kt = kt[:pos]+pose+kt[pos+len(token):]
    print(pose,"movida pra",cname,idx,"slot",token,"(original restaurado no hit)")
    trocas_p = Path(__file__).parent/"trocas-clips.json"
    trocas=json.loads(trocas_p.read_text())
    for t in trocas:
        if t["pose"]==pose:
            t.update({"slot_antigo":token,"clip":cname,"quadro":idx,
                      "ressalva":t["ressalva"]+"; movida de slot com hit escondido atras de copy( pro vizinho declarado"})
    trocas_p.write_text(json.dumps(trocas,ensure_ascii=False,indent=1),encoding="utf-8")
KT_P.write_text(kt)
