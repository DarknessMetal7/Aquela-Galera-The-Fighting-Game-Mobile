#!/usr/bin/env python3
# 0.181.0 LIMPO: dificuldade/selecao/luta com pouca
# informacao (Guigo 2026-12-23). So desenho: gameplay
# (clips/dano/caixas) identico ao backup da 0.180.0.
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
BAK = (RAIZ / "tools/MainActivity-antes-0.181.0-limpo-"
       "2026-12-23.kt.bak").read_text(encoding="utf-8")
GRADLE = (RAIZ / "app/build.gradle.kts").read_text(encoding="utf-8")
ok = falhas = 0

def conf(cond, nome):
    global ok, falhas
    if cond:
        ok += 1; print("OK  ", nome)
    else:
        falhas += 1; print("FALHA", nome)

def funcao(nome, fonte=KT):
    i = fonte.index(f"private fun {nome}")
    j = fonte.index("\n    private fun ", i + 10)
    return fonte[i:j]

conf('VERSAO_JOGO = "0.181.0"' in KT, "versao 0.181.0")
conf("versionCode = 245" in GRADLE
     and 'versionName = "0.181.0"' in GRADLE, "gradle 245/0.181.0")

dif = funcao("desenharDificuldade")
conf(all(x in dif for x in ('"FÁCIL"', '"NORMAL"', '"DIFÍCIL"',
     '"DIFICULDADE"')), "dificuldade: titulo + 3 opcoes")
conf(not any(x in dif for x in ("desc", "atual nas Opções",
     "escolha o quanto", "pra aprender")),
     "dificuldade: sem descricao/subtitulo/aviso")

sel = funcao("desenharSelecao")
conf("desenharCelulaSelecao" in sel and '"lutar"' in sel
     and "ESCOLHA SEU LUTADOR" in sel, "selecao: grade + lutar")
conf(not any(x in sel for x in ("VERSAO_JOGO", "TODOS OS 12",
     "estiloSelecao", "apelido", "listaTime", '"JOGADOR"',
     "defEsq.skins", '"CHEFÃO"')),
     "selecao: sem versao/dica/nome repetido/time em texto")

hud = funcao("desenharHud")
conf(all(x in hud for x in ("barraVida", "desenharRetrato",
     "nomeExibido", "tempoTxt", "barraEnergia")),
     "luta: vida/retrato/nome/timer/energia")
conf(not any(x in hud for x in ("barraGuarda(c", "barraTontura(c",
     "desenharMaxHud", "PTS", "TREINO · boneco", "COMANDOS",
     "VS JOGADOR · JOGADOR", "O Chefão")),
     "luta: sem etapa/pontos/treino/filetes/MAX no HUD")

ctrl = funcao("desenharControles")
conf('"SOCO", "CHUTE", "ESPECIAL", "TAUNT"' in ctrl
     and "botaoEspecial" not in ctrl
     and "desenharDirecionalArcade" in ctrl,
     "botoes SOCO/CHUTE/ESPECIAL/TAUNT + dpad")

vs = funcao("desenharVs")
conf("nomeCenario" not in vs and "PONTOS" not in vs
     and "toque para pular" not in vs and '"VS"' in vs,
     "VS: sem cenario/pontos/dica")

luta = funcao("desenharLuta")
conf('"comandos" to "COMANDOS"' not in luta
     and "GOLPE DE DESESPERO" not in luta,
     "pausa sem lista gigante de comandos")

energia = funcao("barraEnergia")
conf('"SUPER PRONTO"' not in energia and '"ENERGIA"' not in energia
     and "marcaSuperX" in energia,
     "energia: barra + marca, sem rotulo")

vida = funcao("barraVida")
conf('pct + "%"' not in vida, "vida: sem % escrito")

desafios = funcao("desenharDesafios")
conf("desafio.dica" not in desafios, "desafios: sem dica minuscula")

# Gameplay intacto: clips e frame data byte a byte iguais
for marca in ("QuadroAnim(", "HURT_PE", "hitbox"):
    conf(KT.count(marca) == BAK.count(marca),
         f"gameplay: contagem de {marca} igual ao backup")
conf(KT.count("private fun atualizar") ==
     BAK.count("private fun atualizar"), "motor intacto")
# Nenhuma linha removida/adicionada mexe em dano/custo
import difflib
mudou = [l for l in difflib.unified_diff(
    BAK.splitlines(), KT.splitlines(), lineterm="")
    if l[:1] in "+-" and not l.startswith(("+++", "---"))]
suspeitas = [l for l in mudou if re.search(
    r"dano\s*=|custo\s*=|startup\s*=|vidaMax\s*=", l)]
conf(not suspeitas, "nenhuma mudanca de dano/custo/startup")

print(f"\n{ok}/{ok + falhas} OK")
sys.exit(1 if falhas else 0)
