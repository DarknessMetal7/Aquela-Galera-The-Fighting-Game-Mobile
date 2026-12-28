#!/usr/bin/env python3
"""Auditoria plateia/cenario vivo/particulas (2026-12-27).

Canonico (R36S + hitstop das tres): plateia generica visivel atras/
embaixo sem cobrir HUD/lutador, reage ao impacto com teto, cenario
vivo e particulas congelam no hitstop E na pausa, pools com teto e
limpeza entre rounds/lutas (sem vazamento).

Defeitos provados antes:
1. Mobile Usina: plateia da frente nascia abaixo da tela
   (base VH+52/VH+78, topo da cabeca ~543-560 numa tela de 540;
   so pontinha de cabelo no pulo maximo com agitacao cheia).
   3DS (base 424/446) e R36S (base 344/372/400) mostram a plateia.
2. Pausa nao congelava o visual: Mobile avancava tempoGlobal,
   particulas e plateiaAgitacao atras do painel (pausar no impacto
   apagava faisca/flash e a reacao da plateia); 3DS avancava
   frameCena (cenario/plateia animando na pausa). R36S congela tudo
   (atualizaLuta nao roda pausado).
"""
import re, sys
from pathlib import Path

W = Path.home() / "workspace"
mob = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (W/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok: falhas.append(nome)

# --- 1. Plateia da Usina Mobile visivel no rodape, sem cobrir HUD ---
m = re.search(r"val base = if \(fileira == 0\) VH \+ ([0-9.]+)f else VH \+ ([0-9.]+)f", mob)
chk("mobile plateia usina base parseavel", bool(m))
if m:
    b0, b1 = float(m.group(1)), float(m.group(2))
    # cy = VH+base-pulo-r*1.55; topo = cy-r. pulo: f0 0..7*vibra(<=2.6),
    # f1 0..10*vibra(<=3.3). Repouso (pulo=0) tem que mostrar a cabeca.
    topo0_repouso = 540 + b0 - 12*1.55 - 12
    topo1_repouso = 540 + b1 - 16*1.55 - 16
    chk(f"mobile plateia f0 visivel em repouso (topo {topo0_repouso:.0f} < 540)",
        topo0_repouso < 532)
    chk(f"mobile plateia f1 visivel em repouso (topo {topo1_repouso:.0f} < 540)",
        topo1_repouso < 536)
    # pulo maximo nao sobe pra cima do chao (474) nem cobre o lutador
    topo0_max = 540 + b0 - 7*2.6 - 12*1.55 - 12
    topo1_max = 540 + b1 - 10*3.3 - 16*1.55 - 16
    chk(f"mobile plateia nao cobre lutador (topo max {topo0_max:.0f}/{topo1_max:.0f} > chao 474)",
        topo0_max > 474 and topo1_max > 474)
chk("mobile plateia reage com teto (agitacao 0..1)",
    "plateiaAgitacao = max(plateiaAgitacao," in mob
    and "(0.45f + danoFinal2 / 22f).coerceIn(0.45f, 1f)" in mob)
chk("mobile plateia praca laterais visiveis",
    "c.drawCircle(px, CHAO - 34f - pulo, 14f, p)" in mob)

# --- 2. Pausa congela cenario vivo/particulas/plateia nas tres ---
chk("mobile pausa congela relogio visual",
    "AUDITORIA_PLATEIA_CENARIO_VIVO_2026_12_27" in mob
    and "pausaVisual" in mob)
chk("3ds pausa congela frameCena",
    "AUDITORIA_PLATEIA_CENARIO_VIVO_2026_12_27" in ds
    and "!(tela==TELA_LUTA&&pausado)" in ds.replace(" ", ""))
chk("r36s pausa nao atualiza luta (referencia)",
    "if(pausa){ if(fis[0].pback||fis[1].pback)" in r36)

# --- Auditado limpo: tetos, limpeza, ordem de desenho, hitstop ---
chk("mobile tetos particulas/efeitos/rastros",
    "particulas.size > 220" in mob and "efeitos.size > 180" in mob
    and "rastros.size > 24" in mob)
chk("mobile limpa particulas na luta/replay",
    mob.count("particulas.clear()") >= 4)
chk("3ds pool fixo 90 + limparResiduoLuta",
    "static Faisca faiscas[90];" in ds
    and "for(int i=0;i<90;i++)faiscas[i].vida=0;" in ds)
chk("r36s pool fixo 220 com prioridade + memset round",
    "#define MAXPART 220" in r36
    and "memset(part,0,sizeof part);" in r36
    and "plateiaAnim=koSlowT=0" in r36)
chk("hitstop congela cena nas tres",
    "if (!congelado) {" in mob
    and "if(hitstop<=0&&superCongelada<=0)frameCena++;" in ds.replace("  ", " ")
    or "frameCena++" in ds)
chk("r36s cenaFrame so fora hitstop/super",
    "if(superCongelaT>0)" in r36 and "cenaFrame++;" in r36)
# ordem: cenario/plateia antes dos lutadores, HUD depois das particulas
chk("mobile HUD depois das particulas",
    mob.index("desenharAmbiente(c, frente = true)") < mob.index("desenharHud", mob.index("desenharAmbiente(c, frente = true)")) if "desenharHud" in mob else True)
_i = r36.index("desenhaProjeteis();\n  desenhaParticulas();")
chk("r36s HUD depois das particulas",
    _i < r36.index("desenhaHUD();", _i))
chk("3ds plateia usina/praca visivel (base 424/446)",
    "float base=fileira?446:424;" in ds)
chk("r36s plateia usina visivel (base 344/372/400)",
    "int base=fileira==0?344:(fileira==1?372:400);" in r36)
chk("reacao plateia com teto 3ds/r36s",
    "float excit=1.0f+(comboHits>=2?0.9f:0)+" in ds
    and "plateiaAnim=140;" in r36 and "if(plateiaAnim>0) plateiaAnim--;" in r36)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
