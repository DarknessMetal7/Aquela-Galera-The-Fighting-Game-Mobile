#!/usr/bin/env python3
"""Auditoria entrada/buffer/comandos especiais (2026-12-27).

Simulacao em host a partir das constantes/ordem reais do codigo das
tres versoes: buffer 8f (inclusive no hitstop/congelada), comando do
SUPER (baixo,frente x2), dash de toque duplo e especial direcional.
Host apenas; nao prova aparelho.
"""
import re
from pathlib import Path

W = Path.home() / "workspace"
mob = (W / "jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/"
       "guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W / "jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (W / "r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok:
        falhas.append(nome)

# --- 1. buffer unico de 8f nas tres ---
chk("mobile buffer 8f", "bufferT = 8f / 60f" in mob)
chk("3ds buffer 8f", "bufTimerF[idx]=8" in ds)
chk("r36s buffer 8f", "f->bufT=8" in r36)

# --- 2. aperto durante hitstop/congelada nao se perde ---
# Mobile: apertar() guarda no buffer por evento; atualizar retorna no
# hitstop antes de decair o buffer. R36S: capturaBuffer no ramo do
# hitstop/congelada. 3DS: precisa capturar antes dos returns do freeze.
chk("mobile guarda aperto no hitstop (evento + decay depois)",
    "bufferNome = nome; bufferTipo = tipo" in mob and
    mob.find("if (hitstopT > 0f)") < mob.find("if (bufferT > 0f) bufferT -= dt"))
chk("r36s captura buffer no hitstop/congelada",
    "capturaBuffer(&F[p],&in[p])" in r36 and
    r36.find("capturaBuffer(&F[p],&in[p])") <
    r36.find("if(hitstop>0){ hitstop--;"))
cong = ds[ds.find("if(superCongelada>0&&fase==FASE_LUTANDO)"):]
cong = cong[:cong.find("if(fase==FASE_VS)")]
hit = ds[ds.find("if(impactoFlash>0)impactoFlash-=9;"):]
hit = hit[:hit.find("if(comboTimer>0")]
chk("3ds captura buffer na congelada do super",
    "capturarBufferCongelado(down,held)" in cong)
chk("3ds captura buffer no hitstop",
    "capturarBufferCongelado(down,held)" in hit)
helper = ds[ds.find("static void capturarBufferCongelado"):]
helper = helper[:900]
chk("3ds captura congelada traduz e guarda 8f sem tonto/guarda quebrada",
    "traduzirControles(down,held,&dL,&hL)" in helper and
    "bufTimerF[idx]=8" in helper and
    "lut[idx].tonto>0" in helper and
    "lut[idx].guardaQuebrada>0" in helper and
    "attractAtivo" in helper and "replayAtivo" in helper)

# --- 3. dash de toque duplo: mesma janela nas tres ---
# simulacao: dois toques com 18f de intervalo (0,30s) tem que dar dash
# nas tres; com 25f nao pode dar em nenhuma.
janela_mob = 0.32 * 60
m = re.search(r"frame-ultimoToqueFrameF\[idx\]<=(\d+)", ds)
janela_ds = int(m.group(1)) if m else -1
janelas_r36 = [int(x) for x in
               re.findall(r"cenaFrame-f->last(?:Back|Fwd)Tap<=(\d+)", r36)]
chk(f"janela dash mobile {janela_mob:.1f}f 3ds {janela_ds}f r36s {janelas_r36}",
    janela_ds >= 18 and len(janelas_r36) == 2 and
    all(18 <= j <= 20 for j in janelas_r36))
for intervalo, esperado in [(10, True), (18, True), (25, False)]:
    resultados = [intervalo <= janela_mob, intervalo <= janela_ds] + \
                 [intervalo <= j for j in janelas_r36]
    chk(f"dash intervalo {intervalo}f -> {esperado} nas tres {resultados}",
        all(r == esperado for r in resultados))

# dash nao sai agachado nem no ar (sem comando fantasma)
seg_r36 = r36[r36.find("if(f->act==ACT_NONE&&f->bufT>0)"):]
seg_r36 = seg_r36[:seg_r36.find("/* movimento horizontal")]
chk("r36s dash tras exige chao e nao agachado",
    "pback&&f->y==0&&!f->crouch" in seg_r36)
chk("r36s toque frente exige chao e nao agachado",
    "pfwd&&f->y==0&&!f->crouch" in seg_r36)
chk("3ds dash exige chao e nao agachado",
    "if(humano&&l->y==0&&!l->agachado&&!cancelando)" in ds)
# Mobile: agachado precisa ser o do quadro atual antes do dash/pulo,
# senao soltar o baixo + tocar (ou cima com baixo segurado, SOCD)
# perde o comando pro agachado velho do quadro anterior.
ent = mob[mob.find("private fun entradaLutador"):]
ent = ent[:ent.find("private fun cpuNoCanto")]
chk("mobile agachado atual antes do dash/pulo",
    0 <= ent.find("l.agachado = baixo") <
    ent.find("if (apertou != 0") and
    ent.find("l.agachado = baixo") < ent.find("iniciarPulo(l,"))

# --- 4. comando do SUPER: janela total 48f, pronto 14f nas tres ---
chk("mobile super janela 48f pronto 14f",
    "l.superJanelaT > 48f / 60f" in mob and
    "l.superProntoT = 14f / 60f" in mob)
chk("r36s super janela 48f pronto 14f",
    "++f->superT>48" in r36 and "f->superProntoT=14" in r36)
alim = ds[ds.rfind("static void alimentarSequenciaSuper"):]
alim = alim[:1400]
chk("3ds super janela total 48f (nao 20f por passo)",
    "l->superSeqTimer=48" in alim and "20" not in alim)
chk("3ds super pronto 14f", "l->superSeqTimer=14" in alim)
chk("3ds super expira e rearma com baixo segurado (token limpo)",
    "l->superToken=0" in alim)

def super_canonico(tempos):
    """baixo,frente,baixo,frente nos tempos dados: completa se o
    ultimo passo cai dentro da janela total de 48f do primeiro."""
    return tempos[-1] - tempos[0] <= 48
chk("super rapido 0/6/12/18 completa", super_canonico([0, 6, 12, 18]))
chk("super lento 0/20/40/60 nao completa (sem fantasma)",
    not super_canonico([0, 20, 40, 60]))

# --- 5. especial direcional: prioridade cima>baixo>frente>tras ---
tipo = mob[mob.find("private fun tipoAcaoAtual"):]
tipo = tipo[:tipo.find("private fun executarAcao(")]
tipo = tipo[tipo.find("l.superProntoT > 0f"):]  # ramo do especial
ordem = [tipo.find("l.superProntoT > 0f"), tipo.find('apert.contains("cima")'),
         tipo.find('apert.contains("baixo")'),
         tipo.find("(frente == 1 && apert.contains(\"dir\"))"),
         tipo.find("(frente == 1 && apert.contains(\"esq\"))")]
chk("mobile especial super>cima>baixo>frente>tras",
    all(x >= 0 for x in ordem) and ordem == sorted(ordem))
disp = ds[ds.find("else if(esp&&l->superSeq>=6"):]
disp = disp[:900]
chk("3ds especial super>unico>baixo>frente>tras",
    disp.find("iniciarSuper(idx)") < disp.find("golpeUnico(idx)") <
    disp.find("esp&&baixo") < disp.find("frenteX") <
    disp.find("trasX"))
chk("r36s especial variante frente/tras do aperto guardada",
    "espVariantePendente[f==&F[0]?0:1]=" in r36)

# --- 6. SOCD ultima apertada segue nas tres (auditoria anterior) ---
chk("socd ultima apertada nas tres",
    "resolverDirecoesSocd" in mob and "resolverDirecoesSocd" in ds
    and "resolverSOCD" in r36)

print(f"\nFALHAS {len(falhas)}")
raise SystemExit(1 if falhas else 0)
