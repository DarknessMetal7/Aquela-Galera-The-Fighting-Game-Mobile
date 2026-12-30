# Triplo14 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a14_*` do Alex, preparação e volta dos
golpes (soco preciso, soco baixo, chute pesado, rasteira,
avanço rápido, agarrão, especial sumiço/corte, MAX,
empurrão CD, aéreo, recuo, ombro), 4 folhas chroma magenta
1600×800 3×2 da opção D + folha triplo13, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso, proporção do Darkness,
sem paletó/chapéu/jaqueta/gravata/chama. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.429.0/code492: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip do golpe
  (vizinhos declarados em trocas-clips.json: agarrão em
  AVANCO_BAIXO, ombro em AVANCO_BAIXO_FORTE), ticks/hitboxes/
  dano intactos. Blend Alex **289→265/942**; Alex
  **312→336 poses novas**; alex 828→852 sprites; zips
  91 partes/8.587 (nova sprites-alex-parte10); fatorPoseA14
  1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.404.0: 24/24 em atlas novo `extra_alex7`
  (rgba5551, frames 1754–1777, tokens FR_XA7_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3502 entradas/42.122.769 bytes, sha256
  `b3194296a63a…`. Clips vizinhos declarados no
  manifesto-3ds.json.
- R36S 2.292.0: 24/24 `POSE_XA14_*` com PNG próprio em
  alex (NPOSE 1134→1158, TEX_MAX 1409→1433, BASE_B
  1063→1087, pose só-Alex ch=5/9, espelho Alex 251→275),
  token trocado nos clips `_ALEX` de golpe, canvas/âncora
  da pose-base. Pino do teste quadros Alex atualizado pros
  tokens XA14 nos quadros 4/6 do dash frente.

## Ressalvas
Braços definidos em algumas; sorriso largo; especial com
pós-imagens azuis grandes (pose menor no canvas);
`soco_prep`/`avanco_prep`/`empurrao_volta` leem golpe ativo;
voltas leem guarda; ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 265/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14.py`, FALHAS 0, inclui blend 265
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigido no caminho: pino quadros Alex do
dash frente atualizado pros tokens XA14). Mobile sem
Java/Gradle local, captura Robolectric não rodada; contato
das aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-alex-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Piu triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
