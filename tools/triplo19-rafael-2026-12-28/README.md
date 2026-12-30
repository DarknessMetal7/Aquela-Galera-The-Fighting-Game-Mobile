# Triplo19 Rafael — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `rf19_*` do Rafael Magrão, preparação e volta
de tonto, impacto de guarda, impacto de guarda agachado,
cair, sumiço, vitória, recuo, apanhar aéreo, andar para
trás, pouso para andar, rolamento e esquiva, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo18, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Magrão, braços finos, topo descolorido, bigode fino + faixa
no queixo, piercing, faixa vermelha na cintura, cambaleando
estilo Chin, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido nesta rodada.

## Aplicação
- Mobile 0.488.0/code551: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto no apanhar, sumiço no
  virar_agachado, recuo no andar_tras e pouso_andar_volta no
  andar, clips próprios sem slot blend; ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Rafael **138→114/942**; Rafael **432→456 poses
  novas**; rafael 730→754 sprites; zips 109 partes/10.003
  (sem parte nova); fatorPoseRf19 1.1818f; preload só
  rafael; Sombra sem duplicar.
- 3DS 0.463.0: 24/24 em atlas novo `extra_rafael11`
  (rgba5551, frames 3170–3193, tokens FR_XR11_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4977 entradas/56.896.064 bytes,
  sha256 `40707afe2aed…`. Clips próprios (impacto agachado,
  cair, recuo dash_tras, apanhar aéreo, rolamento, esquiva),
  genéricos DARK declarados (tonto, sumiço virar_agachado,
  vitória) e vizinhos declarados (impacto guarda no
  bloq_troca porque bloquear próprio esgotou; andar_tras/
  pouso no andar/virar_andar), no manifesto-3ds.json.
- R36S 2.351.0: 24/24 `POSE_XRF19_*` com PNG próprio em
  rafael-nazario (NPOSE 2550→2574, TEX_MAX 2945→2969,
  BASE_B 2479→2503, pose só-Rafael ch=8/9), token trocado
  nos clips próprios (tonto, vitória) e vizinhos declarados
  (impacto/pouso na guarda_seg_pe, impacto agachado na
  guarda_seg_baixa, sumiço/rolamento no agachado, recuo no
  taunt próprio, apanhar_aereo no apanhar, andar_tras/
  esquiva na entrada; cair no tonto próprio porque
  derrota/cair_chao/agachado têm quadros pinados),
  canvas/âncora da pose-base. Pino tHit mantido em 20.

## Ressalvas
Braços definidos em algumas; vitória sorriso largo; cair
horizontal; sumiço de costas; voltas leem guarda/cambaleio;
rolamento sem bola; pouso_prep lê guarda; canvas-base
baixo no R36S em impacto agachado/sumiço_volta (170×204),
impacto guarda/pouso (171×244), cair_prep (320×300) e
cair_volta (181×171); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 114/942;
total dos 11: 1.061.

## Testes host (não é aparelho)
Frente (`testar_triplo19_rafael.py`, FALHAS 0, inclui blend
114 e total 1.061 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(corrigido no caminho: cair_prep/volta fora dos quadros
pinados da derrota/cair_chao/agachado para o tonto
próprio, que derrubava os testes de derrota e clips do
Darkness). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo19-rafael-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Gil/Jão/PV triplo19 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; só depois subir tudo em bloco com
conferência verde.
