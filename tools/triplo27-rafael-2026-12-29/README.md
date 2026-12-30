# Triplo27 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf27_*` do Rafael Magrão: prep/volta de
soco, chute, especial, rasteira, soco_baixo, forte, recuo,
super, empurrao_cd, soco_aereo, chute_aereo e frente,
4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo26, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magrão,
braços finos, topo descolorido, bigode fino + faixa no queixo,
piercing, faixa vermelha na cintura, cambaleando estilo Chin,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.568.0/code631: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios de cada golpe (ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Rafael **0/942
  derivados zerados**; **total dos 11: 0**; Rafael **624→648
  poses novas**; rafael 922→946 sprites; zips 128
  partes/11.923 (nova parte sprites-rafael-parte9);
  fatorPoseRf27 1.1818f; preload só rafael; Sombra sem duplicar.
- 3DS 0.543.0: 24/24 em atlas novo `extra_rafael19`
  (rgba5551, frames 5090–5113, tokens FR_XR19_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6977 entradas/75.757.945 bytes,
  sha256 `385e4a00ea33…`. Vizinhos declarados onde os clips
  de golpe próprios esgotaram quadro livre sem hit:
  CLIP_RAFAEL_CORRER_TICK_Q (8), CLIP_RAFAEL_CAIR_TICK_Q (6),
  CLIP_RAFAEL_LEVANTAR_TICK_Q (3),
  CLIP_RAFAEL_ROLAMENTO_TICK_Q (2),
  CLIP_RAFAEL_APANH_AR_TICK_Q (2),
  CLIP_RAFAEL_ESQUIVA_TICK_Q (1), CLIP_RAFAEL_APANHAR_TICK_Q (1)
  e CLIP_JHONATAN_CAIR_KO_TICK_Q (1), no manifesto-3ds.json.
- R36S 2.431.0: 24/24 `POSE_XRF27_*` com PNG próprio em
  rafael-nazario (NPOSE 4470→4494, TEX_MAX 5057→5081,
  BASE_B 4399→4423, pose só-Rafael ch=8/9), token trocado
  nos vizinhos declarados CLIP_TONTO_JHONATAN (12) e
  CLIP_TAUNT_JHONATAN (12) — taunt/vitória/tonto do Rafael e
  clips genéricos esgotaram quadros livres; Jhonatan fora do
  jogável —, canvas/âncora da pose-base (232–304×400/440).

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; voltas leem guarda; aéreos no ar;
empurrao_cd_prep palmas abertas; chute_prep joelho alto lê
ativo; ativas em slot sem `hit=` (completam prep/volta, não
o impacto). Blend Rafael 0/942; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo27_rafael.py`, FALHAS 0, inclui blend
0 e total 0 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-rafael-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo27, um por vez; vereditos dele, voz
gravada, foto do Jhonatan, aparelho real e zerar conferindo;
subir tudo em bloco só depois de fechar tudo.
