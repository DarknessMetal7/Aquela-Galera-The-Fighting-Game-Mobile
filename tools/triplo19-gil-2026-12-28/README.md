# Triplo19 Gil — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `gl19_*` do Gil Kurtinho, preparação e volta
de tonto, impacto de guarda, impacto de guarda agachado,
cair, sumiço, vitória, recuo, apanhar aéreo, andar para
trás, pouso para andar, rolamento e esquiva, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo18, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelão castanho ondulado até os ombros, bigode/cavanhaque/
barba curta, tatuagens, camiseta cinza-escuro, corrente
prateada, cargo preta, magro, proporção do Darkness.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**. Subida em bloco só depois
de fechar tudo (autorizado 2026-12-28 20:13); nada subido
nesta rodada.

## Aplicação
- Mobile 0.489.0/code552: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto no apanhar/cair, sumiço no
  virar_defesa, recuo no andar_tras; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Gil **114→90/942**;
  Gil **432→456 poses novas**; gil 730→754 sprites; zips
  109 partes/10.027 (sem parte nova); fatorPoseGl19
  1.1818f; preload só gil; Sombra sem duplicar.
- 3DS 0.464.0: 24/24 em atlas novo `extra_gil11`
  (rgba5551, frames 3194–3217, tokens FR_XG11_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5002 entradas/57.097.642 bytes,
  sha256 `1640e540bb33…`. Clips próprios (impacto agachado,
  cair/cair_chao, recuo dash_tras, apanhar aéreo, rolamento,
  esquiva), genéricos DARK declarados (tonto, impacto
  guarda no bloq_troca, sumiço virar_agachado, vitória) e
  vizinhos declarados (impacto_guarda_volta no bloquear
  genérico, recuo_volta no dash_tras genérico, andar_tras
  no virar_andar genérico/DARK), no manifesto-3ds.json.
- R36S 2.352.0: 24/24 `POSE_XGL19_*` com PNG próprio em
  gil-marvila (NPOSE 2574→2598, TEX_MAX 2969→2993,
  BASE_B 2503→2527, pose só-Gil ch=9), token trocado nos
  clips próprios (tonto, vitória, recuo no taunt próprio) e
  vizinhos declarados (impacto/pouso na guarda_seg_pe,
  impacto agachado na guarda_seg_baixa, cair no tonto
  próprio, sumiço/rolamento no agachado, apanhar_aereo no
  apanhar Dark e volta no tonto próprio, andar_tras/
  esquiva na entrada), canvas/âncora da pose-base. Pino
  tHit mantido em 20.

## Ressalvas
Braços definidos em algumas; vitória sorriso; cair
horizontal; sumiço de costas; voltas leem guarda;
rolamento sem bola; pouso_prep lê guarda; canvas-base
baixo no R36S em impacto guarda/pouso_volta (171×244),
impacto agachado/sumiço (327×360), sumiço_volta/
rolamento (170×204) e cair (259×400/257×400); ativas em
slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 90/942; total dos 11: 1.037.

## Testes host (não é aparelho)
Frente (`testar_triplo19_gil.py`, FALHAS 0, inclui blend
90 e total 1.037 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo19-gil-2026-12-28/`. Host não é
aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Jão/PV triplo19 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; só depois subir tudo em bloco com
conferência verde.
