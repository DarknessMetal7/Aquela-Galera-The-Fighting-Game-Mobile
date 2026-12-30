# Triplo20 Nuscas — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `n20_*` do Nuscas, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo19, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.494.0/code557: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (bloquear_volta no
  BLOQUEAR_AGACHADO e agachar no ENTRAR_GUARDA_AGACHADO;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Nuscas **153→129/942**; Nuscas **456→480 poses
  novas**; nuscas 966→990 sprites; zips 110 partes/10.147
  (sem parte nova); fatorPoseN20 1.1818f; preload só
  nuscas; Sombra sem duplicar.
- 3DS 0.469.0: 24/24 em atlas novo `extra_nuscas12`
  (rgba5551, frames 3314–3337, tokens FR_XN12_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5127 entradas/58.322.946 bytes, sha256
  `46a599a6961e…`. Vizinhos declarados: descer_defesa no
  IDLE, subir_defesa no BLOQUEAR, sair_guarda_agachado no
  AGACHAR. Corrigido no caminho defeito irmão do triplo20
  Batuta: free do extraDarkness14 duplicado e extraBatuta14
  sem free; agora cada um com o seu, mais extraNuscas12.
- R36S 2.357.0: 24/24 `POSE_XN20_*` com PNG próprio em
  nuscas (NPOSE 2694→2718, TEX_MAX 3113→3137, BASE_B
  2623→2647, pose só-Nuscas ch=2/9, espelho Nuscas
  395→419), token trocado nos clips próprios/vizinhos
  declarados (bloquear na GUARDA_SEG_PE, bloquear agachado
  e sair na GUARDA_SEG_BAIXA, agachar no AGACHADO,
  descer na GUARDA_SAIDA, subir na GUARDA_ENTRADA_PE,
  pouso no FREIO), canvas/âncora da pose-base. Corrigido no
  caminho: loops de cache do teste 2454→2478 para encher o
  teto 3137.

## Ressalvas
Braços definidos em algumas; max aura dourada grande nos
pés; virar_corrida volta de costas; voltas leem guarda;
canvas-base baixo no R36S em bloquear/descer/subir prep
(171×244), bloquear agachado prep/agachar volta/sair
(170×204), levantar (181×171) e rec_aerea (320×300);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Nuscas 129/942; total dos 11: 917.

## Testes host (não é aparelho)
Frente (`testar_triplo20.py`, FALHAS 0, inclui blend 129 e
total 917 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após a correção do loop de
cache acima). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo20-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Alex triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
