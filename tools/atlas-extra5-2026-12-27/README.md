# Atlas extra 5 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.328.0/code391** (intocado),
3DS **0.308.0 → 0.309.0**, R36S **2.207.0** (intocado).

## O que entrou (todas as 24 poses a7_* do Alex sem slot)
- **3DS: 24/24** — atlas novo `extra_alex2` em rgba5551,
  frames 482–505, tokens `FR_XA2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 176→200,
  clamps 481→505. gfx.zip 2.177 entradas/29.009.993 bytes,
  sha256 `9f01c726…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_alex2_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico (andar-trás no clip recuo, rasteira prep no clip
  chute, empurrão CD prep no clip soco, avanço rápido/baixo
  prep no clip avanço — clips próprios do Alex no 3DS);
  ticks, transform e caixas intactos (conferido contra
  backup); nada apagado, levas/história intactas, Sombra sem
  duplicar (quem≠5 cai no equivalente, igual `extra_alex`).
  Contato das 24 poses conferido uma a uma (careca, bandana
  azul royal, camiseta preta, cargo azul royal, munhequeiras
  pretas, sem resíduo de chroma; contato em
  `contato-extra-alex2.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra5.py` (manifesto
  `manifesto-3ds.json`, backups em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra5.py`: FALHAS 0 (24/24, frames/defines/
  tokens, EXTRA_EQ[200], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas/testzip).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.177 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra5-2026-12-27/2026-12-27-3ds-0.309.0-atlas-extra5-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra5-2026-12-27/2026-12-27-3ds-0.309.0-atlas-extra5-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Alex ainda 389/918), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
