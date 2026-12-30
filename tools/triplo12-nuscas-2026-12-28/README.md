# Triplo12 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n12_*` do Nuscas, preparação e volta dos
golpes (soco, soco baixo, chute pesado, rasteira, rodado,
agarrão, giro, especial samambaia, MAX, empurrão CD, aéreo,
recuo), 4 folhas chroma magenta 1600×800 3×2 da opção D,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Cabelo cacheado escuro, barba cheia,
camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.406.0/code469: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Nuscas **345→321/942**; Nuscas
  **264→288 poses novas**; nuscas 774→798 sprites; zips
  86 partes/8.035; fatorPoseN1220261228 1.1818f; preload
  só nuscas; Sombra sem duplicar. Agarrão em clip vizinho
  declarado (EMPURRAO_CD, sem clip de agarrão do Nuscas).
- 3DS 0.381.0: 24/24 em atlas novo `extra_nuscas4`
  (rgba5551, frames 1202–1225, tokens FR_XN4_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 2927 entradas/36726763 bytes, sha256
  `bc2e5b96004e…`. Clips vizinhos declarados no manifesto.
- R36S 2.269.0: 24/24 `POSE_XN12_*` com PNG próprio em
  nuscas (NPOSE 582→606, TEX_MAX 785→809, BASE_B 511→535,
  pose só-Nuscas ch=2/9), token trocado em clip próprio/
  vizinho declarado, canvas/âncora da pose-base. Extras
  fora dos zips de sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; `empurrao_volta` e
`aereo_volta` leem golpe ativo; `recuo_prep`/`rodado_prep`
de costas; especial/MAX com aura grande; voltas de
soco/chute/MAX/recuo leem guarda; `giro_volta` lê corrida;
ativas em slot sem `hit=` (o quadro do golpe em si segue o
de antes — a pose nova completa a preparação/volta do
movimento, não o impacto). Blend restante 321/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_nuscas.py`, FALHAS 0, inclui blend
321), idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK** (pinos TEX_MAX/NPOSE/conta/espelho Nuscas 227
atualizados). Mobile: sem Java/Gradle local, captura
Robolectric não rodada nesta leva; contato das aplicadas em
`capturas-reais/triplo12-nuscas-2026-12-28/` (contato não
é captura do jogo). Host não é aparelho.

Está em 68%, faltam 32% (leva fecha frente do Nuscas;
porcentagem sobe com o conjunto das frentes, recálculo da
conversa principal). Gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%). Nada subido, sem CI.

## Próximo
Alex triplo12 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
