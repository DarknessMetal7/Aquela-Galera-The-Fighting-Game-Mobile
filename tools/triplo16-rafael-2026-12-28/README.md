# Triplo16 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf16_*` do Rafael Magrão, preparação e volta
de entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo15, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magrão, braços
finos, topo descolorido, bigode fino + faixa no queixo,
piercing, faixa vermelha na cintura, cambaleando estilo
Chin, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.455.0/code518: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Rafael **210→186/942**; Rafael
  **360→384 poses novas**; rafael 658→682 sprites; zips 99
  partes/9.211 (sem parte nova); fatorPoseRf16 1.1818f;
  preload só rafael; Sombra sem duplicar. Vizinhos declarados
  em trocas-clips.json (idle/dash frente/freada/pouso_volta
  esgotados: entrar/sair guarda, corrida, andar fim, pouso
  andar).
- 3DS 0.430.0: 24/24 em atlas novo `extra_rafael8`
  (rgba5551, frames 2378–2401, tokens FR_XR8_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4152 entradas/48.812.892 bytes,
  sha256 `2e0ee52ee6e3…`. Clips próprios (correr, dash trás,
  bloquear agachado), virar genérico e cena de história do
  Rafael declarada onde os genéricos esgotaram
  (entrada/taunt/idle/pular/agachar/dash frente/pouso/
  freada), no manifesto-3ds.json.
- R36S 2.318.0: 24/24 `POSE_XRF16_*` com PNG próprio em
  rafael-nazario (NPOSE 1758→1782, TEX_MAX 2081→2105 pior
  par 1782+323, BASE_B 1687→1711, pose só-Rafael ch=8/9),
  token trocado em clip próprio (taunt) e genéricos DARK
  declarados, canvas/âncora da pose-base. Pino acompanhado:
  ciclo de correr aceita poseBaseB==POSE_CORRER3
  (rf16_correr_prep no quadro 8 do CLIP_CORRER_DARK).

## Ressalvas
Braços muito finos/definidos em algumas; idle prep/volta
parecidas; taunt_prep palma aberta; pular_volta braço alto;
dash_tras_prep lê avanço; virar_prep torcendo ombros;
bloquear agachado prep/volta parecidas; voltas leem
guarda/cambaleio; canvas-base baixo no R36S em
bloquear_agachado_prep (170×204), agachar/pouso_volta/
dash frente (360 de altura); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 186/942.

## Testes host (não é aparelho)
Frente (`testar_triplo16_rafael.py`, FALHAS 0, inclui blend
186 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (pino do ciclo de correr
acompanhado). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo16-rafael-2026-12-28/`. Host não é
aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo16 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
