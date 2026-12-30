# Atlas extra 9 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.337.0/code400** (intocado),
3DS **0.321.0 → 0.322.0**, R36S **2.217.0** (intocado).

## O que entrou (todas as 24 poses bt9_* do Batuta sem slot)
- **3DS: 24/24** — atlas novo `extra_batuta3` em rgba5551,
  frames 602–625, tokens `FR_XB3_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 296→320,
  clamps 601→625. gfx.zip 2.302 entradas/30.535.954 bytes,
  sha256 `db84760c…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_batuta3_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico; sem clip dedicado para andar-trás (clip andar),
  ombrada prep (prensa), onda/sísmico prep (punho),
  chute/soco pesado prep (chute/soco), especial prep (super)
  e recuo saída (bloquear) — declarado. Ticks, transform e
  caixas intactos (conferido contra backup); nada apagado,
  levas/história intactas, Sombra sem duplicar. Contato das
  24 poses conferido uma a uma (barbudo, fade, alargador,
  braço tatuado, regata/bermuda cargo pretas, sem resíduo de
  chroma; contato em `contato-extra-batuta3.png`, não é
  captura).
- Gerador idempotente: `gerar_atlas_extra9.py` (manifesto
  `manifesto-3ds.json`, backup em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra9.py`: FALHAS 0 (24, frames/defines/
  tokens, EXTRA_EQ[320], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.302 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra9-2026-12-27/2026-12-27-3ds-0.322.0-atlas-extra9-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra9-2026-12-27/2026-12-27-3ds-0.322.0-atlas-extra9-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Batuta ainda 349/904), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
