#!/usr/bin/env python3
"""DEFESA_AEREA_2027_01_01 (mobile).

Regra do Guigo: segurar pra tras NO AR defende medio/alto
(baixo e agarrao furam, restricao referencia KOF 96-98 sem
copiar codigo/arte); hit limpo no ar (ou lancamento)
desliga a defesa aerea ate tocar o chao. Teste host
estatico + simulacao; nao substitui o aparelho.
"""
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
src = (RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []
def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)
for trecho in [
    'DEFESA_AEREA_2027_01_01',
    'var defesaAereaProibida = false',
    '(l.noChao() ||\n            !l.defesaAereaProibida) && l.ataque == 0',
    '(alvo.noChao() || !alvo.defesaAereaProibida)',
    'if (!alvo.noChao())\n                alvo.defesaAereaProibida = true',
    'if (quebrouGuarda && !alvo.noChao())',
    'l.defesaAereaProibida = false\n                l.defesaAereaCpuDecidido = false',
    'bonecoDefendeAereo',
    'defesaAereaCpuDecidido = true',
    'ameacaAereaDemo',
    'DEFESA AÉREA: segurar pra trás no ar defende',
    '25_641_026L',
    '"0.625.0"',
]:
    checa(f'fonte: {trecho[:60]}', trecho in src)

# --- simulacao da regra (maquina de estados) ---
class Lut:
    def __init__(self):
        self.no_ar=False; self.proibida=False
        self.hitstun=0; self.blockstun=0
    def pular(self): self.no_ar=True
    def pousar(self):
        self.no_ar=False; self.proibida=False
    def defender(self, altura):  # 0 medio 1 baixo 2 alto 3 agarrao
        if altura==3: return False
        if self.no_ar and self.proibida: return False
        if altura==1 and self.no_ar: return False
        if self.hitstun>0: return False
        return True
    def contato(self, altura, defendendo):
        if defendendo and self.defender(altura):
            self.blockstun=12; return "defendeu"
        self.hitstun=13
        if self.no_ar: self.proibida=True
        return "limpo"
    def lancar(self):  # hit no chao que lanca
        self.hitstun=13; self.no_ar=True; self.proibida=True

l=Lut(); l.pular()
checa("sim: tras no ar defende medio", l.contato(0,True)=="defendeu" and l.blockstun==12)
checa("sim: blockstun nao desliga defesa aerea", not l.proibida)
l.blockstun=0
checa("sim: defende de novo no mesmo voo", l.contato(2,True)=="defendeu")
checa("sim: baixo fura no ar", l.contato(1,True)=="limpo")
checa("sim: hit no ar desliga defesa", l.proibida)
l.hitstun=0  # hitstun acabou ainda no ar
checa("sim: sem hitstun no ar continua sem defender", not l.defender(0))
checa("sim: segundo hit entra limpo segurando tras", l.contato(0,True)=="limpo")
l.hitstun=0; l.pousar()
checa("sim: pouso reseta, defende no chao", l.defender(0) and l.defender(1))
l.pular()
checa("sim: novo voo defende de novo", l.defender(0))
checa("sim: agarrao fura no ar", l.contato(3,True)=="limpo" and l.proibida)
l2=Lut(); l2.lancar(); l2.hitstun=0
checa("sim: lancado pelo hit nao defende ate pousar", not l2.defender(0))
l2.pousar(); checa("sim: lancado pousou, defende", l2.defender(0))
# ritmo 0,65: 39 ticks/s; blockstun 12f dura 12/39 s na tela
checa("sim: ritmo 0,65 (39 ticks/s)", abs(60*0.65-39)<1e-9)
print(f"blockstun soco 12f a 0,65x = {12/39:.3f}s de tela")

if falhas:
    print(str(len(falhas))+" FALHA(S)"); sys.exit(1)
print("DEFESA AEREA mobile: TUDO OK")
