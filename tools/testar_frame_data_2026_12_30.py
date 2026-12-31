#!/usr/bin/env python3
"""FRAME_DATA_2026_12_30: pesquisa aplicada 60fps no Mobile.

Leve 3-5/2-3/8-12, medio 6-9/2-4/12-18, pesado 10-18/3-6/16-25,
especial recuperacao 20-40; hitstop leve 6-9/medio 9-12/pesado
12-16 com cancel aceito durante o hitstop executando depois;
buffer 5f; chain leve->command normal->especial->super, cancel
no block so command normal, whiff sem cancel, soco->soco 1x.
"""
import re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
src = FONTE.read_text(encoding="utf-8")
falhas = []
def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# --- estrutura no fonte ---
checa("normalizarFrameData existe e e chamado 1/2/3/5, 6, 7/8",
      src.count("normalizarFrameData(l,") == 3 and
      "private fun normalizarFrameData" in src)
# SFA2_NORMAL_2026_12_30: faixas desaceleradas pro Normal
for faixa in ["Triple(4f..5f, 3f..4f, 13f..18f)",
              "Triple(7f..8f, 3f..4f, 14f..20f)",
              "Triple(8f..11f, 3f..4f, 19f..27f)",
              "Triple(6f..9f, 3f..6f, 20f..32f)",
              "Triple(10f..14f, 3f..6f, 20f..32f)",
              "28f..40f",
              "Triple(6f..12f, 3f..6f, 24f..38f)",
              "Triple(4f..9f, 3f..6f, 20f..27f)"]:
    checa(f"faixa {faixa}", faixa in src)
checa("buffer 5f local/boneco/PvP (9 atribuicoes, nenhum 8f)",
      len(re.findall(r"(?:buffer\w*T|pvpBufferRemotoT) = 5f / 60f", src)) == 9 and
      not re.findall(r"(?:buffer\w*T|pvpBufferRemotoT) = 8f / 60f", src))
checa("hitstop normal7/8 esp12 forte13 unico/frente11 super15",
      all(s in src for s in ["else -> 7", "tipo == 2 -> 7",
          "tipo == 3 -> 12", "tipo == 5 -> 13",
          "tipo == 6 || tipo == 7 -> 11",
          "if (parteSeqSuper) 6 else 15"]))
checa("cancel durante hitstop vai pro buffer (executa depois)",
      "(!cancela || hitstopT > 0f)" in src)
# JANELA_LITERAL_COMBO_2026_12_31: rota etapa 0 so o outro
# normal, etapa 1 so especial; defendido nao abre (sem
# block cancel), mash/cedo/tarde estraga a cadeia
checa("janela literal: buffer valido + rota + 2 ultimos ticks",
      "l.comboBufValido" in src and "comboRotaOk" in src and
      "comboNaJanelaAperto" in src and
      "private fun registraApertoCombo" in src)
checa("sem block cancel no podeCancelar",
      "blockCancel" not in src)
checa("CPU fecha em chute quando a cadeia fecha",
      "j2.cadeiaSocoCancel >= 1 &&" in src and "proximoCpu = 2" in src)
checa("hitbox so na janela ativa (ataqueAtivo le startup..ativo)",
      "decorrido >= l.ataqueStartup + l.ataqueAtivoT) return false" in src)

# --- simulacao da tabela (valores base do fonte) ---
# nome: durSoco,durChute,durEsp, stS,atS, stC,atC, stE,atE (segundos)
F = {
"DARKNESS":(.25,.40,.34,.0667,.05,.1167,.0667,.12,.075),
"BATUTA":(.35,.5333,.58,.09,.0667,.1667,.0667,.2167,.05),
"NUSCAS":(.2333,.3667,.37,.065,.055,.095,.075,.105,.10),
"PIU":(.2333,.3667,.40,.06,.05,.105,.075,.12,.09),
"MUSHI":(.2833,.4333,.50,.085,.05,.13,.06,.17,.08),
"ALEX":(.2333,.3333,.38,.06,.05,.085,.055,.10,.095),
"JÃO":(.25,.40,.52,.075,.05,.12,.06,.20,.05),
"JHONATAN":(.33,.50,.56,.09,.0667,.16,.0667,.20,.06),
"RAFAEL":(.2333,.3833,.43,.06,.06,.11,.075,.11,.09),
"GIL":(.25,.3833,.45,.07,.05,.105,.06,.13,.07),
"PV":(.2167,.3333,.38,.055,.05,.08,.055,.095,.085),
}
def clamp(v,a,b): return max(a,min(b,v))
def norm(nome,tipo,st,at,rec):
    pesado=nome in("BATUTA","JHONATAN")
    rap=nome in("NUSCAS","PIU","ALEX","RAFAEL","GIL","PV")
    if tipo==1 and pesado: fs,fa,fr=(6,9),(2,4),(12,18)
    elif tipo==1: fs,fa,fr=(3,5),(2,3),(8,12)
    elif tipo==2 and pesado: fs,fa,fr=(10,12),(3,6),(16,25)
    elif tipo==2: fs,fa,fr=(6,9),(2,4),(12,18)
    elif tipo==3 and nome=="DARKNESS": fs,fa,fr=(4,10),(3,6),(20,32)
    elif tipo==3 and rap: fs,fa,fr=(6,9),(3,6),(20,32)
    elif tipo==3: fs,fa,fr=(10,14),(3,6),(20,32)
    elif tipo==5 and rap: fs,fa,fr=(7,11),(3,6),(24,36)
    elif tipo==5: fs,fa,fr=(12,16),(3,6),(24,36)
    else: fs,fa,fr=(4,9),(3,6),(20,28)
    return clamp(st,*fs),clamp(at,*fa),clamp(rec,*fr)

for n,(ds,dc,de,ss,ats,sc,atc,se,ate) in F.items():
    soco=norm(n,1,ss*60,ats*60,(ds-ss-ats)*60)
    chute=norm(n,2,sc*60,atc*60,(dc-sc-atc)*60)
    esp=norm(n,3,se*60,ate*60,(de-se-ate)*60)
    forte=norm(n,5,se*1.18*60,ate*1.15*60,(de-se*1.18-ate*1.15)*60)
    checa(f"{n} soco/chute/esp/forte nas faixas",
          soco[2]>=8 and chute[2]>=12 and esp[2]>=20 and forte[2]>=24)
    # combo: soco(13f hitstun)->chute, chute(17)->especial/forte
    checa(f"{n} combo soco->chute->especial/forte fecha",
          chute[0]<13 and esp[0]<17 and forte[0]<17)
    # sem cancel nao linka soco->soco (anti-mash infinito)
    checa(f"{n} soco sem cancel nao linka (ativo+rec+startup>13)",
          soco[1]+soco[2]+soco[0]>13)

# --- COMBO_DIRECIONAL_2026_12_30 ---
# soco->chute->dir e chute->soco->dir (5 baixo, 6 cima,
# 7 frente, 8 tras) pra todo o elenco, sem frenetico:
# buffer 5f + hitstop (congelado, buffer nao anda) +
# janela de cancel; FECHAMENTO_2026_12_31 teto 1 cancel normal->normal (2 normais + especial, igual 3DS/R36S).
checa("etapa 1 fecha nas 5 variacoes + super",
      "tipo in listOf(3, 5, 6, 7, 8, 10)" in src)
checa("rekka de garras preservada como mecanica vizinha",
      "comboGarraContinuacao" in src)
checa("teto 1 cancel normal->normal (etapa 1 so especial)",
      "comboEtapaNormal" in src and
      "l.cadeiaNormalCancel >= 1" in src)
checa("cadeia normal conta so cancel de normal conectado",
      "l.cadeiaNormalCancel + 1" in src)
checa("baixo do combo basico startup <=12f (hitstun soco 13)",
      "if (tipo == 5 && l.cancelComboBasico)" in src and
      "startupF = min(startupF, 12f)" in src)
checa("especial cobra custo cheio, sem desconto de fechamento",
      "sem desconto de fechamento" in src and
      "val custoEspecial = custoEspecialBruto" in src)
checa("hitbox distinta por direcao na janela ativa",
      all(x in src for x in ["largura * 1.04f", "caixaDir.y + 36f",
          "largura * 1.08f", "caixaDir.y + 18f",
          "largura * 0.88f"]))
checa("tras Alex/Mushi com dano/alcance (fecha batendo)",
      src.count("l.jaAcertou = false") >= 2 and
      "l.golpeAlcance = 104f" in src and
      "l.golpeAlcance = 110f" in src)
checa("Darkness frente clip distinto do baixo",
      "garraSolo && l.ataque == 7" in src and
      "CLIP_GARRA_REKKA1" in src)
checa("frente recuperacao propria 20-27",
      "Triple(4f..9f, 3f..6f, 20f..27f)" in src)

# simulacao: startup de cada direcional x hitstun do 2o
# normal (chute 17f em soco->chute, soco 13f em
# chute->soco); recuperacao distinta nas 4 direcoes.
# nome: startupEsp,ativoEsp,durBaixo,durCima,durFrente,durTras
D = {
"DARKNESS":(.1667,.05,.40,.22,.29,.28),"BATUTA":(.2167,.05,.66,.43,.38,.36),
"NUSCAS":(.105,.10,.45,.36,.28,.28),"PIU":(.12,.09,.50,.80,.30,.34),
"MUSHI":(.17,.08,.60,.55,.40,.42),"ALEX":(.10,.095,.44,.30,.26,.24),
"JÃO":(.20,.05,.60,.52,.32,.32),"JHONATAN":(.20,.06,.64,.46,.40,.38),
"RAFAEL":(.11,.09,.50,.34,.42,.30),"GIL":(.13,.07,.52,.44,.28,.34),
"PV":(.095,.085,.44,.42,.26,.26)}
def dir_tempos(n,se,ae,db,dc,df,dt):
    rap=n in("NUSCAS","PIU","ALEX","RAFAEL","GIL","PV")
    faixa=(4,12) if n=="DARKNESS" else (7,11) if rap else (12,16)
    baixo=(min(clamp(se*1.18*60,*faixa),12),  # cap do combo
           clamp(db*60-se*1.18*60-ae*1.15*60,24,36))
    fr=(14,24) if n in("DARKNESS","ALEX","NUSCAS") else \
       (20,40) if n=="PIU" else (20,32)
    cima=(clamp(se*.8*60,6,12),
          clamp(dc*60-se*.8*60-4.2,*fr))
    frente=(clamp(se*.7*60,4,9),
            clamp(df*60-se*.7*60-min(6.6,df*21),17,23))
    tras=(1.5, clamp(dt*60-1.5-4.2,12,20))
    return {"baixo":baixo,"cima":cima,"frente":frente,"tras":tras}
for n,(se,ae,db,dc,df,dt) in D.items():
    t=dir_tempos(n,se,ae,db,dc,df,dt)
    checa(f"{n} soco->chute->dir startup<17 nas 4",
          all(v[0]<17 for v in t.values()))
    checa(f"{n} chute->soco->dir startup<13 nas 4",
          all(v[0]<13 for v in t.values()))
    recs=[round(v[1],1) for v in t.values()]
    checa(f"{n} recuperacao distinta 5/6/7/8 {recs}",
          len(set(recs))==4)

print(f"\n{len(falhas)} falhas")
sys.exit(1 if falhas else 0)
