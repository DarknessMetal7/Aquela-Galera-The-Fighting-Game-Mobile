# Triplo16 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu16_*` do Mushi, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da opção E + contato triplo15,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.453.0/code516: canvas 520, pés na base, cada pose
  substituindo slot blend `m2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (blend do Mushi já baixo; ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Mushi **89→65/912**; Mushi **360→384 poses novas**;
  mushi 870→894 sprites; zips 99 partes/9.163 (sem parte
  nova); fatorPoseMu16 1.1818f; preload só mushi; Sombra sem
  duplicar.
- 3DS 0.428.0: 24/24 em atlas novo `extra_mushi8`
  (rgba5551, frames 2330–2353, tokens FR_XM8_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4102 entradas/48.221.988 bytes, sha256
  `5b8d8e884b4e…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.316.0: 24/24 `POSE_XMU16_*` com PNG próprio em
  mushi (NPOSE 1710→1734, TEX_MAX 2033→2057, BASE_B
  1639→1663, pose só-Mushi ch=4/9), token trocado nos
  clips `_MUSHI`, canvas/âncora da pose-base. Pino espelho
  Mushi 299→323 acompanhado.

## Ressalvas
Braços definidos em algumas; entrada com palmas abertas;
taunt apontando dedo; idle/correr prep e volta parecidas;
agachar_prep com mão no chão; dash_tras_prep lê avanço;
virar_prep de costas; freada_prep lê corrida;
bloquear_agachado_prep com rosto coberto; voltas leem
guarda; canvas-base baixo no R36S em agachar/guarda baixa
(170×204), correr_volta (258×360), pular (287×380) e
dash_tras (269×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 65/912.

## Testes host (não é aparelho)
Frente (`testar_triplo16_mushi.py`, FALHAS 0, inclui blend
65 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo16-mushi-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Sombra triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
