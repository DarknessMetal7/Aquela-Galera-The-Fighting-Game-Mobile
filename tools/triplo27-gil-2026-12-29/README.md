# Triplo27 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl27_*` do Gil Kurtinho: prep/volta de
soco, chute, especial, rasteira, soco_baixo, forte, recuo,
super, empurrao_cd, soco_aereo, chute_aereo e frente,
4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo25, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Cabelão
castanho ondulado, bigode/cavanhaque/barba curta, tatuagens,
camiseta cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.569.0/code632: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios de cada golpe (ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Gil **0/942
  derivados zerados**; **total dos 11: 0**; Gil **600→624
  poses novas**; gil 898→922 sprites; zips 128
  partes/11.947 (sem parte nova, gl27 na parte8);
  fatorPoseGl27 1.1818f; preload só gil; Sombra sem duplicar.
  Folha3 escalada por empurrao_cd_volta (a aura do super
  inflava a referência).
- 3DS 0.544.0: 24/24 em atlas novo `extra_gil18`
  (rgba5551, frames 5114–5137, tokens FR_XG18_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 7002 entradas/75.965.918 bytes,
  sha256 `3260d20a520c…`. Vizinhos declarados onde os clips
  de golpe próprios esgotaram quadro livre sem hit:
  CLIP_GIL_APANH_AGACH_TICK_Q (12),
  CLIP_GIL_ESQUIVA_TICK_Q (6) e CLIP_GIL_CAIR_TICK_Q (6),
  no manifesto-3ds.json.
- R36S 2.432.0: 24/24 `POSE_XGL27_*` com PNG próprio em
  gil-marvila (NPOSE 4494→4518, TEX_MAX 5081→5105,
  BASE_B 4423→4447, pose só-Gil ch=9), token trocado
  nos vizinhos declarados CLIP_TONTO_JHONATAN (12) e
  CLIP_TAUNT_JHONATAN (12) — tonto/taunt do Gil esgotaram
  quadros livres; Jhonatan fora do jogável —,
  canvas/âncora da pose-base (232–304×400/440).
  Corrigidos no caminho: TEX_MAX que não tinha atualizado
  e token final do enum trocado pelo do Sombra.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
especial/super com aura roxa grande; recuo_prep cabeça pra
trás; aéreos no ar leem ativo; empurrao_cd_volta lê andar;
ativas em slot sem `hit=` (completam prep/volta, não
o impacto). Blend Gil 0/942; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo27_gil.py`, FALHAS 0, inclui blend
0 e total 0 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-gil-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo27, um por vez; vereditos dele, voz
gravada, foto do Jhonatan, aparelho real e zerar conferindo;
subir tudo em bloco só depois de fechar tudo.
