# Triplo27 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a27_*` do Alex, prep/volta de
avanco_baixo_forte, chute_baixo, vitoria, derrota, bloquear,
agachar, apanhar, esquiva, soco_baixo, tonto, rolamento e
cair, 4 folhas chroma magenta 1600×800 3×2 da opção D +
contato triplo26, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Careca, bandana
azul royal, camiseta preta, cargo azul royal, munhequeiras
pretas, não musculoso. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.564.0/code627: canvas 520, pés na base, cada
  pose substituindo referência repetida sem `hit=` do clip
  próprio (derivados já zerados), ticks/hitboxes/dano
  intactos. Blend Alex **0/942 derivados zerados**; total
  dos 11 **0**; Alex **624→648 poses novas**; alex
  1140→1164 sprites; zips 126 partes/11.827 (sem parte
  nova); fatorPoseA27 1.1818f; preload só alex; Sombra sem
  duplicar.
- 3DS 0.539.0: 24/24 em atlas novo `extra_alex20`
  (rgba5551, frames 4994–5017, tokens FR_XA20_00..23, dono
  5), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6877 entradas/74.812.265 bytes,
  sha256 `de262f47d6ae…`. Vizinhos declarados onde o clip
  próprio esgotou: avanco_baixo_forte no DASH_FRENTE
  (AVANCO esgotado), chute_baixo e soco_baixo no IDLE
  (CHUTE/SOCO esgotados), bloquear no APANHAR (BLOQUEAR
  esgotado); demais nos clips próprios (ver
  manifesto-3ds.json).
- R36S 2.427.0: 24/24 `POSE_XA27_*` com PNG próprio em
  alex (NPOSE 4374→4398, TEX_MAX 4961→4985, BASE_B
  4303→4327, pose só-Alex ch=5/9, espelho Alex 563→587),
  token trocado nos clips próprios declarados
  (avanco_baixo_forte no CHUTE_BAIXO, sem clip próprio no
  R36S), canvas/âncora da pose-base. Corrigido no caminho:
  pino do preload conta[0] 4374→4398 que derrubou o
  primeiro `make teste`.

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; chute_baixo_prep no ar (joelho alto);
apanhar_prep veio sem camiseta/musculoso na folha e a
camiseta preta foi repintada localmente; derrota_volta
ajoelhado; tonto mãos na cabeça; rolamento sem bola;
cair diagonal; canvas-base baixo/estreito no R36S em
várias (170×204, 171×244, 240×260, 281×78, 320×300,
204–327×360/440); ativas em slot sem `hit=` (completam
prep/volta, não o impacto). Blend Alex 0/942; total dos
11: 0.

## Testes host (não é aparelho)
Frente (`testar_triplo27.py`, FALHAS 0, inclui blend total
0 contado, sem hit balanceado e cadeias dono/atlas/índice),
idempotência (aplicar/remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-alex-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Piu triplo27 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
