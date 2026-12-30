# Atlas extra 12 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 64%, faltam 36%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.340.0/code403** (intocado),
3DS **0.327.0 → 0.328.0**, R36S **2.220.0** (intocado).

## O que entrou (todas as 24 poses p8_* do Piu sem slot)
- **3DS: 24/24** — atlas novo `extra_piu3` em rgba5551,
  frames 674–697, tokens `FR_XP3_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 368→392,
  clamps 673→697. gfx.zip 2.377 entradas/31.210.444 bytes,
  sha256 `f6c4f731…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_piu3_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico; sem clip dedicado para andar-trás (clip andar),
  chute rodado/rasteira/chute aéreo/rodados (chute),
  empurrão CD/soco aéreo (soco), beat final (super), recuo
  tropeçando (dash trás) e impacto guarda (bloquear) —
  declarado. Ticks, transform e caixas intactos (conferido
  contra backup); nada apagado, levas/história intactas,
  Sombra sem duplicar. Contato das 24 poses conferido uma a
  uma (magro, boné azul-branco pra trás, camiseta/jeans
  azuis, sem resíduo de chroma; contato em
  `contato-extra-piu3.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra12.py` (manifesto
  `manifesto-3ds.json`, backup em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra12.py`: FALHAS 0 (24, frames/defines/
  tokens, EXTRA_EQ[392], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.377 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra12-2026-12-27/2026-12-27-3ds-0.328.0-atlas-extra12-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra12-2026-12-27/2026-12-27-3ds-0.328.0-atlas-extra12-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Piu ainda 316/918), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
