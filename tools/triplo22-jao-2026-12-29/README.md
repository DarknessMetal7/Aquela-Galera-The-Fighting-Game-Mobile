# Triplo22 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j22_*` do Jão Sequela, preparação e volta
de virar_defesa, cair, levantar, tonto, virar_agachado,
pouso, pouso_corrida, pouso_andar, pouso_agachado,
entrar_guarda, sair_guarda_passo e
entrar_guarda_agachado, 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo21,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.523.0/code586: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (13 blend + 11 referência repetida sem
  `hit=` onde o blend do clip próprio esgotou:
  virar_agachado prep/volta, pouso prep/volta,
  pouso_corrida_volta, pouso_andar prep/volta,
  entrar_guarda prep/volta, sair_guarda_passo prep/volta;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Jão **34→21/942**; Jão **504→528 poses novas**;
  joao 802→826 sprites; zips 116 partes/10.843 (nova
  parte8); fatorPoseJ22 1.1818f; preload só joao; Sombra
  sem duplicar.
- 3DS 0.498.0: 24/24 em atlas novo `extra_jao15`
  (rgba5551, frames 4010–4033, tokens FR_XJ15_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5852 entradas/65.204.213 bytes,
  sha256 `8fb38a392cc3…`. Clips próprios (cair, levantar,
  tonto no cair próprio, virar/entrar agachado, pouso no
  cair_chao próprio, pouso agachado no apanhar agachado
  próprio, sair passo na esquiva própria) e vizinhos
  declarados onde o próprio/genérico esgotou
  (virar_defesa/entrar_guarda no cair_ko genérico),
  no manifesto-3ds.json.
- R36S 2.386.0: 24/24 `POSE_XJ22_*` com PNG próprio em
  joao-sequela (NPOSE 3390→3414, TEX_MAX 3857→3881,
  BASE_B 3319→3343, pose só-Jão ch=6), token trocado nos
  clips próprios/vizinhos declarados (virar_defesa/
  levantar/pouso/entrar_guarda/sair passo/entrar agachado
  na vitória própria — taunt próprio esgotou no caminho —,
  cair/tonto no tonto próprio, virar_agachado/pouso
  agachado no taunt próprio — chute_baixo esgotou —,
  pouso corrida/andar no chute vizinho),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
joelhado; tonto mão na cabeça; pouso_corrida no ar;
entrar_guarda_agachado_prep curvado; canvas-base baixo no
R36S em cair/tonto (257–259×400) e pouso_andar_volta
(303×383); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 21/942;
total dos 11: 385.

## Testes host (não é aparelho)
Frente (`testar_triplo22_jao.py`, FALHAS 0, inclui blend
21 e total 385 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigidos no caminho:
chute_baixo esgotado no R36S foi pro taunt próprio em
virar_agachado, taunt próprio esgotado foi pra vitória
própria em sair passo/entrar agachado). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo22-jao-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
PV triplo22 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
