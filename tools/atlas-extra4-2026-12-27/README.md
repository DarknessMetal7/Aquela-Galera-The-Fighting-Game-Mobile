# Atlas extra 4 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.326.0/code389** (intocado),
3DS **0.305.0 → 0.306.0**, R36S **2.205.0** (intocado).

## O que entrou (todas as 24 poses bt8_* do Batuta sem slot)
- **3DS: 24/24** — atlas novo `extra_batuta2` em rgba5551,
  frames 458–481, tokens `FR_XB2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 152→176,
  clamps 457→481. gfx.zip 2.152 entradas/28.860.634 bytes,
  sha256 `a9fdeea4…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_batuta2_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico; ticks, transform e caixas intactos (conferido
  contra backup); nada apagado, levas/história intactas,
  Sombra sem duplicar (quem≠Batuta cai no equivalente, igual
  `extra_batuta`). Contato das 24 poses conferido uma a uma
  (barbudo, fade, alargador, braço tatuado, regata/bermuda
  cargo pretas, sem resíduo de chroma).
- Gerador idempotente: `gerar_atlas_extra4.py` (manifesto
  `manifesto-3ds.json`, backups em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra4.py`: FALHAS 0 (24/24, frames/defines/
  tokens, EXTRA_EQ[176], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas/testzip).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.152 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra4-2026-12-27/2026-12-27-3ds-0.306.0-atlas-extra4-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra4-2026-12-27/2026-12-27-3ds-0.306.0-atlas-extra4-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Batuta ainda 373/904), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
