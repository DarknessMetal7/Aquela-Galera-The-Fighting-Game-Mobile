#!/usr/bin/env python3
# Auditoria VS/entrada/taunt/vitoria por personagem (2026-12-27).
# Le as tres fontes e confere nome/retrato/frase batendo nos 11
# jogaveis (Jhonatan fora), sem texto estourando o painel.
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parents[4]
MOB = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (RAIZ / "r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")

falhas = []
total = 0
def ok(cond, msg):
    global total
    total += 1
    if not cond:
        falhas.append(msg)

# Frases canonicas: taunt (10; Darkness/Sombra solo = marca no
# Mobile, sem texto nas irmas por fonte) e vitoria (11).
TAUNT = {
 "BATUTA": "Death metal punk!",
 "NUSCAS": "Giro, troco de lado e já era!",
 "PIU": "Qua-qua! Tô me esforçando, calma!",
 "MUSHI": "Talento eu tenho! Vem que eu projeto, amigo!",
 "ALEX": "Eu já venci um dragão, juro! Podem concordar!",
 "JÃO": "Diagnosticado. Sem mimimi, próximo.",
 "RAFAEL": "Falei que eu ganhava, falei ou não falei?!",
 "GIL": "No ritmo, sem perder o passo!",
 "PV": "Pvoi no talo! Vem que eu tô acelerado!",
}
VITORIA = [
 "A lua viu. A garra decidiu.", "Barba, peso e Punho Sísmico!",
 "Girou, girou e derrubou!", "Qua?! No beat, sempre!",
 "Judô de verdade não pede licença.", "Some, volta e resolve.",
 "Diagnosticado, sem mimimi!", "Falei, falei e ganhei!",
 "No ritmo, até o fim!", "Pvoi no talo, sem freio!",
 "A sombra também é da galera.",
]
for nome, frase in TAUNT.items():
    ok(len(frase) <= 45, f"taunt {nome} longa demais p/ tela: {len(frase)}")
    for rot, fonte in [("Mobile", MOB), ("3DS", DS), ("R36S", R36)]:
        ok(frase in fonte, f"frase taunt {nome} ausente no {rot}")
for frase in VITORIA:
    ok(len(frase) <= 33, f"vitoria longa demais p/ painel: {frase}")
    for rot, fonte in [("Mobile", MOB), ("3DS", DS), ("R36S", R36)]:
        ok(frase in fonte, f"frase vitoria ausente no {rot}: {frase}")

# Desenho das frases (nao so a tabela): taunt na luta nas tres,
# vitoria na tela de fim nas tres.
ok("fraseTaunt" in MOB, "Mobile sem fraseTaunt")
ok("fraseTauntQuem" in DS, "3DS sem fraseTauntQuem (taunt mudo)")
ok("fraseTauntCh" in R36, "R36S sem fraseTauntCh (taunt mudo)")
ok("fraseVitoriaNome" in MOB, "Mobile sem fraseVitoriaNome (vitoria muda)")
ok("fraseVitoriaQuem" in DS, "3DS sem fraseVitoriaQuem (novos/Sombra mudos)")
ok("fraseVitoria(F[vencedor]" in R36, "R36S sem frase de vitoria no fim")
# Nada escrito do que o Sombra copiou: frase dele e a dele.
ok("A sombra também é da galera." in MOB and "A sombra também é da galera." in DS,
   "frase do Sombra nao canonica")

# VS: nome completo igual Mobile=3DS nos 11; R36S cabe no painel
# de 264 (textoLarg escala 2 = n*12-2), Piu encurtado declarado.
nomes_mob = re.findall(r'nomeCompleto = "([^"]+)"', MOB)
ok(len(nomes_mob) == 12, f"Mobile nomeCompleto {len(nomes_mob)} != 12")
fichas = re.findall(r'\{"([A-ZÃÕ ]+)","[^"]+","[^"]+","([^"]+)",\d', DS)
nomes_ds = [c for _, c in fichas]
ok(len(nomes_ds) == 12, f"3DS FICHAS completo {len(nomes_ds)} != 12")
ok(nomes_mob == nomes_ds, f"VS nome Mobile != 3DS: {nomes_mob} vs {nomes_ds}")
m = re.search(r'CHAR_FULL\[NCHAR\] = \{([^}]+)\}', R36, re.S)
full_r36 = re.findall(r'"([^"]+)"', m.group(1)) if m else []
ok(len(full_r36) == 11, f"R36S CHAR_FULL {len(full_r36)} != 11")
for nome in full_r36:
    ok(len(nome) * 12 - 2 <= 264, f"R36S VS nome estoura painel: {nome}")
# titulo no VS: 3DS ja tinha, Mobile passa a ter igual
ok("FICHAS[l->quem].titulo" in DS, "3DS VS sem titulo")
ok("l.def.titulo" in MOB.split("fun desenharVs")[1].split("fun desenharComandos")[0],
   "Mobile VS sem titulo (3DS tem)")

# Retrato bate com o lutador: pasta unica (Mobile), retratoIdx
# (3DS: 6 antigos + novos -1 + Sombra 11), CHAR_DIR unico (R36S).
pastas = re.findall(r'pasta = "([^"]+)"', MOB)
ok(len(pastas) == 12 and len(set(pastas)) == 12, f"Mobile pastas {pastas}")
ok("retratoIdx(int q){return q==6?11:(q<6?q:q-1);}" in DS,
   "3DS retratoIdx fora do mapa do atlas")
m = re.search(r'CHAR_DIR\[NCHAR\+1\]\s*= \{([^}]+)\}', R36, re.S)
dirs = re.findall(r'"([^"]+)"', m.group(1)) if m else []
ok(len(dirs) == 12 and len(set(dirs)) == 12, f"R36S CHAR_DIR {dirs}")

# Entrada/taunt/vitoria: clip proprio dos 11 no Mobile (clipCena),
# assinatura 0-5 + novos no 3DS, base valida no R36S.
clip_cena = MOB.split("private fun clipCena")[1].split("private fun duracaoClipCena")[0]
for tipo in ["entrada", "taunt", "vitoria"]:
    trecho = clip_cena.split(f'"{tipo}" -> when')[1].split("else ->")[0]
    for nome in ["DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX",
                 "ASSOMBRADO", "JÃO", "RAFAEL", "GIL", "PV"]:
        ok(f'"{nome}"' in trecho, f"Mobile clipCena {tipo} sem {nome}")
for quem in range(6):
    ok(f"l->quem=={quem}&&(baseId==CLIP_ENTRADA" in DS,
       f"3DS assinatura entrada/taunt/vitoria sem quem {quem}")
ok("l->quem>=7&&(baseId==CLIP_ENTRADA" in DS, "3DS novos sem assinatura")
ok("BASE[11]={0,1,2,3,4,5,5,4,2,1,3}" in R36, "R36S chBaseClip mudou")

# Jhonatan fora das listas ativas.
ok("ATIVOS[N_ATIVOS]={0,1,2,3,4,5,6,8,9,10}" in R36, "R36S ATIVOS com Jhonatan")
ok("ORDEM_SELECAO[N_GRADE]={\n 0,1,2,3,4,5,7,9,10,11,6}" in DS,
   "3DS grade com Jhonatan ou ordem mudada")

# Token da auditoria nas tres fontes (versao bumpada).
for rot, fonte in [("Mobile", MOB), ("3DS", DS), ("R36S", R36)]:
    ok("AUDITORIA_VS_ENTRADA_TAUNT_VITORIA_2026_12_27" in fonte,
       f"token da auditoria ausente no {rot}")

print(f"checagens: {total}")
if falhas:
    print(f"FALHAS {len(falhas)}")
    for f in falhas:
        print(" -", f)
    sys.exit(1)
print("FALHAS 0")
