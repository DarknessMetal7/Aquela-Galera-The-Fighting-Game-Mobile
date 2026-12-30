# Triplo22 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl22_*` do Gil Kurtinho, preparação e volta
de virar_defesa, cair, levantar, tonto, virar_agachado,
pouso, pouso_corrida, pouso_andar, pouso_agachado,
entrar_guarda, sair_guarda_passo e
entrar_guarda_agachado, 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo21,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.522.0/code585: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (15 blend + 9 referência repetida sem
  `hit=` onde o blend do clip próprio esgotou:
  virar_agachado_volta, pouso_volta, pouso_corrida_volta,
  pouso_andar prep/volta, entrar_guarda prep/volta,
  sair_guarda_passo prep/volta; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Gil **42→27/942**;
  Gil **504→528 poses novas**; gil 802→826 sprites; zips 115
  partes/10.819 (sem parte nova); fatorPoseGl22 1.1818f;
  preload só gil; Sombra sem duplicar.
- 3DS 0.497.0: 24/24 em atlas novo `extra_gil14`
  (rgba5551, frames 3986–4009, tokens FR_XG14_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5827 entradas/64.994.862 bytes,
  sha256 `bf652a486263…`. Clips próprios (cair, levantar,
  tonto no cair próprio, virar/entrar agachado, pouso no
  cair_chao próprio, pouso agachado no apanhar agachado
  próprio, sair passo na esquiva própria) e vizinhos
  declarados onde o próprio/genérico esgotou
  (virar_defesa/entrar_guarda no cair_ko genérico),
  no manifesto-3ds.json.
- R36S 2.385.0: 24/24 `POSE_XGL22_*` com PNG próprio em
  gil-marvila (NPOSE 3366→3390, TEX_MAX 3833→3857,
  BASE_B 3295→3319, pose só-Gil ch=9), token trocado nos
  clips próprios/vizinhos declarados (virar_defesa/
  levantar/pouso/entrar_guarda na vitória própria, cair/
  tonto no tonto próprio, sair passo/pouso agachado/entrar
  agachado no taunt próprio — chute_baixo esgotou no
  caminho —, pouso corrida/andar no chute vizinho,
  virar_agachado no chute_baixo vizinho),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
cair horizontal; pouso_corrida no ar; sair_guarda_passo_volta
lê guarda agachada; canvas-base baixo no R36S em
virar_agachado prep/volta (170×204); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 27/942; total dos 11: 398.

## Testes host (não é aparelho)
Frente (`testar_triplo22_gil.py`, FALHAS 0, inclui blend
27 e total 398 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigidos no caminho:
chute_baixo esgotado no R36S foi pro taunt próprio declarado
em pouso/entrar agachado, âncora ch do Rafael 8/9).
Mobile sem Java/Gradle local; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo22-gil-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Jão/PV triplo22 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
