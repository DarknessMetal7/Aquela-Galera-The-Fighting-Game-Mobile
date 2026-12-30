# Atlas extra 3 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.325.0/code388** (intocado),
3DS **0.303.0 → 0.304.0**, R36S **2.203.0 → 2.204.0**.

## O que entrou (todas as 24 poses s_* do Darkness sem slot)
- **3DS: 24/24** — atlas novo `extra_darkness2` em rgba5551,
  frames 434–457, tokens `FR_XD2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 128→152,
  clamps 433→457. gfx.zip 2.127 entradas/28.645.187 bytes,
  sha256 `554635d2…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_darkness2_t3x.h`.
- **R36S: 24/24** — poses viram `POSE_XS_*` com PNG próprio
  `extra_s_*.png` em `guigo/skin1`, NPOSE 198→222, TEX_MAX
  378→402 (pior par 222+179=401), BASE_B 127→151,
  `poseSemArquivo` só-Darkness, canvas/altura/âncora =
  pose-base do slot substituído. Teleporte sem clip próprio
  no R36S: entrou no `CLIP_ESQUIVA_DARK` (declarado).
- Método: token trocado num quadro sem hitbox do clip
  semântico (3DS) / clip próprio do Darkness (R36S); ticks,
  transform e caixas intactos (conferido contra backup);
  nada apagado, levas/história intactas, Sombra sem duplicar.
- Gerador idempotente: `gerar_atlas_extra3.py` (manifestos
  `manifesto-3ds.json`/`manifesto-r36s.json`, backups em
  `backups/`). READMEs do 3DS e do R36S atualizados.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra3.py`: FALHAS 0 (24+24, frames/defines/
  tokens, EXTRA_EQ[152], clamps, ticks/caixas intactos vs
  backup nas duas, gfx.zip sha/entradas, NPOSE/TEX_MAX,
  sem pinos velhos, versões).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.127 entradas.
- R36S `make teste` headless completo: **OK**.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra3-2026-12-27/2026-12-27-3ds-0.304.0-atlas-extra3-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `r36s-ports/aquela-galera/capturas-reais/atlas-extra3-2026-12-27/2026-12-27-r36s-2.204.0-atlas-extra3-host-darkness-batuta-frame32.png`
  (Darkness × Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos
  ok, sem caixa preta).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópias das capturas em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Darkness ainda 414/952), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
