# Triplo15 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt15_*` do Batuta, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma verde 1600×800 3×2 da
opção D + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Barbudo, fade,
alargador, braço tatuado, regata/bermuda cargo pretas,
pulseiras de cravo. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.438.0/code501: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  (todos os 24 no clip próprio, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Batuta **228→204/928**;
  Batuta **384→408 poses novas**; rodolpho 891→915 sprites;
  zips 93 partes/8.803 (sem parte nova); fatorPoseBt15
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.413.0: 24/24 em atlas novo `extra_batuta9`
  (rgba5551, frames 1970–1993, tokens FR_XB9_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3727 entradas/44.560.220 bytes, sha256
  `69d6d77b3bb4…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.301.0: 24/24 `POSE_XB15_*` com PNG próprio em
  rodolpho (NPOSE 1350→1374, TEX_MAX 1625→1673, BASE_B
  1279→1303, pose só-Batuta ch=1/9, espelho Batuta
  275→299), token trocado nos clips `_BATUTA` de reação,
  canvas/âncora da pose-base. Corrigidos no caminho: token
  final do enum/nomes (POSE_XD15_BLOQUEAR_VOLTA_GARRAS
  restaurado) e pinos de cache/espelho (299, teto 1673).

## Ressalvas
Braços definidos em algumas; esquiva_prep lê dash; voltas
leem guarda; levantar_prep palma aberta no chão;
rec_aerea_prep cambalhota; tonto_prep mãos na cabeça;
canvas-base baixo no R36S em cair/derrota_volta (281×78),
levantar (181×171), esquiva/rolamento (240×260) e bloquear
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 204/928.

## Testes host (não é aparelho)
Frente (`testar_triplo15.py`, FALHAS 0, inclui blend 204
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo15-batuta-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
