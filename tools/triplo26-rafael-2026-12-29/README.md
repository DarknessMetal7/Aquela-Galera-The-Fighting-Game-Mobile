# Triplo26 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf26_*` do Rafael Magrão: prep/volta/fim de
pouso_agachado, andar_inicio, unico, entrada, taunt, vitória,
derrota, esquiva, rolamento, andar_tras, apanhar, agachar e
bloquear, 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo25, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magrão,
braços finos, topo descolorido, bigode fino + faixa no queixo,
piercing, faixa vermelha na cintura, cambaleando estilo Chin,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.560.0/code623: canvas 520, pés na base, 4 poses
  substituindo os **últimos slots blend `r2_b_*` sem `hit=`**
  (pouso_agachado_fim, andar_inicio_prep, unico_inicio e
  unico_giro nos clips próprios) + 20 referência repetida sem
  `hit=` nos clips próprios (ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Rafael **4→0/942
  derivados zerados**; **total dos 11: 4→0** (Darkness/Batuta
  648 poses novas cada, outros 9 com 624); Rafael **600→624
  poses novas**; rafael 898→922 sprites; zips 126
  partes/11.731 (sem parte nova); fatorPoseRf26 1.1818f;
  preload só rafael; Sombra sem duplicar.
- 3DS 0.535.0: 24/24 em atlas novo `extra_rafael18`
  (rgba5551, frames 4898–4921, tokens FR_XR18_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6777 entradas/73.899.164 bytes,
  sha256 `9228952c3907…`. Vizinhos declarados onde o clip
  próprio esgotou quadro livre sem hit:
  CLIP_RAFAEL_APANH_AGACH_TICK_Q (16),
  CLIP_RAFAEL_ESQUIVA_TICK_Q (6) e
  CLIP_RAFAEL_APANHAR_TICK_Q (2), no manifesto-3ds.json.
- R36S 2.423.0: 24/24 `POSE_XRF26_*` com PNG próprio em
  rafael-nazario (NPOSE 4278→4302, TEX_MAX 4841→4865,
  BASE_B 4207→4231, pose só-Rafael ch=8/9), token trocado
  nos vizinhos declarados CLIP_TONTO_RAFAEL (12),
  CLIP_TAUNT_RAFAEL (3) e CLIP_TAUNT genérico (9),
  canvas/âncora da pose-base (199–304×440, tonto 232–259×400/440).

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; voltas leem guarda; unico_giro chute alto lê
ativo; derrota_volta ajoelhado; rolamento sem bola;
bloquear_prep/volta semelhantes; ativas em slot sem `hit=`
(completam prep/volta, não o impacto). Blend restante
Rafael 0/942; **total dos 11: 0**. Corrigido no caminho:
pinos do R36S (TEX_MAX/NPOSE/conta/proprias/NCHAR) que a
adaptação do script não atualizou — 102 falhas no primeiro
`make teste`, corrigidos e retestados verdes.

## Testes host (não é aparelho)
Frente (`testar_triplo26_rafael.py`, FALHAS 0, inclui blend
0 e total 0 contados e cadeias dono/atlas/índice),
idempotência (aplicar/remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo26-rafael-2026-12-29/`.
Host não é aparelho.

Está em 82%, faltam 18% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Derivados zerados nos 11; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
