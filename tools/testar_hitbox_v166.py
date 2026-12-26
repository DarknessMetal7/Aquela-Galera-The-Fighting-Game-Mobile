#!/usr/bin/env python3
"""0.166.0 auditoria hitbox/hurtbox/pushbox (Mobile) + paridade 3DS/R36S.
Mede sprite alfa desenhado (px virtuais) e confere as caixas do codigo.
Matriz todos-contra-todos: caixas sao compartilhadas (proporcao Darkness),
entao distancia de conexao = frente hit do atacante + frente hurt do defensor,
igual pra qualquer defensor; excecoes registradas: Darkness garra +10,
Rafael membros longos +20."""
import os, re, sys
from PIL import Image
M = os.path.expanduser("~/workspace/jogo-luta-3ds/mobile")
kt = open(f"{M}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read()
falhas = []
def confere(nome, cond, detalhe=""):
    print(("OK  " if cond else "FALHA"), nome, detalhe)
    if not cond: falhas.append(nome)
def caixa(nome):
    m = re.search(rf"val {nome} by lazy \{{ CaixaAnim\((-?[\d.]+)f, ([\d.]+)f, ([\d.]+)f, ([\d.]+)f\)", kt)
    return tuple(float(x) for x in m.groups()) if m else None
esc = 1.02
larg = float(re.search(r"fun larguraCorpo\(l: Lutador\): Float = ([\d.]+)f", kt).group(1))
hurt = caixa("HURT_PE"); push = caixa("PUSH_CORPO")
hurt_w = hurt[2]*esc*larg; hurt_topo = (hurt[1]+hurt[3])*esc
push_min = push[2]*esc*larg
confere("hurt pe largura ~106", 100 < hurt_w < 112, f"{hurt_w:.1f}")
confere("hurt pe topo ~341 (rosto)", 335 < hurt_topo < 348, f"{hurt_topo:.1f}")
confere("push separacao minima ~96", 90 < push_min < 102, f"{push_min:.1f}")
ag = caixa("HURT_AGACHADO")
confere("hurt agachado topo ~269 (cabeca desenhada)", 260 < (ag[1]+ag[3])*esc < 280, f"{(ag[1]+ag[3])*esc:.1f}")
for nome, alvo in [("HIT_SOCO",131),("HIT_CHUTE",129),("HIT_ESP",141)]:
    c = caixa(nome); frente = (c[0]+c[2])*esc
    confere(f"{nome} frente ~{alvo}", abs(frente-alvo) < 3, f"{frente:.1f}")
confere("alcanceCorpoACorpo = frente real (sem +22)",
        "126f * l.def.alturaEscala + 22f" not in kt and "138f * l.def.alturaEscala" in kt)
confere("larguraEscala uniforme 1.0 (0.167.0, Sombra inclusa)",
        "larguraEscala = 0.80f" not in kt)
confere("Rafael alturaEscala 1.02", "alturaEscala = 1.06f" not in kt)
# matriz: janela de conexao do soco maior que zero e maior que a antiga (82)
janela = 131 + hurt_w/2 - push_min
confere("janela soco conecta>push", janela > 82, f"{janela:.1f}px (antes 82)")
# cabelo: nenhum fragmento desligado no topo dos sprites do Darkness
B = f"{M}/app/src/main/assets/sprites/guigo/skin1"
def frag_topo(p):
    im = Image.open(p).convert("RGBA"); W,H = im.size; px = im.split()[3].load()
    seen = bytearray(W*H); comps = []
    for y in range(H):
        for x in range(W):
            i = y*W+x
            if seen[i] or px[x,y] <= 16: continue
            q=[(x,y)]; seen[i]=1; pts=[]
            while q:
                cx,cy = q.pop(); pts.append((cx,cy))
                for nx,ny in ((cx+1,cy),(cx-1,cy),(cx,cy+1),(cx,cy-1)):
                    if 0<=nx<W and 0<=ny<H and not seen[ny*W+nx] and px[nx,ny]>16:
                        seen[ny*W+nx]=1; q.append((nx,ny))
            comps.append(pts)
    comps.sort(key=len, reverse=True)
    return [p for p in comps[1:] if len(p)>=20 and max(y for x,y in p)<=20]
sujos = [f for f in sorted(os.listdir(B)) if f.endswith(".png") and frag_topo(os.path.join(B,f))]
confere("cabelo Darkness sem fragmento flutuante no topo", not sujos, str(sujos))
# paridade irmas
c3 = open(os.path.expanduser("~/workspace/jogo-luta-3ds/3ds/source/main.c")).read()
confere("3DS hurt +5/push clamp18/hit +4", "h.x0-=5;h.x1+=5" in c3 and "meia>18" in c3 and "hit.x1+=4" in c3)
cr = open(os.path.expanduser("~/workspace/r36s-ports/aquela-galera/src/main.c")).read()
confere("R36S hurt 64x248 push62 agachado160 soco98 chute110",
        "base-248,64,248" in cr and "base-176,62,176" in cr and "base-160,64,160" in cr
        and "x1=98; topo=-162" in cr and "x1=110; topo=-188" in cr)
print("\nRESULTADO:", "PASSOU" if not falhas else f"FALHOU {falhas}")
sys.exit(1 if falhas else 0)
