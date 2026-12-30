"""Prepara subida (NAO sobe): acrescenta os 24 mu2_* do Mushi aos
zips sprites-mushi-parte<N>.zip (ultima parte se couber em ~11MB,
senao parte nova) e atualiza contagens do workflow. Molde: triplo4-batuta empacotar. Idempotente."""
import json, re, zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
MAN = json.loads((Path(__file__).parent
                  / "manifesto-assets.json").read_text())
LIMITE = 11_500_000
arquivos = [i["arquivo"] for i in MAN["poses"]]

partes = sorted((MOB / "tools").glob("sprites-mushi-parte*.zip"),
                key=lambda p: int(re.search(r'parte(\d+)',
                                            p.name).group(1)))
existentes = set()
for z in partes:
    with zipfile.ZipFile(z) as zz:
        existentes.update(zz.namelist())
pendentes = [a for a in arquivos if a not in existentes]
if not pendentes:
    print("mushi ja empacotado")
else:
    atual = partes[-1]
    for rel in pendentes:
        dados = (MOB / "app/src/main/assets" / rel).read_bytes()
        if atual.stat().st_size + len(dados) > LIMITE:
            n = int(re.search(r'parte(\d+)', atual.name).group(1)) + 1
            atual = MOB / "tools" / f"sprites-mushi-parte{n}.zip"
            print("nova parte", atual.name)
        with zipfile.ZipFile(atual, "a", zipfile.ZIP_DEFLATED) as zz:
            zz.writestr(rel, dados)
    print("mushi acrescentados", len(pendentes), "ultima",
          atual.name, atual.stat().st_size)

zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total = 0
mushi = 0
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        if "sprites-mushi-" in z.name:
            mushi += len(zz.namelist())
print("partes", len(zips), "sprites", total, "mushi", mushi)
wf_p = MOB / ".github/workflows/build.yml"
wf = wf_p.read_text()
wf = re.sub(r'Mobile [\d.]+ \(code \d+\)', 'Mobile 0.268.0 (code 331)', wf)
wf = re.sub(r'Darkness \d+ PNGs, Batuta \d+ PNGs, Nuscas \d+ PNGs(?:, (?:Alex|Piu|Mushi) \d+ PNGs)*',
            f'Darkness 634 PNGs, Batuta 651 PNGs, Nuscas 582 PNGs, Alex 588 PNGs, Piu 583 PNGs, Mushi {mushi} PNGs', wf)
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
print("workflow atualizado", len(zips), total, mushi)
