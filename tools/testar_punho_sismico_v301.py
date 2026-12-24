#!/usr/bin/env python3
"""Testes estaticos da 0.30.1 (Punho Sismico do Batuta).
Sem compilador Kotlin local: confere no MainActivity.kt que
so o Batuta solta projetil, com o nome exato aprovado, que
ombrada/armadura/agarrao seguem, que o nome antigo nao esta
em tela/comandos/README e que os outros estilos nao voltaram
a soltar projetil."""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text()
GRADLE = (RAIZ / "app/build.gradle.kts").read_text()
README = (RAIZ / "README.md").read_text()
falhas = []

def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)

ok('versionName = "0.30.1"' in GRADLE and
   "versionCode = 80" in GRADLE, "versao 0.30.1 / code 80")

# Nome exato aprovado, em rotulo/botao/comandos/README
ok('"Punho Sísmico"' in KT, "rotulo exato 'Punho Sísmico'")
ok('"Punho Sísmico Forte"' in KT, "rotulo do forte")
ok('botaoEspecial = "SÍSMICO"' in KT, "botao SÍSMICO")
ok("Punho Sísmico do BATUTA é o único projétil" in KT,
   "comandos: unico projetil")
ok("Punho Sísmico" in README.splitlines()[2],
   "README abre com Punho Sísmico")

# Nome antigo fora de tela/comandos/README/codigo
visivel = re.findall(r'"([^"]*)"', KT)
ok(not any("onda death" in t.lower() for t in visivel),
   "sem nome antigo em texto visivel")
ok("onda death" not in KT.lower(), "sem nome antigo no KT")
ok("onda death" not in README.lower(),
   "sem nome antigo no README")
ok("ondaRiff" not in KT, "campo antigo renomeado")

# So o Batuta agenda/solta projetil
ok(KT.count("projetilPendente = true") == 1,
   "um unico lugar agenda projetil")
ok('if (l.def.nome != "BATUTA") return' in KT,
   "soltarProjetil so do Batuta")
ok("punhoSismico = true, forte = forte" in KT,
   "spawn marcado Punho Sismico")
for tema in ["folhaTech = l.def.nome",
             "raioCibernetico = l.def.nome",
             "notaMusical = l.def.nome",
             "chamaTrevas = l.def.nome"]:
    ok(tema not in KT, f"sem spawn de {tema.split()[0]}")
# Darkness garras sem projetil/bola roxa, Nuscas sem computador
ok("Garras das Trevas" in KT and "desenharTrilhasGarra" in KT,
   "garras do Darkness intactas")
ok(not any(t in v for v in visivel for t in
           ["CARREGANDO", "OVERCLOCK", "Teclado Voador",
            "Ninguém solta projétil"]),
   "textos removidos nao voltaram")

# Custo/dano/queda coerentes (30/14, forte 50/20 derruba)
ok("when (tipo) { 3 -> 30f; 5 -> 50f" in KT,
   "custo especial 30 / forte 50")
ok("l.golpeDano = if (forte) 20f else 14f" in KT,
   "dano Punho 14 / forte 20")
ok("if (forte) 20f else 14f" in KT and
   "alvo.caido = true; alvo.caidoT = 0f" in KT,
   "forte derruba no acerto")
ok("l.golpeAlcance = 0f // sem hitbox corpo a corpo" in KT,
   "sem hitbox corpo a corpo no especial do Batuta")

# Contato real, clash, cancel so no hit
ok("caixasColidem(caixaProj, hurtAlvo)" in KT,
   "hitbox do projetil x hurtbox")
ok("projeteis opostos se ANULAM" in KT, "clash mantido")
ok("if (!l.ataqueConectou) return false" in KT,
   "cancel so no hit")
ok("if (atacante.ataque == tipo && !defendeu && !escudado)"
   in KT, "defendido nao abre cancel")

# Ombrada/armadura/agarrao mantidos
ok('"Ombrada Avançando"' in KT, "ombrada no frente+especial")
ok("Armadura leve do Batuta" in KT and
   'alvo.ataque == 7' in KT, "armadura leve na ombrada")
ok('"Agarrão Forte"' in KT, "agarrao forte mantido")

# CPU/attract usam e defendem
ok("Batuta CPU solta o Punho Sismico" in KT,
   "CPU Batuta solta de longe/medio")
ok("Batuta no attract solta o Punho Sismico" in KT,
   "attract Batuta solta")
ok("Defender de projetil" in KT, "CPU defende do projetil")
ok("!batutaCpu" in KT, "outros nao soltam especial de longe")

# PvP aditivo e tamanho/logo intocados (checagem de texto)
ok("flags = flags or 16" in KT and "flags = flags or 32" in KT,
   "snapshot PvP flag 16 + bit 32 forte")
ok("alturaEscala = 1.06f" in KT, "Batuta tamanho do Mushi")
ok((RAIZ / "renders/137-batuta-punho-sismico-alex.png").exists()
   and (RAIZ / "renders/138-batuta-punho-sismico-forte-mushi.png")
   .exists(), "renders 137-138 existem")

print("\n%d falhas" % len(falhas))
sys.exit(1 if falhas else 0)
