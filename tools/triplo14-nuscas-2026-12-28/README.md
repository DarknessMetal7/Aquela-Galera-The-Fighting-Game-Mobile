# Triplo14 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n14_*` do Nuscas, preparação e volta dos
golpes (soco, soco baixo, chute pesado, rasteira, rodado,
agarrão, especial samambaia, MAX, empurrão CD, aéreo,
recuo, ombro), 4 folhas chroma magenta 1600×800 3×2 da
opção D + folha triplo12, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelo cacheado
escuro, barba cheia, camiseta verde-oliva, cargo preta,
tênis preto/branco, magro, sem casaco/touca/computador.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.428.0/code491: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip do golpe
  (vizinhos declarados em trocas-clips.json: soco_volta em
  SOCO_AEREO, agarrão/empurrão em EMPURRAO_CD, ombro em
  GIRO_AVANCANDO), ticks/hitboxes/dano intactos. Blend Nuscas
  **297→273/942**; Nuscas **312→336 poses novas**; nuscas
  822→846 sprites; zips 90 partes/8.563; fatorPoseN14
  1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.403.0: 24/24 em atlas novo `extra_nuscas6`
  (rgba5551, frames 1730–1753, tokens FR_XN6_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3477 entradas/41.819.547 bytes, sha256
  `5b21ab6dc47f…`. Clips vizinhos declarados no
  manifesto-3ds.json.
- R36S 2.291.0: 24/24 `POSE_XN14_*` com PNG próprio em
  nuscas (NPOSE 1110→1134, TEX_MAX 1385→1409, BASE_B
  1039→1063, pose só-Nuscas ch=2/9, espelho Nuscas
  251→275), token trocado nos clips `_NUSCAS` de golpe,
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; especial/MAX com folhas/aura
grandes; `empurrao_prep` lê empurrão ativo com folhas;
`recuo_prep` palmas abertas; `ombro_prep` lê soco/dash;
voltas leem guarda; ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 273/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14.py`, FALHAS 0, inclui blend 273
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: tokens POSE_XN14
truncados, dono do bloco XN14 ch=1→2, pinos de
cache/preload/espelho Nuscas 275). Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Alex triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
