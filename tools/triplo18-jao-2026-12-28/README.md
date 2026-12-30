# Triplo18 Jão — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `j18_*` do Jão Sequela, preparação e volta
de entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo17, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Rosto magro/alongado, barba curta rala + cavanhaque, brinco,
gorro xadrez preto/branco, camiseta branca geek, jeans azul,
magro braços finos, proporção igual aos demais sem
desproporção. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Guigo autorizou
subir tudo depois de fechar tudo; nada subido nesta rodada.

## Aplicação
- Mobile 0.479.0/code542: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  (ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Jão **130→106/942**; Jão **408→432 poses novas**;
  joao 706→730 sprites; zips 106 partes/9.787 (nova parte7
  do joao); fatorPoseJ18 1.1818f; preload só joao; Sombra sem
  duplicar.
- 3DS 0.454.0: 24/24 em atlas novo `extra_jao11`
  (rgba5551, frames 2954–2977, tokens FR_XJ11_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4752 entradas/54.700.825 bytes,
  sha256 `5206f3dc5bd5…`. Clips próprios (apanhar, bloquear,
  cair, levantar, rolamento, esquiva, rec_aerea), genéricos
  DARK declarados (entrada, taunt, agachar) e vizinhos
  próprios declarados (pular no apanhar aéreo porque
  pular/rec_aerea genéricos esgotaram; andar_tras_volta no
  correr porque andar próprio tinha 1 slot), no
  manifesto-3ds.json.
- R36S 2.342.0: 24/24 `POSE_XJ18_*` com PNG próprio em
  joao-sequela (NPOSE 2334→2358, TEX_MAX 2705→2729,
  BASE_B 2263→2287, pose só-Jão ch=6), token trocado em
  clip próprio (taunt), genéricos DARK e vizinhos declarados
  (bloquear no assenta_block e esquiva no guarda_saida
  porque bloquear_baixo/virar_guarda genéricos esgotaram;
  cair no cair_chao porque o último quadro da derrota é
  pinado; levantar/rec_aerea no tonto próprio), canvas/
  âncora da pose-base. Pino tHit mantido em 20 (apanhar base
  repetida).

## Ressalvas
Braços definidos em algumas; taunt palma aberta; voltas
leem guarda; cair_volta horizontal; rolamento_prep bola
sem rosto claro; esquiva_prep lê recuo; andar_tras_prep lê
sentado/caindo; canvas-base baixo no R36S em pular_prep/
cair_volta (181×171), bloquear (199×440), agachar_prep
(170×204), cair/rolamento (320×300), rolamento_volta
achatado (281×78) e esquiva (171×244); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 106/942; total dos 11: 1.246.

## Testes host (não é aparelho)
Frente (`testar_triplo18_jao.py`, FALHAS 0, inclui blend
106 e total 1.246 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(corrigido no caminho: cair_prep fora do último quadro
pinado da derrota, que derrubava o teste de derrota).
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo18-jao-2026-12-28/`. Host não é
aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
PV triplo18 no mesmo método (fecha a rodada nos 11);
vereditos dele, voz gravada, foto do Jhonatan, aparelho real
e zerar conferindo; só depois subir tudo em bloco com
conferência verde.
