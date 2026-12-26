#!/usr/bin/env python3
"""Integra as 24 poses triplo 2026-12-25 dos 11 lutadores no Mobile.

Recorta chroma (magenta/verde amostrado dos cantos, rampa de alpha,
despill), separa por BFS geodesico dentro da mascara (metodo do
recortar_aplicar.py do Darkness), escala uniforme por lutador na
proporcao do Darkness (idle baixa -> 410px de conteudo; idle de
referencia = 440) e salva em assets/sprites/<pasta>/skin1/t_<pose>.png
em canvas de altura comum 520 (pes na base) -- assim o fatorPose
compartilhado t_* = 520/440 vale igual pros 11, sem colisao de nome.
Card do Darkness: card_frente.png (900x1200) na skin1 do guigo.
Nao sobe nada, nao declara pronto. Gera manifesto.json + contatos.
"""
import json, shutil
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

BASE = Path(__file__).resolve().parents[3]  # jogo-luta-3ds
MOBILE = BASE / "mobile"
CANVAS_H = 520
IDLE_BAIXA_ALVO = 410  # conteudo; idle referencia Darkness = 440

MOV1 = ["idle_baixo","andar_passagem","andar_calcanhar","correr_aereo","dash_frente","backdash"]
MOV2 = ["pular_antecipacao","pular_topo","aterrissar","andar_agachado","defender_impacto","rolamento_meio"]
FIM  = ["chute_joelho","varrida","chute_aereo","apanhar_leve","apanhar_pesado","levantar_ajoelhado"]
SOCO = ["soco_prep","soco_meio","soco_recupera","palma_baixa","uppercut_subindo","soco_aereo"]

# lutador: (pasta_assets, prefixo, [(folha, cols, rows, [poses])])
LUTADORES = {
 "darkness": ("guigo","w",[
   ("folha1-movimento.webp",4,2,["idle_virada","andar_passagem","correr_impulso","dash_frente","backdash","pular_topo","cair_descida","aterrissar"]),
   ("folha2-garra-chute.webp",4,2,["garra_horizontal","garra_cruzada","garra_baixa","garra_subindo","chute_joelho","chute_alto","varrida","chute_aereo"]),
   ("folha3-especial-super-reacao.webp",4,2,["especial_carga","especial_disparo","super_carga","super_explosao","apanhar_leve","apanhar_pesado","levantar_ajoelhado","vitoria_garra"])]),
 "batuta": ("rodolpho","v",[
   ("folha1-movimento-12-poses.webp",6,2,MOV1+MOV2),
   ("folha2-golpes-impacto-12-poses.webp",6,2,["soco_prep","soco_extensao","soco_recupera","ombrada_prep","ombrada_meio","varrida","chute_aereo","sismico_impacto","uppercut_meio","apanhar_leve","apanhar_pesado","levantar_ajoelhado"])]),
 "nuscas": ("nuscas","u",[
   ("folha1-movimento-12-poses.webp",6,2,MOV1+MOV2),
   ("folha2-giro-golpes-impacto-12-poses.webp",6,2,["soco_prep","soco_extensao","soco_recupera","giro_inicio","giro_meio","varrida","chute_aereo","especial_meio","super_subindo","apanhar_leve","apanhar_pesado","levantar_ajoelhado"])]),
 "alex": ("alex","a",[
   ("folha1-idle-andar-correr-dash-backdash.webp",6,1,MOV1),
   ("folha2-pular-agachar-defender-rolar.webp",6,1,MOV2),
   ("folha3-soco-corte-uppercut-aereo.webp",6,1,["soco_prep","soco_meio","soco_recupera","corte_prep","corte_subindo","soco_aereo"]),
   ("folha4-chute-varrida-aereo-apanhar-levantar.webp",6,1,FIM)]),
 "piu": ("piu","p",[
   ("folha1-idle-andar-correr-dash-backdash.webp",3,2,MOV1),
   ("folha2-pular-agachar-defender-rolar.webp",3,2,MOV2),
   ("folha3-soco-especial-uppercut-aereo.webp",3,2,["soco_prep","soco_meio","soco_recupera","especial_carga","uppercut_musical","soco_aereo"]),
   ("folha4-chute-varrida-aereo-apanhar-levantar.webp",3,2,FIM)]),
 "mushi": ("mushi","m2",[
   ("folha1-idle-andar-correr-dash-backdash.webp",6,1,MOV1),
   ("folha2-pular-agachar-defender-rolar.webp",6,1,MOV2),
   ("folha3-palma-agarrao-projecao-aerea.webp",6,1,["palma_estendendo","palma_recupera","agarrao_fechando","projecao_meio","palma_dupla_prep","palma_aerea"]),
   ("folha4-chute-varrida-aereo-apanhar-levantar.webp",6,1,FIM)]),
 "sombra": ("sombra","s2",[
   ("folha1-idle-andar-correr-dash-backdash.webp",3,2,MOV1),
   ("folha2-pular-agachar-defender-rolar.webp",3,2,MOV2),
   ("folha3-garra-prep-meio-recupera-baixa-subindo-aerea.webp",3,2,["garra_prep","garra_meio","garra_recupera","garra_baixa","garra_subindo","garra_aerea"]),
   ("folha4-chute-varrida-aereo-apanhar-levantar.webp",3,2,FIM)]),
 "rafael": ("rafael","r2",[("folha-triplo-24-poses-intermediarias.webp",6,4,
   MOV1+MOV2+["palma_prep","palma_meio","palma_recupera","palma_baixa","palma_subindo","palma_aerea"]+FIM)]),
 "gil": ("gil","g2",[("folha-triplo-24-poses-intermediarias.webp",6,4,MOV1+MOV2+SOCO+FIM)]),
 "jao": ("joao","j2",[("folha-triplo-24-poses-intermediarias.webp",6,4,MOV1+MOV2+SOCO+FIM)]),
 "pv": ("pv","pv2",[("folha-triplo-24-poses-intermediarias.webp",6,4,MOV1+MOV2+SOCO+FIM)]),
}

def remover_chroma(img):
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    cantos = np.concatenate([rgb[:12,:12].reshape(-1,3), rgb[:12,-12:].reshape(-1,3),
                             rgb[-12:,:12].reshape(-1,3), rgb[-12:,-12:].reshape(-1,3)])
    fundo = np.median(cantos, axis=0)
    dist = np.sqrt(((rgb - fundo) ** 2).sum(axis=2))
    alpha = np.clip((dist - 40) / 70, 0, 1)
    r, g, b = rgb[...,0], rgb[...,1], rgb[...,2]
    if fundo[1] > fundo[0] and fundo[1] > fundo[2]:  # verde
        g = np.where(g > np.maximum(r,b), np.maximum(r,b), g)
    else:  # magenta: limita R/B ao G onde o magenta domina
        m = np.minimum(r,b) - g
        spill = np.clip(m - 25, 0, None)
        # preserva violeta/energia (B bem maior que R)
        spill = np.where(b - r >= 60, 0, spill)
        r = np.clip(r - spill, 0, 255); b = np.clip(b - spill, 0, 255)
    return np.dstack([r,g,b,alpha*255]).astype(np.uint8), fundo

def divisores(ocup, partes):
    n = len(ocup); cortes = [0]
    for k in range(1, partes):
        alvo = round(n*k/partes); jan = max(20, round(n*0.08))
        trecho = ocup[max(0,alvo-jan):alvo+jan]
        cortes.append(max(0,alvo-jan) + int(np.argmin(trecho)))
    return cortes + [n]

def recortar(caminho, cols, rows, nomes):
    rgba, fundo = remover_chroma(Image.open(caminho))
    h, w = rgba.shape[:2]
    mascara = rgba[...,3] > 24
    xs_c = divisores(mascara.sum(axis=0), cols)
    ys_c = divisores(mascara.sum(axis=1), rows)
    centros = []
    for row in range(rows):
        for col in range(cols):
            cel = mascara[ys_c[row]:ys_c[row+1], xs_c[col]:xs_c[col+1]]
            rot, _ = ndimage.label(cel)
            areas = ndimage.sum(cel, rot, range(1, rot.max()+1))
            ys, xs = np.nonzero(rot == int(np.argmax(areas))+1)
            centros.append((ys.mean()+ys_c[row], xs.mean()+xs_c[col]))
    # Componentes conectados: pose separada fica inteira com o dono da
    # celula; componente que funde vizinhas (braco/arco cruzando) e
    # dividido pelo centro mais perto (EDT); solto vai pro corpo perto.
    comp, ncomp = ndimage.label(mascara)
    rotulo = np.full((h,w), -1, dtype=np.int16)
    # dono de cada celula pelo maior componente nela ja e centros; mapa
    # componente -> celulas que ele ocupa (centro dentro do componente
    # ou celula do centroide)
    for i in range(1, ncomp+1):
        sel = comp == i
        area = int(sel.sum())
        if area < 40: continue
        donos = [idx for idx,(cy,cx) in enumerate(centros)
                 if 0 <= int(cy) < h and 0 <= int(cx) < w and sel[int(cy),int(cx)]]
        if len(donos) <= 1:
            if donos:
                dono = donos[0]
            else:
                ys,xs = np.nonzero(sel)
                dono = int(np.argmin([(ys.mean()-cy)**2+(xs.mean()-cx)**2 for cy,cx in centros]))
            rotulo[sel] = dono
        else:
            # dividido: pixel pro centro dono mais perto (EDT com indices)
            sementes = np.ones((h,w), bool)
            for idx in donos:
                cy,cx = centros[idx]; sementes[int(cy),int(cx)] = False
            _, inds = ndimage.distance_transform_edt(sementes, return_indices=True)
            mapa = {(int(centros[idx][0]),int(centros[idx][1])): idx for idx in donos}
            ys,xs = np.nonzero(sel)
            for y,x in zip(ys,xs):
                rotulo[y,x] = mapa[(int(inds[0][y,x]), int(inds[1][y,x]))]
    saida = {}
    for idx,nome in enumerate(nomes):
        sel = rotulo == idx
        rot,_ = ndimage.label(sel)
        if rot.max():
            areas = ndimage.sum(sel, rot, range(1, rot.max()+1))
            sel = np.isin(rot, np.nonzero(areas >= 40)[0]+1)
        ys,xs = np.nonzero(sel)
        y0,y1 = max(0,ys.min()-6), min(h,ys.max()+7)
        x0,x1 = max(0,xs.min()-6), min(w,xs.max()+7)
        rec = rgba[y0:y1,x0:x1].copy()
        rec[~sel[y0:y1,x0:x1],3] = 0
        saida[nome] = (Image.fromarray(rec), [int(x0),int(y0),int(x1),int(y1)], fundo.tolist())
    return saida

def main():
    manifesto = {"data":"2026-12-25","canvas_h":CANVAS_H,"fator_pose_t":round(CANVAS_H/440,4),
                 "idle_baixa_alvo_px":IDLE_BAIXA_ALVO,"lutadores":{}}
    contatos = MOBILE/"capturas-reais"/"triplo-2026-12-25"
    contatos.mkdir(parents=True, exist_ok=True)
    for nome,(pasta,prefixo,folhas) in LUTADORES.items():
        cruas = {}; escala_folha = {}
        for folha,cols,rows,poses in folhas:
            if nome == "darkness":
                # poses ja recortadas por BFS geodesico na pasta dele
                rec = {}
                for pose in poses:
                    im = Image.open(BASE/"opcoes/darkness-triplo-2026-12-25/poses-recortadas"/f"t_{pose}.png").convert("RGBA")
                    if pose == "garra_baixa":
                        # apaga fragmento do arco X vizinho (violeta claro
                        # a esquerda), sem cortar casaco/cabelo escuros
                        a = np.asarray(im).copy()
                        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
                        frag = (xx < 160) & (a[...,2] > 110) & (a[...,0] > 70)
                        a[frag, 3] = 0
                        im = Image.fromarray(a)
                        bb = im.getchannel("A").getbbox(); im = im.crop(bb)
                    rec[pose] = (im, [], [])
            else:
                rec = recortar(BASE/"opcoes"/f"{nome}-triplo-2026-12-25"/"folhas"/folha, cols, rows, poses)
            # escala por folha: pose em pe de referencia -> altura Darkness
            refs = [("andar_passagem",430),("defender_impacto",405),
                    ("soco_prep",425),("palma_estendendo",425),("garra_prep",425),
                    ("palma_prep",425),("apanhar_leve",430),("idle_virada",440),("garra_horizontal",400),("especial_carga",410)]
            if len(poses) == 24: refs = [("andar_passagem",430)]
            if "defender_impacto" in poses and len(poses) == 6: refs = [("defender_impacto",405)]
            if "apanhar_leve" in poses and len(poses) == 6: refs = [("apanhar_leve",430)]
            ref, alvo_ref = next((r,a) for r,a in refs if r in rec)
            esc = (440/559) if nome == "darkness" else alvo_ref / rec[ref][0].height
            for pose in poses: escala_folha[pose] = esc
            cruas.update(rec)
        assert len(cruas) == 24, (nome, len(cruas))
        escala = escala_folha[folhas[0][3][0]]
        destino = MOBILE/"app/src/main/assets/sprites"/pasta/"skin1"
        itens = []
        for pose,(im,caixa,fundo) in cruas.items():
            esc = escala_folha[pose]
            nw,nh = max(1,round(im.width*esc)), max(1,round(im.height*esc))
            if nh > CANVAS_H:  # nao deformar: reduz uniforme ate caber
                k = CANVAS_H/nh; nw,nh = round(nw*k), CANVAS_H
            red = im.resize((nw,nh), Image.LANCZOS)
            canvas = Image.new("RGBA",(nw,CANVAS_H),(0,0,0,0))
            canvas.paste(red,(0,CANVAS_H-nh),red)
            arq = destino/f"t_{pose}.png"
            canvas.save(arq, optimize=True)
            itens.append({"pose":pose,"arquivo":f"sprites/{pasta}/skin1/t_{pose}.png",
                          "crua":[im.width,im.height],"conteudo":[nw,nh],"canvas":[nw,CANVAS_H]})
        manifesto["lutadores"][nome] = {"pasta":pasta,"prefixo":prefixo,"escala":round(escala,4),
                                        "referencia":ref,"poses":itens}
        # contato das aplicadas (conferencia, nao e captura do jogo)
        cel_w,cel_h,rot_h,cols = 300,340,30,6
        grade = Image.new("RGB",(cols*cel_w,4*(cel_h+rot_h)),(24,16,40))
        d = ImageDraw.Draw(grade)
        try: fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20)
        except OSError: fonte = ImageFont.load_default()
        for i,it in enumerate(itens):
            im = Image.open(destino/f"t_{it['pose']}.png")
            im.thumbnail((cel_w-12,cel_h-12), Image.LANCZOS)
            cx,cy = (i%cols)*cel_w,(i//cols)*(cel_h+rot_h)
            grade.paste(im,(cx+(cel_w-im.width)//2,cy+cel_h-im.height-6),im)
            d.text((cx+8,cy+cel_h+4),it["pose"],fill=(220,190,255),font=fonte)
        grade.save(contatos/f"contato-{nome}-t-aplicadas.png")
        print(nome, "escala", round(escala,3), "poses", len(itens),
              "conteudo_h", min(i["conteudo"][1] for i in itens), "-", max(i["conteudo"][1] for i in itens))
    # card Darkness
    src = BASE/"opcoes/darkness-triplo-2026-12-25/card-darkness-frente.png"
    dst = MOBILE/"app/src/main/assets/sprites/guigo/skin1/card_frente.png"
    Image.open(src).convert("RGB").save(dst, optimize=True)
    manifesto["card_darkness"] = {"arquivo":"sprites/guigo/skin1/card_frente.png",
                                  "tamanho":list(Image.open(dst).size)}
    (Path(__file__).parent/"manifesto-assets.json").write_text(
        json.dumps(manifesto,ensure_ascii=False,indent=1),encoding="utf-8")
    print("card", dst, Image.open(dst).size)

if __name__ == "__main__":
    main()
