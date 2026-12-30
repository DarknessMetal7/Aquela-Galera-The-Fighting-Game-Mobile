# Triplo13 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n13_*` do Nuscas, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da opção D + folha triplo12, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.417.0/code480: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip de
  movimentação, ticks/hitboxes/dano intactos. Blend Nuscas
  **321→297/942**; Nuscas **288→312 poses novas**; nuscas
  798→822 sprites; zips 88 partes/8.299; fatorPoseN13
  1.1818f; preload só nuscas; Sombra sem duplicar.
  Contagens Darkness/Batuta do comentário do workflow
  corrigidas (850/867, estavam defasadas).
- 3DS 0.392.0: 24/24 em atlas novo `extra_nuscas5`
  (rgba5551, frames 1466–1489, tokens FR_XN5_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3202 entradas/39.269.259 bytes, sha256
  `0923e9c3053a…`. Clips próprios de movimentação do Nuscas
  declarados no manifesto-3ds.json. Defeito irmão corrigido:
  `extra_nuscas4` carregava com `atlasResidente[1]` (Batuta),
  agora `[2]` (Nuscas).
- R36S 2.280.0: 24/24 `POSE_XN13_*` com PNG próprio em
  nuscas (NPOSE 846→870, TEX_MAX 1097→1121, BASE_B
  775→799, pose só-Nuscas ch=2/9), token trocado nos clips
  `_NUSCAS` de movimentação, canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; agachar_prep/agachar_volta bem
parecidas; taunt_prep apontando o dedo; correr_volta lê
corrida (sem freada/poeira); voltas leem guarda; canvas-base
baixo no R36S em agachar/defender/cair/levantar (pose
encaixada no molde agachado/guarda/chão); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante 297/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13.py`, FALHAS 0, inclui blend 297
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: loop de cache
774→798 enchendo o teto 1121 e pino espelho Nuscas
227→251). Mobile sem
Java/Gradle local, captura Robolectric não rodada; contato
das aplicadas (não é captura do jogo) em
`capturas-reais/triplo13-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Alex triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
