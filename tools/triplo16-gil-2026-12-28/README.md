# Triplo16 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl16_*` do Gil Kurtinho, preparação e volta
de entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo15, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelão castanho
ondulado até os ombros, bigode/cavanhaque/barba curta,
tatuagens, camiseta cinza-escuro, corrente prateada, cargo
preta, magro, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.456.0/code519: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Gil **186→162/942** (total dos 11:
  1.750); Gil **360→384 poses novas**; gil 658→682 sprites;
  zips 99 partes/9.235 (sem parte nova); fatorPoseGl16
  1.1818f na cadeia após Rf16; preload só gil; Sombra sem
  duplicar. Vizinhos declarados em trocas-clips.json
  (idle/dash frente/freada/pouso_volta/virar_volta
  esgotados: sair guarda, corrida, andar fim, pouso andar,
  virar agachado).
- 3DS 0.431.0: 24/24 em atlas novo `extra_gil8`
  (rgba5551, frames 2402–2425, tokens FR_XG8_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4177 entradas/49.032.025 bytes,
  sha256 `828c195f74a2…`. Clips próprios (correr, dash trás,
  bloquear agachado) e cena de história do Gil declarada
  onde os genéricos esgotaram (entrada/taunt/idle/pular/
  agachar/dash frente/virar/pouso/freada — CLIP_VIRAR_Q
  esgotado), no manifesto-3ds.json.
- R36S 2.319.0: 24/24 `POSE_XGL16_*` com PNG próprio em
  gil-marvila (NPOSE 1782→1806, TEX_MAX 2105→2129 pior
  par 1806+323, BASE_B 1711→1735, pose só-Gil ch=9),
  token trocado em clip próprio (taunt), genéricos DARK e
  vizinhos declarados (dash trás no CLIP_ASSENTA_DASHBACK
  genérico e pouso no CLIP_DERROTA_DARK, porque
  ASSENTA_DASHBACK_DARK/DASH_TRAS_DARK/POUSO_DARK/POUSO
  esgotaram), canvas/âncora da pose-base. Pino acompanhado:
  tBloqB 14→15 (gl16 bloquear agachado +1 pose).

## Ressalvas
Braços definidos em algumas; taunt palma aberta e sorriso
largo; idle prep/volta parecidas; dash_tras_prep lê queda
para trás; virar_prep de costas; freada_prep lê corrida;
bloquear agachado punhos no rosto; voltas leem guarda;
canvas-base baixo no R36S em bloquear_agachado_prep
(170×204), pouso_volta (281×78, achatado), correr_prep/
agachar_prep/dash frente/freada_volta (360/300 de altura);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante 162/942.

## Testes host (não é aparelho)
Frente (`testar_triplo16_gil.py`, FALHAS 0, inclui blend
162 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (pino tBloqB acompanhado).
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo16-gil-2026-12-28/`. Host não é
aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo16 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; subida em bloco só quando ele mandar.
