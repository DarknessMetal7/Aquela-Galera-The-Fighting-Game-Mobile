# Triplo24 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j24_*` do Jão Sequela, preparação e volta
de soco, chute, especial, rasteira, entrada, taunt, max,
andar, correr, pular, apanhar e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo23, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Rosto
magro/alongado, barba curta rala + cavanhaque, brinco,
gorro xadrez preto/branco, camiseta branca geek, jeans
azul, magro braços finos, proporção igual aos demais.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**. Subida em bloco só
depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.545.0/code608: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio
  (2 slots blend `j2_b_*` + 22 referência repetida onde o
  blend do clip esgotou; ver trocas-clips.json — o
  `slot_antigo` foi reconstruído do clip porque um assert
  do Gradle interrompeu o remapear depois de escrever o
  KT), ticks/hitboxes/dano intactos. Blend Jão
  **13→11/942**; Jão **552→576 poses novas**; joao
  850→874 sprites; zips 122 partes/11.371 (sem parte
  nova); fatorPoseJ24 1.1818f; preload só jao; Sombra
  sem duplicar.
- 3DS 0.520.0: 24/24 em atlas novo `extra_jao17`
  (rgba5551, frames 4538–4561, tokens FR_XJ17_00..23,
  dono 7), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6402 entradas/70.507.605
  bytes, sha256 `2ac828b890b9…`. Vizinhos declarados
  CLIP_JAO_CAIR_KO_TICK_Q (9) e CLIP_JAO_CAIR_CHAO_TICK_Q
  (15, cair_ko esgotou quadros livres) onde clip
  próprio/genérico esgotou, no manifesto-3ds.json.
- R36S 2.408.0: 24/24 `POSE_XJ24_*` com PNG próprio em
  joao-sequela (NPOSE 3918→3942, TEX_MAX 4433→4457,
  BASE_B 3847→3871, pose só-Jão ch=6), token trocado no
  vizinho declarado CLIP_VITORIA_JAO (clips próprios
  esgotados no padrão anterior), canvas/âncora da
  pose-base (199–287×440). Corrigidos no caminho: token
  gerado sem a primeira letra (POSE_XJ24_OCO_* →
  SOCO_*) e enum que duplicou POSE_XRF24_ESQUIVA_VOLTA
  no lugar do POSE_XGL24 (derrubou o `make teste` antes
  da correção).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; soco
prep lê ativo; chute volta joelho alto; especial com
aura roxa nas mãos; max com aura grande; taunt prep
cabeça pra trás; apanhar prep diagonal; esquiva prep
agachada; canvas-base estreito no R36S em várias
(199–204×440); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 11/942;
total dos 11: 138.

## Testes host (não é aparelho)
Frente (`testar_triplo24_jao.py`, FALHAS 0, inclui blend
11 e total 138 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo24-jao-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa
principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo24 no mesmo método; vereditos dele, voz
gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com
conferência verde.
