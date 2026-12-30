# Triplo29 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j29_*` do Jão Sequela: prep/volta de
soco, chute, especial, rasteira, super, empurrão, taunt,
vitória, derrota, bloquear, tonto e MAX, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo28, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.592.0/code655: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (clips
  próprios; rasteira no vizinho entrada e soco_prep/
  chute_volta movidas pro vizinho derrota depois que o teste
  balanceado pegou slot com hit escondido atrás de `copy(`,
  ver trocas-clips.json e corrigir_slots_hit.py),
  ticks/hitboxes/dano intactos. Derivados zerados;
  **total dos 11: 0**; Jão **648→672 poses novas**;
  joao 946→970 sprites; zips 135 partes/12.499 (sem parte
  nova); fatorPoseJ29 1.1818f; preload só joao; Sombra sem
  duplicar.
- 3DS 0.567.0: 24/24 em atlas novo `extra_jao21` (rgba5551,
  frames 5666–5689, tokens FR_XJ21_00..23, dono 7), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7577 entradas/81.577.266 bytes, sha256 `894acab343dc…`.
  Vizinhos declarados: CLIP_JHONATAN_APANHAR_TICK_Q (12) +
  CLIP_JHONATAN_APANH_AGACH_TICK_Q (12) — clips do Jão
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.455.0: 24/24 `POSE_XJ29_*` com PNG próprio em
  joao-sequela (NPOSE 5046→5070, TEX_MAX 5681→5705,
  BASE_B 4975→4999, pose só-Jão ch=6), token trocado no
  vizinho declarado CLIP_IDLE_ALEX (24) — armazenamento
  restrito ch=6, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos. Canvas-base ~199–201×440.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
rasteira_prep perna estendida lê ativa; empurrão_prep palmas
pra frente lê ativo; vitória_prep braço erguido lê ativa;
derrota_prep no ar; derrota_volta ajoelhado mãos no chão;
tonto mão na cabeça com estrelas; MAX aura azul grande;
ativas em slot sem `hit=` (completam prep/volta, não o
impacto). Derivados zerados; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo29_jao.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK e R36S `make teste` headless (log em
`r36s-teste.log`). Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo29-jao-2026-12-29/`. Host não é aparelho.

Está em 85%, faltam 15% (10 de 11 no triplo29; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo29, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
