# Triplo14 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk14_*` do Darkness, preparação e volta dos
golpes (cruzada, baixa, gancho, rasteira, rekka 1/2/3,
teleporte, aérea, aérea cruzada, descendente, empurrão CD,
largo, especial, recuo), 4 folhas chroma verde 1600×800 3×2
da opção D, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrinho, cabelão cacheado roxo,
bigode+cavanhaque, lápis nos olhos, mãos sempre em garra,
nunca punho nem projétil. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.426.0/code489: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip do golpe
  (vizinhos declarados em trocas-clips.json: cruzada em
  REKKA1, baixa_volta em RASTEIRA, largo em GANCHO/RECUO,
  clips próprios esgotados), ticks/hitboxes/dano intactos.
  Blend Darkness **273→249/976**; Darkness **360→384 poses
  novas**; guigo 850→874 sprites; zips 90 partes/8.515 (nova
  sprites-guigo-parte13); fatorPoseDk14 1.1818f; preload só
  guigo; Sombra sem duplicar.
- 3DS 0.401.0: 24/24 em atlas novo `extra_darkness8`
  (rgba5551, frames 1682–1705, tokens FR_XD8_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3427 entradas/41.319.904 bytes, sha256
  `5cdd9b8907ab…`. Clips vizinhos declarados no
  manifesto-3ds.json.
- R36S 2.289.0: 24/24 `POSE_XD14_*` com PNG próprio em guigo
  (NPOSE 1062→1086, TEX_MAX 1313→1337, BASE_B 991→1015, pose
  só-Darkness ch=0), token trocado nos clips `_DARK` de golpe
  (teleporte_volta em CLIP_DASH_TRAS_DARK, vizinho declarado),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda/ativa;
rekka3_prep e largo_volta largos; especial_prep rosto
coberto pelo cabelo; ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 249/976.

## Testes host (não é aparelho)
Frente (`testar_triplo14.py`, FALHAS 0, inclui blend 249
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo14-darkness-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
