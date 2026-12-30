# Atlas extra 7 — 2026-12-27 manhã (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.334.0/code397** (intocado),
3DS **0.316.0 → 0.317.0**, R36S **2.213.0** (intocado).

## O que entrou (todas as 24 poses j7_* do Jão sem slot)
- **3DS: 24/24** — atlas novo `extra_jao2` em rgba5551,
  frames 554–577, tokens `FR_XJ2_00..23`, carregado só no par
  solo/seleção (igual var/meio/extra; turma/menu/time não
  carregam e caem no equivalente = token original do clip —
  heap dos conjuntos grandes idêntico). `EXTRA_EQ` 248→272,
  clamps 553→577. gfx.zip 2.252 entradas/29.909.487 bytes,
  sha256 `b9b8ec3d…`, pinos/partes atualizados. Stub novo em
  `3ds/tools/stubs/extra_jao2_t3x.h`.
- Método: token trocado num quadro sem hitbox do clip
  semântico (genéricos compartilhados entrada/taunt/vitória/
  tonto/pular/rec-aérea/MAX/dash-frente/virar/chute/soco —
  quem≠7 cai no equivalente, igual `extra_jao`; próprios do
  Jão andar/dash-trás/correr/rolamento/esquiva/cair/levantar/
  cair-KO; freada no clip correr do Jão, declarado, porque o
  skid genérico não tinha quadro livre depois do atlas
  extra 2); ticks, transform e caixas intactos (conferido
  contra backup); nada apagado, levas/história intactas,
  Sombra sem duplicar. Contato das 24 poses conferido uma a
  uma (rosto magro/alongado, gorro xadrez, camiseta branca
  geek, jeans azul, sem resíduo de chroma; contato em
  `contato-extra-jao2.png`, não é captura).
- Gerador idempotente: `gerar_atlas_extra7.py` (manifesto
  `manifesto-3ds.json`, backups em `backups/`). README do 3DS
  atualizado.

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra7.py`: FALHAS 0 (24/24, frames/defines/
  tokens, EXTRA_EQ[272], clamps, ticks/caixas intactos vs
  backup, gfx.zip sha/entradas/testzip).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.252 entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra7-2026-12-27/2026-12-27-3ds-0.317.0-atlas-extra7-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `3ds/capturas-reais/atlas-extra7-2026-12-27/2026-12-27-3ds-0.317.0-atlas-extra7-host-q120.png`
  (tela VS Darkness × Batuta, HUD/retratos ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado (Jão ainda 338/918), voz gravada, foto boa do
Jhonatan, veredito lado a lado, decisão do tamanho do
lutador no Mobile, medida real dos atlas extra no
tex3ds/heap do Old, teste em aparelho e subida em bloco só
quando ele mandar.
