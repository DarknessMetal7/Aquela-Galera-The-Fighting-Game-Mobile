"""Acrescenta os 24 hm_* aos zips sprites-mushi-parte<N>.zip
(ultima parte se couber ~11,5MB, senao parte nova) e atualiza
workflow Mobile 0.277.0/code340. Idempotente, nao sobe."""
import json, re, zipfile
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]; MOB = BASE / "mobile"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
arquivos = [i["arquivo"] for i in MAN["poses"]]
partes = sorted((MOB / "tools").glob("sprites-mushi-parte*.zip"),
                key=lambda p: int(re.search(r'parte(\d+)', p.name).group(1)))
existentes = set()
for z in partes:
    with zipfile.ZipFile(z) as zz: existentes.update(zz.namelist())
pendentes = [a for a in arquivos if a not in existentes]
if not pendentes: print("mushi ja empacotado")
else:
    atual = partes[-1]
    for rel in pendentes:
        dados = (MOB / "app/src/main/assets" / rel).read_bytes()
        if atual.stat().st_size + len(dados) > 11_500_000:
            n = int(re.search(r'parte(\d+)', atual.name).group(1)) + 1
            atual = MOB / "tools" / f"sprites-mushi-parte{n}.zip"
            print("nova parte", atual.name)
        with zipfile.ZipFile(atual, "a", zipfile.ZIP_DEFLATED) as zz:
            zz.writestr(rel, dados)
    print("acrescentados", len(pendentes), atual.name, atual.stat().st_size)
zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total = mushi = 0
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        if "sprites-mushi-" in z.name: mushi += len(zz.namelist())
print("partes", len(zips), "sprites", total, "mushi", mushi)
wf_p = MOB / ".github/workflows/build.yml"; wf = wf_p.read_text()
wf = re.sub(r'Mobile [\d.]+ \(code \d+\)', 'Mobile 0.277.0 (code 340)', wf)
wf = re.sub(r'Piu \d+ PNGs, Mushi \d+ PNGs', f'Piu 607 PNGs, Mushi {mushi} PNGs', wf)
wf = re.sub(r'\(esperado: \d+\)', f'(esperado: {len(zips)})', wf, count=1)
wf = re.sub(r'if \[ "\$partes" -ne \d+ \]', f'if [ "$partes" -ne {len(zips)} ]', wf)
wf = re.sub(r'Numero de partes errado: \$partes, esperado \d+', f'Numero de partes errado: $partes, esperado {len(zips)}', wf)
wf = re.sub(r'Sprites extraidos: \$total \(esperado: \d+\)', f'Sprites extraidos: $total (esperado: {total})', wf)
wf = re.sub(r'if \[ "\$total" -ne \d+ \]', f'if [ "$total" -ne {total} ]', wf)
wf = re.sub(r'Contagem de sprites errada: \$total, esperado \d+', f'Contagem de sprites errada: $total, esperado {total}', wf)
wf = re.sub(r'\d+ no total', f'{total} no total', wf)
wf_p.write_text(wf); print("workflow", len(zips), total, mushi)
