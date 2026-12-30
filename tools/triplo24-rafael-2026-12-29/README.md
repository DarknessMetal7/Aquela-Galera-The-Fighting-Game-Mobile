# Triplo24 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf24_*` do Rafael Magrão, preparação e volta
de soco_cambaleio, chute_cambaleio, especial_cambaleio,
rasteira_cambaleio, entrada, taunt, max, andar, correr,
pular, apanhar e esquiva, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo23, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.543.0/code606: canvas 520, pés na base, cada pose
  substituindo slot sem `hit=` do clip próprio (6 slots blend
  `r2_b_*` + 18 referência repetida onde o blend do clip
  esgotou; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Rafael **33→27/942**; Rafael **552→576
  poses novas**; rafael 850→874 sprites; zips 122
  partes/11.323 (sem parte nova); fatorPoseRf24 1.1818f;
  preload só rafael; Sombra sem duplicar.
- 3DS 0.518.0: 24/24 em atlas novo `extra_rafael16`
  (rgba5551, frames 4490–4513, tokens FR_XR16_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6352 entradas/70.049.012 bytes,
  sha256 `af6cd7c20287…`. Vizinhos declarados
  CLIP_RAFAEL_CAIR_KO_TICK_Q (14) e
  CLIP_RAFAEL_CAIR_CHAO_TICK_Q (10, cair_ko esgotou quadros
  livres) onde clip próprio/genérico esgotou, no
  manifesto-3ds.json.
- R36S 2.406.0: 24/24 `POSE_XRF24_*` com PNG próprio em
  rafael-nazario (NPOSE 3870→3894, TEX_MAX 4385→4409,
  BASE_B 3799→3823, pose só-Rafael ch=8/9), token trocado
  no vizinho declarado CLIP_VITORIA_RAFAEL (clips próprios
  esgotados no padrão anterior), canvas/âncora da pose-base
  (199–287×440).

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; taunt apontando dedo; max com aura pequena nos
pés; voltas leem guarda/cambaleio; canvas-base estreito no
R36S em várias (199–204×440); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
27/942; total dos 11: 143.

## Testes host (não é aparelho)
Frente (`testar_triplo24_rafael.py`, FALHAS 0, inclui blend
27 e total 143 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-rafael-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo24 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
