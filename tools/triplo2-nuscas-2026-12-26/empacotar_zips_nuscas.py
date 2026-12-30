"""Prepara subida (NAO sobe): acrescenta os 24 n2_* do Nuscas aos
zips sprites-nuscas-parte<N>.zip (ultima parte se couber em ~11MB,
senao parte nova), atualiza a entrada card_frente do Nuscas no zip
que a contem (card de frente novo) e atualiza contagens do
workflow. Molde: triplo4-batuta empacotar. Idempotente."""
import json, re, zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
MAN = json.loads((Path(__file__).parent
                  / "manifesto-assets.json").read_text())
LIMITE = 11_500_000
arquivos = [i["arquivo"] for i in MAN["poses"]]

partes = sorted((MOB / "tools").glob("sprites-nuscas-parte*.zip"),
                key=lambda p: int(re.search(r'parte(\d+)',
                                            p.name).group(1)))
existentes = set()
for z in partes:
    with zipfile.ZipFile(z) as zz:
        existentes.update(zz.namelist())
pendentes = [a for a in arquivos if a not in existentes]
if not pendentes:
    print("nuscas ja empacotado")
else:
    atual = partes[-1]
    for rel in pendentes:
        dados = (MOB / "app/src/main/assets" / rel).read_bytes()
        if atual.stat().st_size + len(dados) > LIMITE:
            n = int(re.search(r'parte(\d+)', atual.name).group(1)) + 1
            atual = MOB / "tools" / f"sprites-rodolpho-parte{n}.zip"
            print("nova parte", atual.name)
        with zipfile.ZipFile(atual, "a", zipfile.ZIP_DEFLATED) as zz:
            zz.writestr(rel, dados)
    print("nuscas acrescentados", len(pendentes), "ultima",
          atual.name, atual.stat().st_size)

# card_frente novo do Nuscas: troca o conteudo no zip que o contem
card_rel = "sprites/nuscas/skin1/card_frente.png"
card_dados = (MOB / "app/src/main/assets" / card_rel).read_bytes()
for z in sorted((MOB / "tools").glob("sprites-nuscas-parte*.zip")):
    with zipfile.ZipFile(z) as zz:
        if card_rel not in zz.namelist():
            continue
        if zz.read(card_rel) == card_dados:
            print("card ja empacotado", z.name)
            break
        itens = [(i, zz.read(i.filename)) for i in zz.infolist()]
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zz:
        for info, dados in itens:
            zz.writestr(info.filename,
                        card_dados if info.filename == card_rel
                        else dados)
    print("card atualizado em", z.name, z.stat().st_size)
    break
else:
    print("AVISO: card_frente nao estava em nenhum zip nuscas")

zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total = 0
nuscas = 0
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        if "sprites-nuscas-" in z.name:
            nuscas += len(zz.namelist())
print("partes", len(zips), "sprites", total, "nuscas", nuscas)
wf_p = MOB / ".github/workflows/build.yml"
wf = wf_p.read_text()
wf = re.sub(r'Mobile [\d.]+ \(code \d+\)', 'Mobile 0.263.0 (code 326)', wf)
wf = re.sub(r'Darkness \d+ PNGs(, Batuta \d+ PNGs)?(, Nuscas \d+ PNGs)?',
            f'Darkness 610 PNGs, Batuta 627 PNGs, Nuscas {nuscas} PNGs', wf)
wf = re.sub(r'Partes de sprites: \$partes \(esperado: \d+\)',
            f'Partes de sprites: $partes (esperado: {len(zips)})', wf)
wf = re.sub(r'if \[ "\$partes" -ne \d+ \]',
            f'if [ "$partes" -ne {len(zips)} ]', wf)
wf = re.sub(r'Numero de partes errado: \$partes, esperado \d+',
            f'Numero de partes errado: $partes, esperado {len(zips)}', wf)
wf = re.sub(r'Sprites extraidos: \$total \(esperado: \d+\)',
            f'Sprites extraidos: $total (esperado: {total})', wf)
wf = re.sub(r'if \[ "\$total" -ne \d+ \]',
            f'if [ "$total" -ne {total} ]', wf)
wf = re.sub(r'Contagem de sprites errada: \$total, esperado \d+',
            f'Contagem de sprites errada: $total, esperado {total}', wf)
wf = re.sub(r'\d+ no total', f'{total} no total', wf)
wf_p.write_text(wf)
print("workflow atualizado", len(zips), total, nuscas)
