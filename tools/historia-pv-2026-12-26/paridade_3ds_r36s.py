#!/usr/bin/env python3
"""Paridade historia PV hpv_* 3DS+R36S: mesma imagem de slot
derivado do Jao (mapa dos manifestos historia-jao), escala
canvas_h/460 (3DS) e canvas_h/440 (R36S), pes na base,
centrado, canvas alarga se precisar. Backups + manifestos
historia-pv-paridade. Idempotente via manifesto (antes
preservado). Local, sem subir."""
import hashlib, json, shutil
from pathlib import Path
from PIL import Image
RAIZ=Path.home()/"workspace"
MOB=RAIZ/"jogo-luta-3ds/mobile/app/src/main/assets/sprites/pv/skin1"
BACK=Path(__file__).parent/"backups"
def md5(p): return hashlib.md5(p.read_bytes()).hexdigest()
def pose_pv(p): return p.replace("hj_","hpv_").replace("ajeita_gorro","ajeita_corrente")
def aplicar(man_gil, destino_dir, divisor, nome_arquivo, chave_prefixo, extra):
    man=json.loads(man_gil.read_text()); slots={}
    for reg in man["slots"].values():
        arquivo=nome_arquivo(reg["arquivo"]); destino=destino_dir/arquivo
        pose=pose_pv(reg["pose"])
        # manifesto pv existente: preserva antes/canvas_antes
        man_pv_path=man_gil.parent/"historia-pv-paridade-2026-12-26.json"
        antes=canvas_antes=None
        if man_pv_path.exists():
            mj=json.loads(man_pv_path.read_text())
            for r in mj["slots"].values():
                if r["arquivo"]==arquivo: antes,canvas_antes=r["antes"],r["canvas_antes"]
        atual=Image.open(destino).convert("RGBA")
        if antes is None:
            antes=md5(destino); canvas_antes=list(atual.size)
            bdir=BACK/extra; bdir.mkdir(parents=True,exist_ok=True)
            if not (bdir/arquivo).exists(): shutil.copy2(destino,bdir/arquivo)
        src=Image.open(MOB/f"{pose}.png").convert("RGBA")
        bb=src.getchannel("A").getbbox(); crop=src.crop(bb)
        esc=canvas_antes[1]/divisor
        nw=max(1,round(crop.width*esc)); nh=max(1,round(crop.height*esc))
        red=crop.resize((nw,nh),Image.LANCZOS)
        cw=max(canvas_antes[0],nw); ch=canvas_antes[1]
        canvas=Image.new("RGBA",(cw,ch),(0,0,0,0))
        canvas.paste(red,((cw-nw)//2,ch-nh),red)
        canvas.save(destino,optimize=True)
        novo=dict(reg); novo.update({"arquivo":arquivo,"pose":pose,"antes":antes,
            "depois":md5(destino),"canvas_antes":canvas_antes,"canvas_depois":[cw,ch],
            "fator_largura":round(cw/canvas_antes[0],4),
            "slot":arquivo[:-4],"ressalva":"DERIVADO: cena em slot derivado"})
        if "ch" in novo: novo["ch"]=10
        if "permille" in novo:
            novo["permille"]=round(1000*cw/canvas_antes[0]); novo["permille_base"]=1000
        slots[f"{chave_prefixo}/{arquivo[:-4]}"]=novo
        print(extra,arquivo,pose,canvas_antes,"->",[cw,ch])
    out={"data":"2026-12-26","fonte":"Mobile 0.282.0 hpv_* PV historia (24 poses de cena)",
         "lutadores":1,"plataforma":extra,"poses_por_lutador":24,"slots":slots,"total":24}
    (man_gil.parent/"historia-pv-paridade-2026-12-26.json").write_text(json.dumps(out,ensure_ascii=False,indent=1,sort_keys=True))
    return slots
aplicar(RAIZ/"jogo-luta-3ds/3ds/tools/historia-jao-paridade-2026-12-26.json",
        RAIZ/"jogo-luta-3ds/3ds/gfx",460,lambda a:a.replace("joao_","pv_"),"pv","3ds-slots")
aplicar(RAIZ/"r36s-ports/aquela-galera/tools/historia-jao-paridade-2026-12-26.json",
        RAIZ/"r36s-ports/aquela-galera/gamedata/sprites/paulo-vitor-pv/skin1",440,lambda a:a,"pv","r36s-slots")
print("paridade ok")
