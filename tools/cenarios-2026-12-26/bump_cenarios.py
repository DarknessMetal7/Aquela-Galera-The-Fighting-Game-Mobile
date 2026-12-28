#!/usr/bin/env python3
# CENARIOS_2026_12_26 bump local coerente:
# Mobile 0.261.0/code324 -> 0.262.0/code325,
# 3DS 0.237.0 -> 0.238.0, R36S 2.138.0 -> 2.139.0.
# + gfx.zip 3DS remontado (1962 entradas) e pinos.
import hashlib, pathlib, re, zipfile
H = pathlib.Path.home()
MOB = H/"workspace/jogo-luta-3ds/mobile"
DS = H/"workspace/jogo-luta-3ds/3ds"
R36 = H/"workspace/r36s-ports/aquela-galera"
NOTA = ("CENARIOS_2026_12_26: Praca da Roldao e Sala de "
        "Pratica com fundo pintado original nosso nas tres "
        "versoes (coreto/torre/fonte/barraca ao entardecer; "
        "sala com espelho/sacos/tatame sob luar), sem veu "
        "chapado nem letreiro competindo com o HUD, camadas "
        "vivas mantidas (cordoes/vagalumes/plateia da grade/"
        "poeira), procedural antigo vira reserva; Corredor "
        "do Terror conferido e mantido. So desenho/asset: "
        "gameplay/hitbox/ticks/posicoes/sprites intactos, "
        "tamanho do lutador Mobile nao mexido. ")

def sub(path, velho, novo, count=1):
    s = path.read_text(errors="surrogateescape")
    if velho not in s:
        assert novo in s, f"{path}: sem {velho[:60]!r}"
        return
    path.write_text(s.replace(velho, novo, count),
                    errors="surrogateescape")
    print("bump", path.name)

kt = MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
sub(kt, 'private val VERSAO_JOGO = "0.261.0" /* ',
    'private val VERSAO_JOGO = "0.262.0" /* ' + NOTA)
g = MOB/"app/build.gradle.kts"
sub(g, "versionCode = 324", "versionCode = 325")
sub(g, 'versionName = "0.261.0"', 'versionName = "0.262.0"')
wf = MOB/".github/workflows/build.yml"
s = wf.read_text(); wf.write_text(s.replace("0.261.0", "0.262.0")
                                  .replace("code 324", "code 325"))
print("workflow mobile")

c = DS/"source/main.c"
sub(c, '#define VERSAO_JOGO "0.237.0" /* ',
    '#define VERSAO_JOGO "0.238.0" /* ' + NOTA)
r = R36/"src/main.c"
s = r.read_text(errors="surrogateescape")
s = s.replace('#define VERSAO "2.138.0" /* ',
              '#define VERSAO "2.139.0" /* ' + NOTA, 1)
n = s.count('strcmp(VERSAO,"2.138.0")')
s = s.replace('strcmp(VERSAO,"2.138.0")', 'strcmp(VERSAO,"2.139.0")')
r.write_text(s, errors="surrogateescape")
print(f"r36s pinos strcmp trocados: {n}")

# READMEs: entrada nova no topo (historico intacto)
def readme(path, entrada, titulo_velho=None, titulo_novo=None):
    s = path.read_text(errors="surrogateescape")
    if titulo_velho and titulo_velho in s:
        s = s.replace(titulo_velho, titulo_novo, 1)
    if entrada[:40] not in s:
        linhas = s.splitlines(True)
        linhas.insert(2, "\n> " + entrada + "\n")
        s = "".join(linhas)
    path.write_text(s, errors="surrogateescape")
    print("readme", path)

readme(MOB/"README.md",
 "**0.262.0 LOCAL (PRAÇA DA ROLDÃO + SALA DE PRÁTICA NOVAS, "
 "2026-12-26, sem subir, não pronto):** fundos pintados "
 "originais nossos nas três versões (Praça ao entardecer com "
 "coreto/torre do relógio/fonte/barraca de churrasco; Sala "
 "de Prática com espelho/sacos/tatame sob luar, sai a cidade "
 "roxa chapada), sem letreiro competindo com o HUD, véu leve, "
 "cordões/vagalumes/plateia mantidos, palco por código vira "
 "reserva. Corredor do Terror conferido e mantido. Só "
 "desenho/asset; gameplay/sprites intactos. Falta aparelho e "
 "veredito do Guigo; 60%/faltam 40%.")
readme(DS/"README.md",
 "**0.238.0 LOCAL (PRAÇA DA ROLDÃO + SALA DE PRÁTICA NOVAS, "
 "2026-12-26, sem subir, não declara pronto):** mesmos fundos "
 "pintados do Mobile 0.262.0 (Praça entra no atlas de "
 "cenários, 4 imagens; plateia da grade/vagalumes por cima; "
 "Prática com espelho/sacos/tatame), gfx.zip remontado com "
 "1962 entradas. Corredor do Terror conferido e mantido. Só "
 "desenho/asset. Falta aparelho e veredito do Guigo.")
readme(R36/"README.md",
 "**v2.139.0 LOCAL (PRAÇA DA ROLDÃO + SALA DE PRÁTICA NOVAS, "
 "2026-12-26, sem subir, não declara pronto):** mesmos fundos "
 "pintados do Mobile 0.262.0 em `gamedata/cenarios/` "
 "(praca.png/treino.png) com plateia da grade/vagalumes/"
 "poeira por cima; procedural antigo vira reserva. Corredor "
 "do Terror conferido e mantido. Só desenho/asset. Falta "
 "aparelho e veredito do Guigo.",
 "(v2.138.0)", "(v2.139.0)")

# gfx.zip remontado de gfx/ (metodo das levas anteriores)
entradas = sorted(p for p in (DS/"gfx").iterdir() if p.is_file())
with zipfile.ZipFile(DS/"gfx.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in entradas:
        z.write(p, f"gfx/{p.name}")
dados = (DS/"gfx.zip").read_bytes()
metade = len(dados)//2
(DS/"tools/gfx.zip.parte1").write_bytes(dados[:metade])
(DS/"tools/gfx.zip.parte2").write_bytes(dados[metade:])
sha = hashlib.sha256(dados).hexdigest()
print(f"gfx.zip {len(entradas)} entradas {len(dados)} B sha256 {sha}")
print(f"partes {metade} + {len(dados)-metade}")

rem = DS/"tools/remontar_gfx.py"
s = rem.read_text()
s = re.sub(r"TAMANHO_ESPERADO = \d+", f"TAMANHO_ESPERADO = {len(dados)}", s)
s = re.sub(r'SHA256_ESPERADO = "[0-9a-f]+"',
           f'SHA256_ESPERADO = "{sha}"', s)
s = re.sub(r"ENTRADAS_ESPERADAS = \d+",
           f"ENTRADAS_ESPERADAS = {len(entradas)}", s)
s = s.replace("contagem de entradas (1961,", "contagem de entradas (1962,")
rem.write_text(s)
# workflow 3ds: comentario de tamanho/contagem se houver
for wf3 in (DS/".github/workflows").glob("*.yml"):
    s = wf3.read_text(errors="surrogateescape")
    s2 = s.replace("30.560.376", f"{len(dados):,}".replace(",", "."))
    s2 = s2.replace("30560376", str(len(dados)))
    s2 = s2.replace("1961 entradas", "1962 entradas")
    if s2 != s:
        wf3.write_text(s2, errors="surrogateescape")
        print("workflow 3ds", wf3.name)

# pinos de versao nos testes das levas recentes (superados)
alvos = []
alvos += list((MOB/"tools").glob("triplo*/testar_*.py"))
alvos += [MOB/"tools/usina-2026-12-26/testar_usina_2026_12_26.py"]
alvos += list((DS/"tools").glob("testar_triplo*.py"))
alvos += list((R36/"tools").glob("testar_triplo*.py"))
for p in alvos:
    s = p.read_text(errors="surrogateescape")
    s2 = (s.replace("0.261.0", "0.262.0").replace("0.237.0", "0.238.0")
            .replace("2.138.0", "2.139.0")
            .replace("versionCode = 324", "versionCode = 325")
            .replace("code 324", "code 325").replace("/324", "/325")
            .replace("30560376", str(len(dados)))
            .replace("69d30875e8554991fb192edc5e3cd0615ddafca845e6bb9fb8fa51098df82851", sha)
            .replace("1961 entradas", "1962 entradas")
            .replace("len(z.namelist()) == 1961", "len(z.namelist()) == 1962"))
    if s2 != s:
        p.write_text(s2, errors="surrogateescape")
        print("pinos", p.relative_to(H/"workspace"))
print("OK bump")
