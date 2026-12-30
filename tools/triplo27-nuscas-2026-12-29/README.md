# Triplo27 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n27_*` do Nuscas, prep/volta de samambaia,
chute_rodado_forte, vitoria, derrota, bloquear, agachar,
apanhar, esquiva, soco_baixo, tonto, rolamento e cair,
4 folhas chroma magenta 1600×800 3×2 da opção D + contato
triplo26, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelo cacheado escuro, barba
cheia, camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.563.0/code626: canvas 520, pés na base, cada
  pose substituindo referência repetida sem `hit=` do clip
  próprio (derivados já zerados), ticks/hitboxes/dano
  intactos. Blend Nuscas **0/942 derivados zerados**; total
  dos 11 **0**; Nuscas **624→648 poses novas**; nuscas
  1134→1158 sprites; zips 126 partes/11.803 (sem parte
  nova); fatorPoseN27 1.1818f; preload só nuscas; Sombra
  sem duplicar.
- 3DS 0.538.0: 24/24 em atlas novo `extra_nuscas19`
  (rgba5551, frames 4970–4993, tokens FR_XN19_00..23, dono
  2), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6852 entradas/74.623.640 bytes,
  sha256 `c34d2fc3d89b…`. Clips próprios; bloquear no
  vizinho CLIP_NUSCAS_APANHAR_TICK_Q declarado (bloquear
  próprio esgotado; ver manifesto-3ds.json).
- R36S 2.426.0: 24/24 `POSE_XN27_*` com PNG próprio em
  nuscas (NPOSE 4350→4374, TEX_MAX 4913→4961, BASE_B
  4279→4303, pose só-Nuscas ch=2/9, espelho Nuscas
  563→587), token trocado nos clips próprios declarados,
  canvas/âncora da pose-base. Corrigidos no caminho: loop
  de cache mantido em 3966 (espelho cresceu junto) e pino
  do preload Alex mantido em 563.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
vitoria_prep braço erguido; derrota_volta ajoelhado;
tonto_prep mãos na cabeça com estrelas; rolamento sem bola;
cair diagonal/horizontal; canvas-base baixo/estreito no
R36S em várias (170×204, 171×244, 240×260, 281×78,
320×300, 199–376×440); ativas em slot sem `hit=` (completam
prep/volta, não o impacto). Blend Nuscas 0/942; total dos
11: 0.

## Testes host (não é aparelho)
Frente (`testar_triplo27.py`, FALHAS 0, inclui blend total
0 contado, sem hit balanceado e cadeias dono/atlas/índice),
idempotência (aplicar/remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Alex triplo27 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
