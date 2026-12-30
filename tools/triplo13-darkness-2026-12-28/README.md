# Triplo13 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk13_*` do Darkness, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma verde
1600×800 3×2 da opção D + folha triplo12, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis nos
olhos, mãos sempre em garra, nunca punho nem projétil. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**.

## Aplicação
- Mobile 0.415.0/code478: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip de
  movimentação, ticks/hitboxes/dano intactos. Blend Darkness
  **297→273/976**; Darkness **336→360 poses novas**; guigo
  826→850 sprites; zips 88 partes/8.251; fatorPoseDk13
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.390.0: 24/24 em atlas novo `extra_darkness7`
  (rgba5551, frames 1418–1441, tokens FR_XD7_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3152 entradas/38.798.905 bytes, sha256
  `92268aeacb34…`. Clips próprios de movimentação do Darkness
  (ANDAR/CORRER/SKID/PULAR/POUSO/AGACHAR/BLOQUEAR/DASH/
  APANHAR/CAIR_CHAO/LEVANTAR/ESQUIVA/TAUNT/VITORIA/ENTRADA/
  IDLE), vizinhos declarados no manifesto-3ds.json.
- R36S 2.278.0: 24/24 `POSE_XD13_*` com PNG próprio em guigo
  (NPOSE 798→822, TEX_MAX 1025→1049, BASE_B 727→751, pose
  só-Darkness), token trocado nos clips `_DARK` de
  movimentação, canvas/âncora da pose-base. Extras fora dos
  zips de sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; dash_tras
com rosto coberto pelo cabelo; canvas-base baixo no R36S em
agachar/defender/cair/levantar (pose encaixada no molde
agachado/guarda/chao); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 273/976.

## Testes host (não é aparelho)
Frente (`testar_triplo13.py`, FALHAS 0, inclui blend 273
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo13-darkness-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
