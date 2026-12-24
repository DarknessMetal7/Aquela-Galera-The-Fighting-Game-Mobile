#!/usr/bin/env python3
"""PRIMEIRO GOLPE (first strike) em paridade nas 3 versoes:
Mobile 0.71.0 / 3DS 0.64.0 / R36S v1.45.0. Regra canonica:
primeiro acerto LIMPO de cada round (defendido/chip/escudo/
armadura nao contam; agarrao conta) = aviso PRIMEIRO GOLPE!
1,1s/66f dourado acima do contra/puniu, sino proprio, +300
pontos no Arcade (so jogador), reset a cada round, snapshot
PvP/replay aditivo. Dano/frame data/caixas intactos."""
from pathlib import Path
import sys
WS = Path.home() / "workspace"
M = (WS/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
G = (WS/"jogo-luta-3ds/mobile/app/build.gradle.kts").read_text()
D = (WS/"jogo-luta-3ds/3ds/source/main.c").read_text()
AH = (WS/"jogo-luta-3ds/3ds/source/audio.h").read_text()
AC = (WS/"jogo-luta-3ds/3ds/source/audio.c").read_text()
R = (WS/"r36s-ports/aquela-galera/src/main.c").read_text()
falhas=[]
def chk(nome,cond):
    print(("ok  " if cond else "FALHA ")+nome)
    if not cond: falhas.append(nome)
# versoes
chk("mobile >=0.71.0 (0.72 empilhada)", 'VERSAO_JOGO = "0.72.0"' in M and "versionCode = 131" in G)
chk("3ds 0.64.0", '#define VERSAO_JOGO "0.64.0"' in D)
chk("r36s 1.45.0", '#define VERSAO "1.45.0"' in R)
# regra: so acerto limpo
chk("mobile limpo", "val primeiroGolpe = !primeiroGolpeFeito &&" in M and "!defendeu && !escudado" in M)
chk("3ds limpo (ramo else)", "int primeiroGolpe=!primeiroGolpeFeito;" in D)
chk("r36s limpo (ramo else)", "int primeiroGolpe=!primeiroGolpeFeito;" in R)
# aviso 66f/1.1s + pontos 300
chk("mobile aviso 1.1s +300", "primeiroGolpeT = 1.1f" in M and "if (primeiroGolpe) pontuacaoArcade += 300" in M)
chk("3ds aviso 66f +300", "primeiroGolpeTimer=66" in D and "if(idx==1)somarPontos(300);" in D)
chk("r36s aviso 66f +300", "primeiroGolpeTimer=66" in R and "if(primeiroGolpe) extra+=300;" in R)
# reset por round
chk("mobile reset", "primeiroGolpeFeito = false; primeiroGolpeT = 0f;" in M)
chk("3ds reset", "primeiroGolpeFeito=0;primeiroGolpeTimer=0;" in D)
chk("r36s reset", "primeiroGolpeFeito=0; primeiroGolpeTimer=0;" in R)
# som proprio
chk("mobile som", '"primeiroGolpe" ->' in M and 'somLutador(atacante, "primeiroGolpe", 1f)' in M)
chk("3ds som", "SOM_PRIMEIRO_GOLPE" in AH and "primeiroGolpeSom" in AC and "SOM_PRIMEIRO_GOLPE:" in D or "primeiroGolpe?SOM_PRIMEIRO_GOLPE:" in D)
chk("r36s som", "somPrimeiroGolpe" in R and "somTom(2400,4300,240,6000,0)" in R)
# desenho + comandos
for nome,src in [("mobile",M),("3ds",D),("r36s",R)]:
    chk(nome+" aviso na tela", "PRIMEIRO GOLPE!" in src)
chk("mobile comandos", "PRIMEIRO GOLPE: o primeiro acerto limpo" in M)
chk("3ds comandos", "1º golpe limpo +300" in D)
chk("r36s comandos", "1O GOLPE LIMPO DO ROUND: +300 PONTOS" in R)
# snapshot/replay aditivo
chk("mobile campo 33", "campo 33" in M and "campos.getOrNull(33)" in M)
chk("3ds snap 196 +3", "#define SNAP_TAM 196" in D and "put8(primeiroGolpeFeito);" in D)
chk("r36s timers 29", R.count("int timers[29]")==2 and "case 26:return &primeiroGolpeTimer;" in R)
# simulacao espelhada da regra
class Round:
    def __init__(self): self.feito=False; self.pontos=0
    def hit(self,limpo,jogador=True):
        if limpo and not self.feito:
            self.feito=True
            if jogador: self.pontos+=300
            return True
        return False
r=Round()
chk("sim defendido nao abre", r.hit(False)==False and not r.feito)
chk("sim limpo abre +300", r.hit(True)==True and r.pontos==300)
chk("sim segundo nao repete", r.hit(True)==False and r.pontos==300)
r2=Round(); chk("sim cpu abre sem pontos", r2.hit(True,jogador=False)==True and r2.pontos==0)
print("FALHAS:",falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
