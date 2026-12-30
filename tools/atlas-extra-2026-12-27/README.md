# Atlas extra — 2026-12-27 madrugada (local, sem subir, não pronto)

**Está em 60%, faltam 40%.** Gate fechado, Jhonatan fora.
Versões locais: Mobile **0.315.0/code378** (intocado),
3DS **0.291.0 → 0.292.0**, R36S **2.192.0 → 2.193.0**.

## O que entrou (todas as poses sem slot)
- **3DS: 64/64** — atlas novos `extra_darkness` (5 poses `r_*`),
  `extra_batuta` (28: bt6 4 + bt7 24) e `extra_sombra`
  (31: so4 7 + so5 24), rgba5551, faixa de frames 306-369.
  Carregados só no par solo/seleção, igual var/meio; turma/
  menu/time não carregam e caem no equivalente (token
  original do clip) — heap dos conjuntos grandes idêntico.
  Estimativa de textura extra no solo: ~1 MB por atlas
  grande (batuta/sombra), ~0,25 MB o do Darkness; medida
  real só no tex3ds do CI/aparelho.
- **R36S: 12/12** — poses `r_*` do Darkness sem slot viram
  `POSE_XR_*` (NPOSE 186→198), PNG próprio em
  `gamedata/sprites/guigo/skin1/extra_r_*.png` no canvas/
  altura/âncora da pose-base, `poseSemArquivo` só-Darkness,
  TEX_MAX 366→378 (pior par 198+179=377).
- Método: token trocado num quadro sem hitbox do clip
  semântico (3DS) / clip próprio do Darkness (R36S);
  ticks, transform e caixas intactos (conferido contra
  backup); nada apagado, levas/história intactas, Sombra
  sem duplicar (forma padrão no atlas extra; cópia de
  estilo continua desenhando o copiado em trevas).
- gfx.zip remontado: 2029 entradas, pinos de
  `tools/remontar_gfx.py` atualizados, partes regeneradas.
- Gerador idempotente: `gerar_atlas_extra.py` (manifestos
  `manifesto-3ds.json`/`manifesto-r36s.json`, backups em
  `backups/`). Stubs novos em `3ds/tools/stubs/extra_*_t3x.h`.

## Testes host (exit 0)
- `testar_atlas_extra.py`: OK (contagens, frames, tokens,
  gate, fallback, ticks/caixas e transform intactos vs
  backup, gfx.zip/partes/pinos, NPOSE/TEX_MAX/versões).
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- R36S `make teste` (headless completo): **OK**.
- Idempotência do gerador conferida (2ª execução não muda).
- Testes antigos `test_atlas_dividido`/`test_orcamento_textura`/
  `test_heap_linear_v155`/`test_performance_memoria` já estavam
  obsoletos antes da rodada (pinam versão 0.156 e gfx.zip de
  1343 entradas); não usados como prova.

## Capturas reais host conferidas (não aparelho)
- `3ds/capturas-reais/atlas-extra-2026-12-27/2026-12-27-3ds-0.292.0-atlas-extra-host-darkness-batuta-q198.png`
  (motor 3DS no harness; HUD/retratos ok, sem caixa preta;
  redemoinho do Darkness é a pose de garra pré-existente).
- `r36s/capturas-reais/atlas-extra-2026-12-27/2026-12-27-r36s-2.193.0-atlas-extra-host-darkness-batuta-frame32.png`
  (SDL real dummy/software, PRIMEIRO GOLPE, HUD ok).
- Pacote Projetos atualizado sem aplicar
  (`pacote-projetos-aquela-galera-2026-12-26/PACOTE.md`).

## Falta
Desenho à mão aprovado igual ao vídeo/comparação (folhas
geradas seguem sem veredito), triplo integral sem blend
derivado, voz gravada, foto boa do Jhonatan, decisão do
tamanho do lutador no Mobile, medida real do atlas extra
no tex3ds/heap do Old, teste em aparelho e subida em
bloco só quando ele mandar.
