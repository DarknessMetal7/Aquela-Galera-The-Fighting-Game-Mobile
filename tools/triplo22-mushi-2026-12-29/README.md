# Triplo22 Mushi — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `mu22_*` do Mushi, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
magenta 1600×800 3×2 da opção E + contato triplo21,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.519.0/code582: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; pouso_corrida no vizinho
  CLIP_ENTRADA_MUSHI declarado, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Mushi **0→0/912**;
  Mushi **504→528 poses novas**; mushi 1014→1038 sprites;
  zips 115 partes/10.747 (nova parte11); fatorPoseMu22
  1.1818f; preload só mushi; Sombra sem duplicar.
- 3DS 0.494.0: 24/24 em atlas novo `extra_mushi14`
  (rgba5551, frames 3914–3937, tokens FR_XMU14_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5752 entradas/64.256.633 bytes, sha256
  `751794da5310…`. Vizinhos declarados onde o clip próprio
  esgotou (entrar_guarda_prep/volta e sair_guarda_passo_prep
  no BLOQ_TROCA, pouso_volta no ANDAR, sair_guarda_passo_volta
  e entrar_guarda_agachado_volta no IDLE; ver
  manifesto-3ds.json). Corrigido no caminho: clip BLOQUEAR
  esgotado, entrar_guarda_prep foi pro BLOQ_TROCA declarado.
- R36S 2.382.0: 24/24 `POSE_XMU22_*` com PNG próprio em
  mushi (NPOSE 3294→3318, TEX_MAX 3761→3785, BASE_B
  3223→3247, pose só-Mushi ch=4/9, espelho Mushi 443→467),
  token trocado nos clips próprios (vizinho declarado:
  sair_guarda_passo_volta no VITORIA_MUSHI, GUARDA_SAIDA
  esgotado; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigidos no caminho: pinos
  TEX_MAX/NPOSE/conta/ultima/cache e quadro pinado da
  GUARDA_ENTRADA_PE_MUSHI[2] comparando a pose-base.

## Ressalvas
Braços definidos em algumas; cair diagonal; levantar
ajoelhado; tonto com estrelas; pouso_corrida no ar;
entrar_guarda_prep palma aberta; voltas leem guarda;
canvas-base baixo no R36S em virar_defesa/entrar_guarda/
sair_guarda_passo_prep (171×244), levantar_prep/
virar_agachado/pouso_volta/pouso_agachado_prep (170×204) e
cair (320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Mushi
0/912; total dos 11: 437.

## Testes host (não é aparelho)
Frente (`testar_triplo22_mushi.py`, FALHAS 0, inclui blend 0
e total 437 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-mushi-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Sombra triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
