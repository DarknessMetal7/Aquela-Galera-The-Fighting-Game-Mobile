# Atlas extra 13 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 64%, faltam 36%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.341.0/code404** (intocado),
3DS **0.329.0 → 0.330.0**, R36S **2.221.0** (intocado).

## O que entrou (todas as 24 poses mu8_* do Mushi sem slot)
- **3DS: 24/24** — atlas novo `extra_mushi2` em rgba5551,
  frames 698–721, tokens `FR_XM2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 392→416,
  clamps 697→721. gfx.zip 2.402 entradas/31.430.636 bytes,
  sha256 `a1f431ef…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_mushi2_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico; sem clip dedicado para andar-trás (clip andar),
  rasteira/chute aéreo (chute), empurrão/palma (soco),
  projeção (arremesso), contra/postura recuo (postura),
  judô longe (super) e impacto guarda (bloquear) —
  declarado. Ticks, transform e caixas intactos (conferido
  contra backup); nada apagado, levas/história intactas,
  Sombra sem duplicar. Contato das 24 poses conferido uma a
  uma (cabelo cacheado escuro, camiseta vermelha, cargo
  cinza-escuro, tênis azul, sem resíduo de chroma; contato em
  `contato-extra-mushi2.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra13.py` (manifesto
  `manifesto-3ds.json`, backup em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra13.py`: FALHAS 0 (24, frames/defines/
  tokens, EXTRA_EQ[416], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.402 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra13-2026-12-27/2026-12-27-3ds-0.330.0-atlas-extra13-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra13-2026-12-27/2026-12-27-3ds-0.330.0-atlas-extra13-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Mushi ainda 209/888), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
