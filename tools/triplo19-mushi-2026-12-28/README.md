# Triplo19 Mushi — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `mu19_*` do Mushi, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
sumiço, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma magenta
1600×800 3×2 da opção E + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Camiseta vermelha lisa, cargo cinza-escuro, tênis azul, cabelo
cacheado escuro, bigode/cavanhaque pequeno, judô, proporção do
Darkness, sem avental/raio azul. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.486.0/code549: canvas 520, pés na base, 17 poses
  substituindo os últimos slots blend `m2_b_*` sem `hit=`
  (vizinhos declarados em trocas-clips.json — entrada, taunt,
  virar/descer/subir defesa, pousos, entrar/sair guarda
  agachado, derrota, chute aéreo, pouso_andar) e 7 em
  referência repetida sem `hit=` com o blend esgotado
  (andar_tras_volta, pouso_andar, rolamento, esquiva),
  ticks/hitboxes/dano intactos. Blend Mushi **17→0/912**;
  Mushi **432→456 poses novas**; mushi 942→966 sprites; zips
  109 partes/9.955 (sem parte nova); fatorPoseMu19 1.1818f;
  preload só mushi; Sombra sem duplicar.
- 3DS 0.461.0: 24/24 em atlas novo `extra_mushi11`
  (rgba5551, frames 3122–3145, tokens FR_XMU11_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4927 entradas/56.294.355 bytes, sha256
  `024637e3132e…`. Vizinhos declarados: impacto guarda no
  BLOQUEAR, impacto agachado no BLOQUEAR_AGACH, cair no
  QUEDA_PEND/CAIR_CHAO, recuo no SKID, andar_tras no ANDAR,
  pouso_andar no POUSO.
- R36S 2.349.0: 24/24 `POSE_XMU19_*` com PNG próprio em
  mushi (NPOSE 2502→2526, TEX_MAX 2897→2921, BASE_B
  2431→2455, pose só-Mushi ch=4/9, espelho Mushi 371→395),
  token trocado nos clips próprios/vizinhos declarados
  (impacto guarda e pouso_andar no GUARDA_SEG_PE, impacto
  agachado no GUARDA_SEG_BAIXA, cair/rolamento no CAIR_CHAO,
  sumiço no VIRAR, andar_tras no ENTRADA, esquiva no
  VIRAR_GUARDA), canvas/âncora da pose-base. Pino do espelho
  Mushi corrigido no caminho (371→395).

## Ressalvas
Braços definidos em algumas; tonto_prep mãos abertas perto da
cabeça; voltas leem guarda; cair_prep horizontal; sumiço_prep
agachado de costas parcial; vitória_prep punho erguido;
recuo_prep palmas abertas; apanhar_aereo_volta lê dash;
rolamento sem bola (prep agachado, volta engatinhando);
esquiva_prep lê agachar/dash; canvas-base baixo no R36S em
impacto agachado volta (170×204), pouso_andar/esquiva
(171×244) e cair_prep achatado (281×78); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante Mushi 0/912; total dos 11: 1.085.

## Testes host (não é aparelho)
Frente (`testar_triplo19_mushi.py`, FALHAS 0, inclui blend 0
e total 1.085 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo19-mushi-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Sombra triplo19 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
