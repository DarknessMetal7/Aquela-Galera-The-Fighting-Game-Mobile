# Triplo22 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n22_*` do Nuscas, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo21, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Cabelo cacheado escuro, barba cheia, camiseta
verde-oliva, cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.516.0/code579: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: virar_agachado_volta no
  SAIR_GUARDA_AGACHADO e sair_guarda_passo_volta no
  SAIR_GUARDA, clips próprios esgotaram; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Nuscas **105→81/942**; Nuscas **504→528 poses novas**;
  nuscas 1014→1038 sprites; zips 114 partes/10.675 (sem
  parte nova); fatorPoseN22 1.1818f; preload só nuscas;
  Sombra sem duplicar.
- 3DS 0.491.0: 24/24 em atlas novo `extra_nuscas14`
  (rgba5551, frames 3842–3865, tokens FR_XN14_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5677 entradas/63.574.975 bytes, sha256
  `bbb75a4537ee…`. Vizinhos declarados onde o clip próprio
  esgotou (entrar_guarda_volta e sair_guarda_passo_prep no
  BLOQ_TROCA, sair_guarda_passo_volta e
  entrar_guarda_agachado_volta no IDLE; ver
  manifesto-3ds.json). Corrigido no caminho: o triplo22
  Batuta não tinha ganhado o livre `quem==1` do
  extraBatuta16, acrescentado junto do `quem==2` do Nuscas.
- R36S 2.379.0: 24/24 `POSE_XN22_*` com PNG próprio em
  nuscas (NPOSE 3222→3246, TEX_MAX 3689→3713, BASE_B
  3151→3175, pose só-Nuscas ch=2/9, espelho Nuscas
  443→467), token trocado nos clips próprios (vizinho
  declarado: sair_guarda_passo_volta no VITORIA_NUSCAS,
  GUARDA_SAIDA esgotou; ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigidos no caminho: loop
  de cache que enche o teto 2934→2958 e pino do teste
  clips-nuscas-5 que comparava a pose crua do quadro
  trocado (agora compara a pose-base).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
diagonal; tonto com estrelas/espirais; pouso_corrida lê
corrida no ar; entrar_guarda_prep palma aberta;
canvas-base baixo no R36S em virar_defesa/entrar_guarda/
sair_guarda_passo_prep (171×244) e levantar_prep/
virar_agachado/pouso_volta/pouso_agachado_prep (170×204);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Nuscas 81/942; total dos 11: 485.

## Testes host (não é aparelho)
Frente (`testar_triplo22.py`, FALHAS 0, inclui blend 81 e
total 485 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Alex triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
