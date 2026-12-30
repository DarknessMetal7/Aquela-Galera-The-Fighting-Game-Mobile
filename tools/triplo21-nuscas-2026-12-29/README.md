# Triplo21 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n21_*` do Nuscas, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo20,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Cabelo cacheado escuro, barba cheia,
camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.505.0/code568: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Nuscas **129→105/942**; Nuscas **480→504 poses
  novas**; nuscas 990→1014 sprites; zips 111 partes/10.411
  (sem parte nova); fatorPoseN21 1.1818f; preload só
  nuscas; Sombra sem duplicar.
- 3DS 0.480.0: 24/24 em atlas novo `extra_nuscas13`
  (rgba5551, frames 3578–3601, tokens FR_XN13_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5402 entradas/60.982.145 bytes, sha256
  `7d95074f7606…`. Clips próprios do Nuscas (taunt/vitória/
  apanhar aéreo/tonto/queda/rolamento/esquiva/recuo/
  bloquear/bloquear agachado/cair KO/idle; ver
  manifesto-3ds.json).
- R36S 2.368.0: 24/24 `POSE_XN21_*` com PNG próprio em
  nuscas (NPOSE 2958→2982, TEX_MAX 3401→3425, BASE_B
  2887→2911, pose só-Nuscas ch=2/9, espelho Nuscas
  419→443), token trocado nos clips próprios (andar_tras
  no CLIP_ANDAR_NUSCAS, impacto guarda na GUARDA_SEG_PE,
  impacto agachado na GUARDA_SEG_BAIXA, sair guarda na
  GUARDA_SAIDA; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigidos no caminho: tokens POSE_XN21_*
  truncados pela fatia pose[5:] (n21_ tem 4 caracteres) e
  loop de cache 2694→2718 para encher o teto 3425.

## Ressalvas
Braços definidos em algumas; taunt palma aberta; tonto com
estrelas/espirais; cair_volta horizontal; rolamento sem
bola, volta engatinhando; voltas leem guarda; canvas-base
baixo no R36S em impacto_guarda_prep/sair_guarda_prep
(171×244), impacto agachado (170×204), cair_volta
(181×171), derrota (281×78) e apanhar_aereo_volta/cair_prep
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Nuscas
105/942; total dos 11: 701.

## Testes host (não é aparelho)
Frente (`testar_triplo21.py`, FALHAS 0, inclui blend 105 e
total 701 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Alex triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
