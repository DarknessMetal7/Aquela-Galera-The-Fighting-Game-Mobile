"""Acrescenta os 24 hs_* aos zips sprites-sombra-parte<N>.zip
(ultima parte se couber ~11,5MB, senao parte nova) e atualiza
workflow Mobile 0.278.0/code341. Idempotente, nao sobe."""
import json, re, zipfile
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]; MOB = BASE / "mobile"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
arquivos = [i["arquivo"] for i in MAN["poses"]]
partes = sorted((MOB / "tools").glob("sprites-sombra-parte*.zip"),
                key=lambda p: int(re.search(r'parte(\d+)', p.name).group(1)))
existentes = set()
for z in partes:
    with zipfile.ZipFile(z) as zz: existentes.update(zz.namelist())
pendentes = [a for a in arquivos if a not in existentes]
if not pendentes: print("sombra ja empacotado")
else:
    atual = partes[-1]
    for rel in pendentes:
        dados = (MOB / "app/src/main/assets" / rel).read_bytes()
        if atual.stat().st_size + len(dados) > 11_500_000:
            n = int(re.search(r'parte(\d+)', atual.name).group(1)) + 1
            atual = MOB / "tools" / f"sprites-sombra-parte{n}.zip"
            print("nova parte", atual.name)
        with zipfile.ZipFile(atual, "a", zipfile.ZIP_DEFLATED) as zz:
            zz.writestr(rel, dados)
    print("acrescentados", len(pendentes), atual.name, atual.stat().st_size)
zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total = sombra = 0
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        if "sprites-sombra-" in z.name: sombra += len(zz.namelist())
print("partes", len(zips), "sprites", total, "sombra", sombra)
wf_p = MOB / ".github/workflows/build.yml"; wf = wf_p.read_text()
wf = re.sub(r'Mobile [\d.]+ \(code \d+\)', 'Mobile 0.278.0 (code 341)', wf)
wf = re.sub(r'Mushi \d+ PNGs, Sombra \d+ PNGs', f'Mushi 606 PNGs, Sombra {sombra} PNGs', wf)
wf = re.sub(r'Sombra \d+ PNGs', f'Sombra {sombra} PNGs', wf)
wf = re.sub(r'\(esperado: \d+\)', f'(esperado: {len(zips)})', wf, count=1)
wf = re.sub(r'if \[ "\$partes" -ne \d+ \]', f'if [ "$partes" -ne {len(zips)} ]', wf)
wf = re.sub(r'Numero de partes errado: \$partes, esperado \d+', f'Numero de partes errado: $partes, esperado {len(zips)}', wf)
wf = re.sub(r'Sprites extraidos: \$total \(esperado: \d+\)', f'Sprites extraidos: $total (esperado: {total})', wf)
wf = re.sub(r'if \[ "\$total" -ne \d+ \]', f'if [ "$total" -ne {total} ]', wf)
wf = re.sub(r'Contagem de sprites errada: \$total, esperado \d+', f'Contagem de sprites errada: $total, esperado {total}', wf)
wf = re.sub(r'\d+ no total', f'{total} no total', wf)
wf_p.write_text(wf); print("workflow", len(zips), total, sombra)
