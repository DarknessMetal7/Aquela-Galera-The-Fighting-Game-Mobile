# Triplo26 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n26_*` do Nuscas: início/prep/recupera/fim/volta
de giros (troca/muda de lado), rasteira, rolamento, entrada,
taunt, MAX, andar, correr, pular, apanhar, esquiva, soco
giratório, chute rodado, giro avançando e vitória, 4 folhas
chroma magenta 1600×800 3×2 da opção D + contato triplo25,
conferidas uma a uma, **nenhuma descartada**, sem aprovação do
Guigo ainda. Cabelo cacheado escuro, barba cheia, camiseta
verde-oliva, cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.558.0/code621: canvas 520, pés na base, 9 poses
  substituindo os **últimos slots blend `u_b_*` sem `hit=`**
  (giros 7, rasteira 1, rolamento 1) + 15 referência repetida
  sem `hit=` onde o blend esgotou (soco_giratorio_prep no
  vizinho ENTRADA declarado; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **9→0/942
  derivados zerados**; total dos 11 **14→5** (restam Alex 1,
  Rafael 4); Nuscas **600→624 poses novas**; nuscas 1110→1134
  sprites; zips 126 partes/11.683 (sem parte nova);
  fatorPoseN26 1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.533.0: 24/24 em atlas novo `extra_nuscas18`
  (rgba5551, frames 4850–4873, tokens FR_XN18_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6727 entradas/73.507.452 bytes, sha256
  `a40dc95fa200…`. Giros (8) no vizinho cair_chao próprio
  porque o clip de giro esgotou quadros livres; demais nos
  clips próprios (ver manifesto-3ds.json).
- R36S 2.421.0: 24/24 `POSE_XN26_*` com PNG próprio em
  nuscas (NPOSE 4230→4254, TEX_MAX 4769→4817, espelho Nuscas 539→563, BASE_B
  4159→4183, pose só-Nuscas ch=2/9), token trocado nos clips
  próprios (ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: token final do PV25 no
  enum tinha virado POSE_XJ25 duplicado na troca; restaurado
  POSE_XPV25_VIRAR_CORRIDA_MEIO.

## Ressalvas
Braços definidos em algumas; taunt_prep apontando dedo;
taunt_volta palma aberta; pular_prep no ar; voltas leem
guarda; giros semelhantes entre si; canvas-base baixo no R36S
em rasteira_recupera (170×204), rolamento_saida (240×260) e
pular_prep (207×307), estreito em várias (199–255×440);
ativas em slot sem `hit=` (completam início/prep/recupera,
não o impacto). Blend restante Nuscas 0/942; total dos 11: 5.

## Testes host (não é aparelho)
Frente (`testar_triplo26.py`, FALHAS 0, inclui blend 0 e
total 5 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless OK (pinos de espelho/TEX_MAX corrigidos no caminho:
espelho Nuscas 563, pior par 4254+563=4817). Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo26-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 82%, faltam 18% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Alex (1 derivado) e Rafael (4) no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
