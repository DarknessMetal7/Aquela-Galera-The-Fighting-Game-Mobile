# Triplo24 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk24_*` do Darkness, preparação e volta de
garra_rasteira, rekka3, garra_descendente, vitoria,
apanhar_aereo, tonto, agachar, rolamento, esquiva,
virar_defesa, impacto_guarda e corrida_inicio_parado,
4 folhas chroma verde 1600×800 3×2 da opção D + contato
triplo23, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrinho, cabelão cacheado roxo,
bigode+cavanhaque, lápis nos olhos, mãos sempre em garra,
nunca punho nem projétil. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.536.0/code599: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio
  (17 slots blend; 7 referência repetida sem `hit=` onde o
  blend do clip esgotou; garra_rasteira_volta no vizinho
  SAIR_GUARDA declarado), ticks/hitboxes/dano intactos.
  Blend Darkness **33→16/976**; Darkness **600→624 poses
  novas**; guigo 1090→1114 sprites; zips 122 partes/11.155
  (nova parte guigo17); fatorPoseDk24 1.1818f; preload só
  guigo; Sombra sem duplicar.
- 3DS 0.511.0: 24/24 em atlas novo `extra_darkness18`
  (rgba5551, frames 4322–4345, tokens FR_XD18_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6177 entradas/68.313.300 bytes, sha256
  `f3d8fa06c09d…`. Vizinho declarado CLIP_CAIR_KO_Q em todas
  (clips próprios do Darkness esgotados; ver
  manifesto-3ds.json).
- R36S 2.399.0: 24/24 `POSE_XD24_*` com PNG próprio em guigo
  (NPOSE 3702→3726, TEX_MAX 4193→4217, BASE_B 3631→3655,
  pose só-Darkness ch=0), token trocado nos clips próprios
  GARRA_DARK1/2/3, VITORIA/TAUNT, ASSENTA_HIT e vizinho
  declarado SUPER_DARK_CHAMADA onde os próprios esgotaram
  (ver manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigido no caminho: corrida_inicio_parado saiu dos clips
  ANDAR/CORRER pinados no ciclo, da chamada do super e da
  derrota pinados, e entrou no GARRA_DARK2 com base/tabelas
  alinhadas ao slot (canvas 199×440) depois de derrubar o
  `make teste` três vezes.

## Ressalvas
Braços definidos em algumas; casaco grande; vitória
prep/volta cruzadas semelhantes; tonto prep mãos na cabeça
com rosto escondido; rolamento prep mão no chão sem bola;
esquiva prep palmas abertas; impacto prep mãos juntas;
voltas leem guarda; canvas-base estreito no R36S em várias
(199–200×440); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
16/976; total dos 11: 206.

## Testes host (não é aparelho)
Frente (`testar_triplo24.py`, FALHAS 0, inclui blend 16 e
total 206 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-darkness-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal;
triplo23 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
