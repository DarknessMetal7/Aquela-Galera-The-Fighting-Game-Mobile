# Triplo22 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf22_*` do Rafael Magrão, preparação e volta
de virar_defesa, cair, levantar, tonto, virar_agachado,
pouso, pouso_corrida, pouso_andar, pouso_agachado,
entrar_guarda, sair_guarda_passo e
entrar_guarda_agachado, 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo21,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.521.0/code584: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (cair/levantar/tonto_prep na entrada,
  tonto_volta/virar_agachado_prep no taunt,
  virar_agachado_volta/pouso_volta/pouso_andar na derrota,
  entrar_guarda_prep no rolamento,
  entrar_guarda_volta/sair_guarda_passo_prep no bloquear
  agachado; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Rafael **66→42/942**; Rafael **504→528
  poses novas**; rafael 802→826 sprites; zips 115
  partes/10.795 (sem parte nova); fatorPoseRf22 1.1818f;
  preload só rafael; Sombra sem duplicar.
- 3DS 0.496.0: 24/24 em atlas novo `extra_rafael14`
  (rgba5551, frames 3962–3985, tokens FR_XR14_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5802 entradas/64.786.700 bytes,
  sha256 `4e8077a9082e…`. Clips próprios (cair, levantar,
  virar/entrar agachado) e vizinhos declarados onde o
  próprio/genérico esgotou (virar_defesa/entrar_guarda no
  cair_ko genérico, tonto no cair próprio, pouso/pouso
  corrida/pouso andar no cair_chao próprio, pouso agachado
  no apanhar agachado próprio, sair passo na esquiva
  própria), no manifesto-3ds.json.
- R36S 2.384.0: 24/24 `POSE_XRF22_*` com PNG próprio em
  rafael-nazario (NPOSE 3342→3366, TEX_MAX 3809→3833,
  BASE_B 3271→3295, pose só-Rafael ch=8/9), token trocado
  nos clips próprios/vizinhos declarados (virar_defesa/
  levantar/pouso/entrar_guarda na vitória própria, cair/
  tonto no tonto próprio, sair passo no taunt próprio,
  pouso corrida/andar no chute e agachados no chute_baixo
  vizinhos — apanhar_baixo esgotou no caminho),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda/cambaleio;
cair horizontal; pouso_corrida no ar; canvas-base baixo no
R36S em virar_agachado_volta/entrar_guarda_agachado
(170×204); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 42/942;
total dos 11: 413.

## Testes host (não é aparelho)
Frente (`testar_triplo22_rafael.py`, FALHAS 0, inclui blend
42 e total 413 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-rafael-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Gil/Jão/PV triplo22 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
