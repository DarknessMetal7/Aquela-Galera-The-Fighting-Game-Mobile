# Triplo28 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j28_*` do Jão Sequela: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo27, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.581.0/code644: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios (ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; Jão
  **624→648 poses novas**; joao 922→946 sprites; zips 133
  partes/12.235 (sem parte nova, parte9); fatorPoseJ28
  1.1818f; preload só joao; Sombra sem duplicar.
- 3DS 0.556.0: 24/24 em atlas novo `extra_jao20` (rgba5551,
  frames 5402–5425, tokens FR_XJ20_00..23, dono 7), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7302 entradas/78.891.947 bytes, sha256 `59caa325718e…`.
  Vizinhos declarados: clips temáticos do Jhonatan
  (ANDAR 4, CORRER 4 — ANDAR só tinha 4 livres, andar foi no
  CORRER —, ESQUIVA 6, DASH_TRAS 2, ROLAMENTO 2,
  APANH_AGACH 2, APANHAR 2, CAIR_KO 2) — clips do Jão
  esgotaram quadros livres; Jhonatan fora do jogável.
  Corrigido no caminho: a rodada do Gil tinha derrubado o
  segmento `extraSombra21` (frames 5330–5353) das cadeias
  atlas/índice do 3DS; restaurado aqui.
- R36S 2.444.0: 24/24 `POSE_XJ28_*` com PNG próprio em
  joao-sequela (NPOSE 4782→4806, TEX_MAX 5393→5417,
  BASE_B 4711→4735, pose só-Jão ch=6), token trocado no
  vizinho declarado CLIP_IDLE_PIU (24; CLIP_IDLE_MUSHI só
  tinha 23 livres) — clips do Jão esgotaram quadros livres;
  outro lutador cai no fallback BASE_B equivalente,
  ticks/caixas intactos.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola (prep ajoelhado mãos no chão); cair_prep diagonal;
apanhar_prep com camiseta aberta/peito à mostra;
correr_prep no ar; ativas em slot sem `hit=` (completam
prep/volta, não o impacto). Derivados zerados; **total dos
11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo28_jao.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **TESTE
HEADLESS OK** (log em `r36s-teste.log`). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo28-jao-2026-12-29/`. Host não é aparelho.

Está em 84%, faltam 16% (10 de 11 no triplo28; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo28, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
