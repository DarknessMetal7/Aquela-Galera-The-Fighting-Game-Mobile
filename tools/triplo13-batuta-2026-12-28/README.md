# Triplo13 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt13_*` do Batuta, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma verde
1600×800 3×2 da opção D + folha triplo12, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda cargo
pretas, pulseiras de cravo. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.416.0/code479: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip de
  movimentação, ticks/hitboxes/dano intactos. Blend Batuta
  **276→252/928**; Batuta **336→360 poses novas**; rodolpho
  843→867 sprites; zips 88 partes/8.275; fatorPoseBt13
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.391.0: 24/24 em atlas novo `extra_batuta7`
  (rgba5551, frames 1442–1465, tokens FR_XB7_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3177 entradas/39.022.400 bytes, sha256
  `a825a9f31a00…`. Clips próprios de movimentação do Batuta
  (ANDAR/CORRER/SKID/PULAR/POUSO/AGACHAR/BLOQUEAR/DASH/
  APANHAR/CAIR_CHAO/LEVANTAR/ESQUIVA/TAUNT/VITORIA/ENTRADA/
  IDLE), vizinhos declarados no manifesto-3ds.json.
- R36S 2.279.0: 24/24 `POSE_XB13_*` com PNG próprio em
  rodolpho (NPOSE 822→846, TEX_MAX 1049→1097, BASE_B
  751→775, pose só-Batuta ch=1/9, espelho Batuta 227→251),
  token trocado nos clips `_BATUTA` de movimentação,
  canvas/âncora da pose-base. Extras fora dos zips de
  sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; andar_prep/andar_volta bem
parecidas; correr_volta (freada) e esquiva_prep leem
guarda/agachar, sem poeira nem rolamento; voltas leem
guarda; canvas-base baixo no R36S em
agachar/defender/cair/levantar (pose encaixada no molde
agachado/guarda/chao); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 252/928.

## Testes host (não é aparelho)
Frente (`testar_triplo13.py`, FALHAS 0, inclui blend 252
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: pino espelho Batuta
227→251 e loop de cache enchendo o teto 1097). Mobile sem
Java/Gradle local, captura Robolectric não rodada; contato
das aplicadas (não é captura do jogo) em
`capturas-reais/triplo13-batuta-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
