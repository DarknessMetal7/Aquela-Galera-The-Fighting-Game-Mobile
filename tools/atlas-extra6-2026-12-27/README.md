# Atlas extra 6 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.329.0/code392** (intocado),
3DS **0.310.0 → 0.311.0**, R36S **2.208.0** (intocado).

## O que entrou (todas as 24 poses p7_* do Piu sem slot)
- **3DS: 24/24** — atlas novo `extra_piu2` em rgba5551,
  frames 506–529, tokens `FR_XP2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 200→224,
  clamps 505→529. gfx.zip 2.202 entradas/29.251.381 bytes,
  sha256 `6c75c9cf…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_piu2_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico (andar-trás/recuo tropeçando no clip dash-trás,
  chute rodado/rodado esforçado prep no clip chute, esforço
  carga no clip super, empurrão CD/soco esforçado prep no
  clip soco — clips próprios do Piu no 3DS);
  ticks, transform e caixas intactos (conferido contra
  backup); nada apagado, levas/história intactas, Sombra sem
  duplicar (quem≠3 cai no equivalente, igual `extra_piu`).
  Contato das 24 poses conferido uma a uma (magro, boné
  azul-branco pra trás, camiseta/jeans azuis, sem resíduo de
  chroma; contato em `contato-extra-piu2.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra6.py` (manifesto
  `manifesto-3ds.json`, backups em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra6.py`: FALHAS 0 (24/24, frames/defines/
  tokens, EXTRA_EQ[224], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas/testzip).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.202 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra6-2026-12-27/2026-12-27-3ds-0.311.0-atlas-extra6-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra6-2026-12-27/2026-12-27-3ds-0.311.0-atlas-extra6-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Piu ainda 340/918), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
