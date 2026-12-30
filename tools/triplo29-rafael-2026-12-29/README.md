# Triplo29 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf29_*` do Rafael Magrão: prep/volta de
soco, chute, especial, rasteira, super, empurrão, taunt,
vitória, derrota, bloquear, tonto e MAX, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo28, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo descolorido,
bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, cambaleando estilo Chin, proporção do Darkness. Folhas
geradas da referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.590.0/code653: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (clips próprios;
  rasteira/taunt nos vizinhos vitória e soco_prep movida pro
  vizinho derrota depois que o teste balanceado pegou slot com
  hit escondido atrás de `copy(`, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Derivados zerados;
  **total dos 11: 0**; Rafael **672→696 poses novas**;
  rafael 970→994 sprites; zips 135 partes/12.451 (sem parte
  nova); fatorPoseRf29 1.1818f; preload só rafael; Sombra sem
  duplicar.
- 3DS 0.565.0: 24/24 em atlas novo `extra_rafael21` (rgba5551,
  frames 5618–5641, tokens FR_XR21_00..23, dono 9), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7527 entradas/81.112.079 bytes, sha256 `381d13046245…`.
  Vizinhos declarados: CLIP_JHONATAN_CAIR_KO_TICK_Q (20) +
  CLIP_JHONATAN_APANH_AR_TICK_Q (4) — clips do Rafael esgotaram
  quadros livres; Jhonatan fora do jogável.
- R36S 2.453.0: 24/24 `POSE_XRF29_*` com PNG próprio em
  rafael-nazario (NPOSE 4998→5022, TEX_MAX 5633→5657,
  BASE_B 4927→4951, pose só-Rafael ch=8/9), token trocado no
  vizinho declarado CLIP_IDLE_ALEX (24) — armazenamento restrito
  ch=8/9, outro lutador cai no fallback BASE_B equivalente,
  ticks/caixas intactos. Canvas-base ~199–201×440.

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; voltas leem guarda; empurrão prep palmas abertas;
taunt palma aberta; derrota ajoelhado; tonto mãos na cabeça;
MAX aura de fogo nos pés/corpo; ativas em slot sem `hit=`
(completam prep/volta, não o impacto). Derivados zerados;
**total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo29_rafael.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` e R36S `make teste` headless (log em
`r36s-teste.log`; corrigidos no caminho pinos BASE_B/cadeias
dono/atlas/índice da adaptação e o slot com hit do soco_prep).
Mobile sem Java/Gradle local; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo29-rafael-2026-12-29/`.
Host não é aparelho.

Está em 85%, faltam 15% (8 de 11 no triplo29; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo29, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir tudo
em bloco só depois de fechar tudo.
