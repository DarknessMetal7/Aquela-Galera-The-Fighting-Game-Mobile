#!/usr/bin/env python3
"""Auditoria anuncios/textos da luta + musica por cenario (2026-12-27).
Geometria das fontes reais de cada versao + guardas de troca de musica.
Host apenas; nao prova aparelho."""
import re
from pathlib import Path

W = Path.home() / "workspace"
mob = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
dsa = (W/"jogo-luta-3ds/3ds/source/audio.c").read_text(errors="ignore")
r36 = (W/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok: falhas.append(nome)

# --- 1. R36S: anuncio grande cabe em 640 (textoLarg = n*6*s - s) ---
def larg_r36(s, tam): return len(s) * 6 * tam - tam
longos = ["SOMBRA DESBLOQUEADA! FICHA LIBERADA!",          # 36
          "SOMBRA LIBERADA (SEM SALVAR NO CARTÃO)",       # 39
          "GRAVANDO: VOCÊ CONTROLA O BONECO!",            # 34
          "FICHA LIBERADA: DARKNESS · BATUTA · NUSCAS!",  # 44
          "PENÚLTIMA LUTA: DARKNESS!", "K.O.!", "LUTEM!"]
# tamanho que o desenho escolhe: le do codigo (fixo 4/6 ou por largura)
m = re.search(r"if\(anuncioT>0\).*?textoCGrosso\(320\+sx,150,([^,]+),anuncio", r36, re.S)
chk("r36s anuncio parseavel", bool(m))
expr = m.group(1) if m else ""
def tam_anuncio(s):
    if "textoLarg(anuncio,atam)>600" in r36:  # corrigido: maior tam que cabe em 600
        for t in (6, 4, 3, 2):
            if s.startswith("K") and t > 4 and larg_r36(s, t) <= 600: return t
            if t <= 4 and larg_r36(s, t) <= 600: return t
        return 2
    return 6 if s.startswith("K") else 4  # desenho antigo fixo
for s in longos:
    t = tam_anuncio(s)
    chk(f"r36s anuncio cabe '{s[:28]}...' tam{t} larg{larg_r36(s,t)}<=624",
        larg_r36(s, t) <= 624)
chk("r36s K.O. segue gigante tam6", tam_anuncio("K.O.!") == 6)
chk("r36s LUTEM segue tam4", tam_anuncio("LUTEM!") == 4)

# --- 2. Mobile: combo grande nao corta na borda (cx 168/792) ---
# sans-serif-condensed bold: avanco medio conservador 0.50em/caractere
# maiusculo; texto tam64, escala pop*emocao. Sem teto por largura,
# 7+ golpes estoura os 168px ate a borda.
def combo_larg(hits):
    s = f"{hits} GOLPES" + ("!!!" if hits >= 10 else "!!" if hits >= 7
                             else "!" if hits >= 5 else "...")
    emocao = 1.18 + min((hits - 7) // 3, 3) * 0.05 if hits >= 7 else \
        1.0 if hits >= 5 else 0.82
    escala = 1.22 * emocao  # pop maximo
    return len(s) * 0.50 * 64 * escala, escala
tem_teto = "measureText" in mob[mob.find("fun desenharComboGrande"):
                                mob.find("fun desenharComboGrande") + 3000]
for hits in (3, 5, 7, 10, 15):
    larg, esc = combo_larg(hits)
    cabe = tem_teto or larg / 2 <= 160  # cx168 - margem 8
    chk(f"mobile combo {hits} golpes cabe (larg~{larg:.0f} escala{esc:.2f} teto={tem_teto})", cabe)

# --- 3. Mobile anuncio central por comprimento (960 de largura) ---
# >24 tam40 pop1.35=54; 11-24 tam54 pop=72.9; <=10 tam84 pop=113
for s, tam in [("PENÚLTIMA LUTA: DARKNESS!", 54), ("TEMPO ESGOTADO", 72.9),
               ("K.O.!", 113.4), ("FIM DA SOBREVIVÊNCIA", 72.9)]:
    larg = len(s) * 0.50 * tam
    chk(f"mobile anuncio '{s}' cabe (larg~{larg:.0f}<=944)", larg <= 944)
chk("mobile anuncio tamanho por comprimento",
    "anuncio.length > 24 -> 40f" in mob)

# --- 4. 3DS textos centrais: fonte sistema, tamanhos declarados ---
chk("3ds PRIMEIRO GOLPE tam40-48 centrado 480",
    'textoContornoM("PRIMEIRO GOLPE!",480,pyPg,' in ds)
chk("3ds K.O./TEMPO tam54 centrado",
    'textoContornoM(tempoRound==0?"TEMPO ESGOTADO":"K.O.!",480,250,54,' in ds)
chk("3ds combo frase tam27-30 na faixa 380",
    "tierCombo==0?27:30" in ds and "paralelogramoM(bxCombo" in ds)

# --- 5. Musica por cenario: tema certo, troca sem duplicar ---
chk("mobile tema = cenario 1..4 na luta, menu 0, splash -1",
    "cenario.coerceIn(1, 4)" in mob and "Tela.SPLASH -> -1" in mob)
chk("mobile nao duplica: guarda tema igual + para antes + geracao",
    "if (tema == musicaTema) return" in mob
    and "geracao == musicaGeracao" in mob
    and mob.count("atualizarMusica() // menu x cenario") == 1)
chk("mobile 4 temas de cenario distintos gerados",
    all(x in mob for x in ["notasTreino", "notasUsina", "notasPraca"])
    and "drone menor lento" in mob)
chk("3ds audioTick cenario na luta/menu fora, guarda igual, 1 canal",
    "cenarioAtual:MUSICA_MENU" in ds
    and "if(desejada==musicaAtual)return;" in dsa
    and "ndspChnWaveBufClear(CANAL_MUSICA);" in dsa)
chk("3ds ids cenario = ids musica (1 Usina/2 Terror/3 Pratica/4 Praca)",
    "1 Usina/2 Terror/3 Pratica/4 Praca" in ds)
chk("r36s tema = cenario 0..3 na luta, menu 0, gerador unico",
    "clampi(cenarioAtual,0,3):0" in r36
    and r36.count("musicaGera(buf,m,musicaIntensidade)") == 1)
chk("r36s tabelas por tema distintas (raiz/riff/gate)",
    "MUS_RAIZ[4][4]" in r36 and "MUS_RIFF[4][16]" in r36
    and "MUS_GATE[4]={1900,3400,1200,9000}" in r36)
chk("r36s ambiente terror vento, plateia com teto",
    "if(musicaTema==3) alvo=0.020f" in r36
    and "if(alvo>0.085f) alvo=0.085f;" in r36)
chk("sem texto do que Sombra copiou nas tres",
    "sem faixa escrita" in mob and "sem faixa escrita da copia" in r36
    and "nunca desenhado" in ds)

print(f"\n{len(falhas)} falha(s)")
raise SystemExit(1 if falhas else 0)
