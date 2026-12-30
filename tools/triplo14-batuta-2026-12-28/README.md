# Triplo14 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt14_*` do Batuta, preparação e volta dos
golpes (soco, soco baixo, chute, rasteira, ombrada, agarrão,
sísmico, sísmico forte, especial, onda, MAX, recuo, aéreo),
4 folhas chroma verde 1600×800 3×2 da opção D + folha
triplo12, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Barbudo, fade, alargador, braço
tatuado, regata/bermuda cargo pretas, pulseiras de cravo.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.427.0/code490: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip do golpe
  (vizinhos declarados em trocas-clips.json: soco/onda em
  EMPURRAO_CD, ombrada em DASH_FRENTE, voltas sísmico/
  sísmico forte/especial em AGARRAO/RECUO/MAX, clips
  próprios esgotados), ticks/hitboxes/dano intactos.
  Blend Batuta **252→228/928**; Batuta **360→384 poses
  novas**; rodolpho 867→891 sprites; zips 90 partes/8.539;
  fatorPoseBt14 1.1818f; preload só rodolpho; Sombra sem
  duplicar.
- 3DS 0.402.0: 24/24 em atlas novo `extra_batuta8`
  (rgba5551, frames 1706–1729, tokens FR_XB8_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3452 entradas/41.564.219 bytes, sha256
  `3e29511bd787…`. Clips vizinhos declarados no
  manifesto-3ds.json.
- R36S 2.290.0: 24/24 `POSE_XB14_*` com PNG próprio em
  rodolpho (NPOSE 1086→1110, TEX_MAX 1337→1385, BASE_B
  1015→1039, pose só-Batuta ch=1/9, espelho Batuta
  251→275), token trocado nos clips `_BATUTA` de golpe,
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda/ativa;
onda_volta palma aberta; especial_prep chama no punho;
aereo_volta lê chute ativo; ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 228/928.

## Testes host (não é aparelho)
Frente (`testar_triplo14.py`, FALHAS 0, inclui blend 228
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: TEX_MAX 1385 e
pinos do espelho Batuta 275/cache). Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-batuta-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
