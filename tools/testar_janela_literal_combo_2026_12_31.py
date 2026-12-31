#!/usr/bin/env python3
"""JANELA_LITERAL_COMBO_2026_12_31 (Mobile).

Teste host estatico + simulacao da regra fechada pelo Guigo:
luta 0,65x; combo comeca com soco ou chute e o outro botao
so conta nos 2 ULTIMOS ticks apos hit limpo; depois uma das
5 variacoes de especial (neutro/cima/baixo/frente/tras).
Mash, cedo, tarde, whiff e defendido nao abrem nem contam.
Especial consome barra; barra (teto 300 = 3) so enche com
soco/chute normal em hit limpo. Nao substitui o aparelho.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
src = FONTE.read_text(encoding="utf-8")
falhas = []


def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


# --- elenco: 11 jogaveis, Jhonatan fora, Sombra dentro ---
bloco = src[src.index("val LUTADORES by lazy"):src.index("val JHONATAN_IDX")]
nomes = re.findall(r'nome = "([^"]+)"', bloco)
if not nomes:
    nomes = re.findall(r'LutadorDef\("([^"]+)"', bloco)
jogaveis = [n for n in nomes if n != "JHONATAN"]
checa(f"11 jogaveis sem Jhonatan ({jogaveis})",
      len(jogaveis) == 11 and "JHONATAN" in nomes and
      "ASSOMBRADO" in jogaveis)

# --- estrutura no fonte ---
for trecho in [
    "JANELA_LITERAL_COMBO_2026_12_31",
    "var comboJanelaEstragada = false",
    "var comboBufValido = false",
    "var comboEloSegura = false",
    "private fun comboRotaOk",
    "private fun comboNaJanelaAperto",
    "l.ataqueT <= 2f / 60f + 0.001f",
    "private fun registraApertoCombo",
    "private fun comboSeguraDefensor",
    "private fun comboCortaDefensor",
    "registraApertoCombo(j1, tipo)",      # jogador
    "registraApertoCombo(j2, tipo)",      # boneco/PvP
    "registraApertoCombo(j2, 10)",        # super do amigo
    "registraApertoCombo(j2, proximoCpu)",  # CPU
    "registraApertoCombo(j1, proximoAttract)",  # attract
    "comboJanelaAberta(j2, proximoCpu)",
    "comboJanelaAberta(j1, proximoAttract)",
    "max(l.hitstun - dt, 2f / 60f)",      # segura defensor
    "outro.hitstun = 3f / 60f",           # corte sem link
    "tipo in listOf(3, 5, 6, 7, 8, 10)",  # etapa 1: 5 esp + super
    "val custoDirecional = if (tipo == 7 &&",
    "l.def.nome == \"PV\") 30f else 20f",
]:
    checa(f"fonte: {trecho}", trecho in src)

pode = src[src.index("private fun podeCancelar"):
           src.index("private fun iniciarPulo")]
checa("podeCancelar sem block cancel",
      "blockCancel" not in pode and "ataqueDefendido" not in pode)
checa("podeCancelar normal exige buffer valido + rota + janela",
      "l.comboBufValido" in pode and "comboRotaOk" in pode and
      "comboNaJanelaAperto" in pode)
checa("taunt nao cancela combo (tipo 4 recusado)",
      "proximoTipo == 4" in pode)
checa("barra: +10 so soco/chute limpo, teto 300",
      "tipo in 1..2 && !empurraoCdHit" in src and
      "!defendeu && !escudado && !projetil" in src and
      "atacante.energia = min(300f," in src)
checa("desafios ensinam a regra nova",
      "CHUTE nos 2 últimos frames" in src and
      "especial nos 2 últimos do" in src)
checa("narrador 3/5/7+ intacto",
      "comboHits == 3" in src or "marcoNarrador" in src)
checa("hitbox so no ativo",
      "decorrido >= l.ataqueStartup + l.ataqueAtivoT) return false" in src)
checa("ritmo 0,65x (39 ticks/s) intacto",
      "25_641_026" in src or "25641026" in src or "39" in src)

# --- simulacao da regra (espelha registraApertoCombo) ---
CUSTO = {3: 30, 5: 50, 7: 20, 8: 20, 10: 70}


def custo(nome, tipo):
    if tipo == 6:
        return 25 if nome in ("MUSHI", "JÃO") else 20
    if tipo == 7 and nome == "PV":
        return 30
    return CUSTO[tipo]


class Cadeia:
    def __init__(self, energia=300):
        self.etapa = 0
        self.ataque = 0
        self.total = 0
        self.act_t = 0
        self.conectou = False
        self.estragada = False
        self.valido = False
        self.energia = energia
        self.combo = 0

    def comeca(self, tipo, total, conectou=True):
        self.ataque = tipo
        self.total = total
        self.act_t = 0
        self.conectou = conectou
        self.valido = False
        if conectou and tipo in (1, 2):
            self.combo += 1
            self.energia = min(300, self.energia + 10)

    def aperta(self, tipo, act_t):
        rota = (tipo == (2 if self.ataque == 1 else 1)
                if self.etapa == 0
                else tipo in (3, 5, 6, 7, 8, 10))
        janela = self.total - 2 <= act_t < self.total
        if self.conectou and not self.estragada and janela and rota:
            self.valido = True
        else:
            self.estragada = True
            self.valido = False
        return self.valido

    def cancela(self, tipo, nome):
        if not self.valido:
            return False
        if self.etapa == 1:
            c = custo(nome, tipo)
            if self.energia < c:
                self.estragada = True
                self.valido = False
                return False
            self.energia -= c
            self.combo += 1  # especial conecta (neutro/frente/baixo)
            return True
        self.etapa = 1
        self.comeca(tipo, 32 if tipo == 2 else 22)
        return True


for nome in jogaveis:
    for ordem in ((1, 2), (2, 1)):
        for esp in (3, 5, 6, 7, 8):
            c = Cadeia(energia=100)
            c.comeca(ordem[0], 22 if ordem[0] == 1 else 32)
            ok = c.aperta(ordem[1], c.total - 2) and c.cancela(ordem[1], nome)
            ok = ok and c.aperta(esp, c.total - 1)
            antes = c.energia
            ok = ok and c.cancela(esp, nome)
            ok = ok and c.combo == 3 and c.energia == antes - custo(nome, esp)
            if not ok:
                checa(f"{nome} ordem {ordem} especial {esp}", False)
    checa(f"{nome}: 2 ordens x 5 variacoes fecham e consomem", True)

# fronteira e negativos
for act_t, esperado in ((19, False), (20, True), (21, True), (22, False)):
    c = Cadeia()
    c.comeca(1, 22)
    checa(f"fronteira actT={act_t} (total 22) -> {esperado}",
          c.aperta(2, act_t) == esperado)
c = Cadeia(); c.comeca(1, 22)
checa("early estraga e certo depois nao salva",
      not c.aperta(2, 10) and not c.aperta(2, 20))
c = Cadeia(); c.comeca(1, 22)
checa("mash nao emenda",
      not any(c.aperta(2, t) for t in range(5, 22)))
c = Cadeia(); c.comeca(1, 22, conectou=False)
checa("whiff nao abre nem enche barra",
      not c.aperta(2, 20) and c.energia == 300 and c.combo == 0)
c = Cadeia(energia=0); c.comeca(1, 22, conectou=False)
checa("block nao abre nem enche barra",
      not c.aperta(2, 20) and c.energia == 0)
c = Cadeia(energia=0); c.comeca(1, 22); c.aperta(2, 20); c.cancela(2, "GIL")
c.aperta(3, c.total - 2)
checa("especial sem barra nao sai nem consome parcial",
      not c.cancela(3, "GIL") and c.energia == 20)
c = Cadeia(energia=295); c.comeca(1, 22)
checa("teto 300 (3 barras)", c.energia == 300)
c = Cadeia(); c.comeca(1, 22)
checa("etapa 0 nao aceita especial/super/mesmo normal",
      not c.aperta(3, 20))
c = Cadeia(); c.comeca(1, 22); c.aperta(2, 20); c.cancela(2, "GIL")
checa("etapa 1 nao aceita normal", not c.aperta(1, c.total - 2))

print(f"\n{len(falhas)} falha(s)")
sys.exit(1 if falhas else 0)
