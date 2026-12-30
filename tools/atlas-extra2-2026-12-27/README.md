# Atlas extra 2 — 2026-12-27 madrugada (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.324.0/code387** (intocado),
3DS **0.301.0 → 0.302.0**, R36S **2.202.0** (intocado).

## O que entrou (todas as poses sem slot do triplo6)
- **3DS: 40/40** — Nuscas 4 (dash_frente, freada,
  giro_muda_lado, soco_giratorio_prep), Piu 3 (freada,
  rodado_curto, beat_final), Mushi 2 (avanco_agarrao,
  judo_longe), Alex 7 (sair_guarda, subir, descer,
  dash_frente, freada, corte_costas, soco_preciso),
  Jão 6, Rafael 6, Gil 6 e PV 6 (subir, descer,
  dash_frente, freada, especial_prep, super_prep cada).
- Atlas novos pequenos `extra_nuscas/piu/mushi/alex/jao/
  rafael/gil/pv` em rgba5551, faixa de frames 394–433,
  carregados só no par solo/seleção (igual var/meio/extra;
  turma/menu/time não carregam e caem no equivalente =
  token original do clip) — heap dos conjuntos grandes
  idêntico; no solo, no máximo 2 atlas pequenos novos
  (2–7 poses cada). Medida real só no tex3ds/aparelho.
- Método: token trocado num quadro sem hitbox do clip
  semântico; nos clips genéricos compartilhados por
  Jão/Rafael/Gil/PV (levantar/agachar/dash_frente/skid/
  especial/super) cada dono ganhou quadro distinto e quem
  não é o dono lê o equivalente original. Ticks, transform
  e caixas intactos (conferido contra backup); nada
  apagado, levas/história intactas, Sombra sem duplicar.
- **Correção irmã declarada:** `desenharSombraSpriteInt`
  tinha os blocos `frame>=370/339` sem else-if e o bloco
  `frame>=298` sobrescrevia sheet/índice, derrubando as
  poses extra do Sombra (339–393) no fallback; virou
  cadeia else-if.
- gfx.zip remontado: 2.102 entradas/28.324.402 bytes,
  sha256 `074fce73…`, pinos de `tools/remontar_gfx.py`
  atualizados, partes regeneradas. Stubs novos em
  `3ds/tools/stubs/extra_<lutador>_t3x.h`.
- Gerador idempotente: `gerar_atlas_extra2.py` (manifesto
  `manifesto-3ds.json`, backups em `backups/`).

## Testes host (exit 0, não é aparelho)
- `testar_atlas_extra2.py`: FALHAS 0 (contagens por
  lutador, frames, defines, tokens sem hitbox nos clips,
  EXTRA_EQ[128], ticks/caixas intactos vs backup,
  garantir/liberar por residente, else-if do Sombra,
  gfx.zip/partes/pinos, versão).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- 3DS `tools/remontar_gfx.py`: remontado ok, 2.102
  entradas.
- Idempotência do gerador conferida (2ª execução não muda).

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra2-2026-12-27/2026-12-27-3ds-0.302.0-atlas-extra2-host-q198.png`
  (motor 3DS no harness, Darkness × Batuta na Usina,
  ASSALTO 1, HUD/retratos ok, sem caixa preta).
- `...-q120.png` (tela VS Darkness × Batuta).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`,
  cópia da captura em `capturas/`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado, voz gravada, foto boa do Jhonatan, decisão do
tamanho do lutador no Mobile, medida real dos atlas extra
no tex3ds/heap do Old, teste em aparelho e subida em
bloco só quando ele mandar.
