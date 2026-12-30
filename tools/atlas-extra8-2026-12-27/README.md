# Atlas extra 8 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.336.0/code399** (intocado),
3DS **0.319.0 → 0.320.0**, R36S **2.215.0 → 2.216.0**.

## O que entrou (todas as 24 poses dk9_* do Darkness sem slot)
- **3DS: 24/24** — atlas novo `extra_darkness3` em rgba5551,
  frames 578–601, tokens `FR_XD3_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 272→296,
  clamps 577→601. gfx.zip 2.277 entradas/30.320.686 bytes,
  sha256 `7cb6ec7b…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_darkness3_t3x.h`.
- **R36S: 24/24** — poses viram `POSE_XD9_*` com PNG próprio
  `extra_dk9_*.png` em `guigo/skin1`, NPOSE 222→246,
  TEX_MAX 402→426 (pior par 246+179=425), BASE_B 151→175,
  `poseSemArquivo` só-Darkness, canvas/altura/âncora da
  pose-base do slot. Derrota/cair/MAX em quadro de canvas-base
  alto pra não achatar a pose (override declarado no gerador).
- Método: token trocado num quadro sem hitbox do clip
  semântico (3DS) / clip próprio do Darkness (R36S); sem clip
  dedicado para andar-trás (clip andar), garra recuo (dash
  trás), garra aérea (pulo) e especial prep (MAX no 3DS,
  super no R36S) — declarado. Ticks, transform e caixas
  intactos (conferido contra backup); nada apagado,
  levas/história intactas, Sombra sem duplicar. Contato das
  24 poses conferido uma a uma (magrinho, cabelão cacheado
  roxo, garras sempre abertas, sem resíduo de chroma; contato
  em `contato-extra-darkness3.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra8.py` (manifestos
  `manifesto-3ds.json`/`manifesto-r36s.json`, backups em
  `backups/`). READMEs do 3DS e do R36S atualizados.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra8.py`: FALHAS 0 (24+24, frames/defines/
  tokens, EXTRA_EQ[296], clamps, NPOSE/TEX_MAX, ticks/caixas
  intactos vs backup, gfx.zip sha/entradas).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.277 entradas.
- R36S `make teste` headless completo: OK.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra8-2026-12-27/2026-12-27-3ds-0.320.0-atlas-extra8-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta; idêntica à do
  atlas extra 7, como esperado sem mudança de roteiro).
- `3ds/capturas-reais/atlas-extra8-2026-12-27/2026-12-27-3ds-0.320.0-atlas-extra8-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- `r36s-ports/aquela-galera/capturas-reais/atlas-extra8-2026-12-27/2026-12-27-r36s-2.216.0-atlas-extra8-host-darkness-batuta-frame32.png`
  (SDL dummy/software, Darkness × Batuta na Usina,
  PRIMEIRO GOLPE, HUD/retratos ok, sem caixa preta).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópias das capturas em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Darkness ainda 390/952), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
