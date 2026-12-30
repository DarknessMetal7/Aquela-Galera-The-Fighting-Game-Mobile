# Triplo22 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a22_*` do Alex, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo21, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Careca, bandana azul royal, camiseta preta, cargo azul
royal, munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.517.0/code580: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: entrar_guarda_volta no
  VIRAR_DEFESA e sair_guarda_passo_volta no ANDAR_TRAS,
  clips próprios esgotaram; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Alex **97→73/942**;
  Alex **504→528 poses novas**; alex 1020→1044 sprites;
  zips 114 partes/10.699 (sem parte nova); fatorPoseA22
  1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.492.0: 24/24 em atlas novo `extra_alex15`
  (rgba5551, frames 3866–3889, tokens FR_XA15_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5702 entradas/63.833.865 bytes, sha256
  `0f5bb3a47faa…`. Vizinhos declarados onde o clip próprio
  esgotou (pouso_volta no ANDAR, entrar_guarda_volta e
  sair_guarda_passo_prep no BLOQ_TROCA,
  sair_guarda_passo_volta e entrar_guarda_agachado_volta no
  IDLE; ver manifesto-3ds.json).
- R36S 2.380.0: 24/24 `POSE_XA22_*` com PNG próprio em
  alex (NPOSE 3246→3270, TEX_MAX 3713→3737, BASE_B
  3175→3199, pose só-Alex ch=5/9, espelho Alex
  443→467), token trocado nos clips próprios (vizinho
  declarado: sair_guarda_passo_volta no VITORIA_ALEX; ver
  manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigidos no caminho: loop de cache que enche o teto
  2958→2982, espelho Alex conta[1] 443→467 e pino do teste
  clips-alex-5 que comparava a pose crua do quadro trocado
  (agora compara a pose-base).

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; cair diagonal; levantar ajoelhado; tonto com
estrelas; efeitos azuis nos pés em virar_agachado_prep/
pouso_prep; pouso_corrida no ar; pouso_andar_prep lê corrida
agachada e pouso_agachado_prep lê andar (ordem da folha 3);
canvas-base baixo no R36S em virar_defesa/entrar_guarda/
sair_guarda_passo_prep (171×244) e levantar_prep/
virar_agachado/pouso_volta/pouso_agachado_prep (170×204);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Alex 73/942; total dos 11: 461.

## Testes host (não é aparelho)
Frente (`testar_triplo22.py`, FALHAS 0, inclui blend 73 e
total 461 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-alex-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Piu triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
