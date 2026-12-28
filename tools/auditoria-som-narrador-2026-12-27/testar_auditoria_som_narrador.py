#!/usr/bin/env python3
# Auditoria som/narrador 2026-12-27: BGM por cenario, efeitos,
# narrador 3/5/7+, volumes, mudo/pause nas tres versoes.
import hashlib, pathlib, re, struct, sys
R = pathlib.Path.home() / "workspace"
mob = (R/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds_main = (R/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
ds_audio = (R/"jogo-luta-3ds/3ds/source/audio.c").read_text(errors="ignore")
r36 = (R/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# pacote do narrador identico nas tres + marcos/duracao/pico
pacotes = [R/"jogo-luta-3ds/mobile/app/src/main/assets/narrador/combos.adpcm",
           R/"jogo-luta-3ds/3ds/data/narrador_combos.bin",
           R/"r36s-ports/aquela-galera/gamedata/narrador/combos.adpcm"]
hashes = [hashlib.md5(p.read_bytes()).hexdigest() for p in pacotes]
ok("pacote narrador identico nas tres", len(set(hashes)) == 1)
d = pacotes[0].read_bytes()
ok("cabecalho AGNR v1 22050Hz", d[:4] == b"AGNR" and d[4] == 1 and struct.unpack_from("<H", d, 6)[0] == 22050)
qtd = d[5]; marcos = {}; dentro = True
for i in range(qtd):
    e = 8 + i*12
    amostras, offset, nbytes = struct.unpack_from("<HII", d, e+2)
    marcos[d[e]] = amostras
    dentro &= 0 < amostras <= 44100 and offset + nbytes <= len(d)
ok("marcos 3,5,7,10,...,40", sorted(marcos) == [3,5] + list(range(7, 41, 3)))
ok("frases dentro do pacote e <=2s", dentro)
print("   duracoes 3/5/7:", [round(marcos[m]/22050, 2) for m in (3,5,7)], "s")

# emocao 3 entediado / 5 entusiasmo / 7+ empolgado (volume sobe)
ok("Mobile volume narrador 0.90/0.95/1.0", "3 -> 0.90f; 5 -> 0.95f; else -> 1.0f" in mob)
ok("R36S ganho narrador 0.90/0.95/1.0", "golpes==3?0.90f:golpes==5?0.95f:1.0f" in r36)
ok("3DS volume narrador 0.72/0.82/0.88", "marco==3?0.72f:marco==5?0.82f:0.88f" in ds_audio)
ok("Mobile TTS reserva pitch/rate 3<5<7", "setPitch(0.72f)" in mob and "setPitch(0.82f)" in mob and "0.98f +" in mob)

# marco uma vez por combo, frase nova corta a anterior
ok("Mobile marco uma vez por combo", "marco <= marcoNarradorAnunciado" in mob)
ok("R36S marco exato uma vez por combo", "comboNarradorMarco(a->combo)&&" in r36 and "narradorUltimoMarco[atk&1]=a->combo" in r36)
ok("3DS marco exato 3/5/7+3k", "comboHits==3||comboHits==5||" in ds_main)
ok("frase nova corta anterior nas tres",
   "frase nova corta a anterior" in mob and "frase nova corta a anterior" in r36
   and "frase nova corta a anterior" in ds_audio)

# BGM por cenario + menu + mudo de musica
ok("Mobile BGM cenario na luta, menu fora, splash silencio",
   "tela == Tela.LUTA || tela == Tela.ATTRACT ->" in mob and "cenario.coerceIn(1, 4)" in mob
   and "tela == Tela.SPLASH -> -1" in mob)
ok("3DS BGM cenario na luta, menu fora", "cenarioAtual:MUSICA_MENU" in ds_main)
ok("R36S BGM tema do palco na luta, Usina no menu", "clampi(cenarioAtual,0,3):0" in r36)
ok("musica desligada nao gera/toca nas tres",
   "if (!musicaLigada || !rodando) return" in mob
   and "int desejada=musicaLigada?musicaDesejada:-1;" in ds_audio
   and "if(musicaLigada) musicaGera" in r36)

# efeitos respeitam o mudo ao nascer
ok("efeito novo respeita mudo nas tres",
   mob.count("if (!somLigado) return") >= 2
   and "if(!audioOk||!somLigado)return;" in ds_audio
   and "if(!efeitosLigados) return;" in r36)

# DEFEITO: desligar o Som corta o que ja esta tocando (3DS ja fazia)
ok("3DS desligar Som corta canais de efeito",
   "desligou o Som: corta o que toca" in ds_audio)
m = re.search(r'"opcao2" -> \{?[^"\n]*', mob)
ok("Mobile desligar Som corta efeitos/narrador tocando",
   bool(m) and "pararEfeitos" in m.group(0))
ok("Mobile pausarLoop corta efeitos/narrador tocando",
   bool(re.search(r"fun pausarLoop\(\).*?pararEfeitos", mob, re.S)))
m2 = re.search(r"opcoesSel==4(?:[^\n]*\n){0,6}", r36)
ok("R36S desligar Efeitos limpa vozes tocando",
   bool(m2) and "limpaVozes" in m2.group(0))

print(f"\nFALHAS {len(falhas)}: {falhas}")
sys.exit(1 if falhas else 0)
