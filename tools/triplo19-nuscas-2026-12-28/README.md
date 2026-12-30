# Triplo19 Nuscas — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `n19_*` do Nuscas, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
giro, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.483.0/code546: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (giro_volta no CLIP_TAUNT_NUSCAS e
  recuo no CLIP_ANDAR_TRAS_NUSCAS, clips próprios sem slot
  blend; ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Nuscas **177→153/942**; Nuscas **432→456 poses
  novas**; nuscas 942→966 sprites; zips 108 partes/9.883
  (nova parte nuscas11); fatorPoseN19 1.1818f; preload só
  nuscas; Sombra sem duplicar.
- 3DS 0.458.0: 24/24 em atlas novo `extra_nuscas11`
  (rgba5551, frames 3050–3073, tokens FR_XN11_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4852 entradas/55.632.853 bytes, sha256
  `b4db7a3ebcc8…`. Vizinhos declarados: impacto de guarda no
  CLIP_NUSCAS_BLOQUEAR_TICK_Q, recuo/andar_tras/pouso_andar
  no CLIP_NUSCAS_ANDAR_TICK_Q.
- R36S 2.346.0: 24/24 `POSE_XN19_*` com PNG próprio em
  nuscas (NPOSE 2430→2454, TEX_MAX 2825→2849, BASE_B
  2359→2383, pose só-Nuscas ch=2/9, espelho Nuscas
  371→395), token trocado nos clips próprios/vizinhos
  declarados (impacto guarda e pouso_andar no
  GUARDA_SEG_PE, impacto agachado no GUARDA_SEG_BAIXA, cair
  e rolamento no AGACHADO, recuo no TAUNT, apanhar aéreo no
  APANHAR, andar_tras no ENTRADA, esquiva no
  VIRAR_AGACHADO), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; tonto prep mãos na cabeça;
cair volta engatinhando; giro prep lê joelhada; voltas leem
guarda; rolamento prep/volta sem bola, mão no chão;
canvas-base baixo no R36S em impacto agachado
volta/rolamento prep/esquiva (170×204) e pouso_andar
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Nuscas
153/942; total dos 11: 1.150.

## Testes host (não é aparelho)
Frente (`testar_triplo19.py`, FALHAS 0, inclui blend 153 e
total 1.150 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo19-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Alex triplo19 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
