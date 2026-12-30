# Triplo27 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j27_*` do Jão Sequela: prep/volta de
soco, chute, especial, rasteira, soco_baixo, forte, recuo,
super, empurrao_cd, soco_aereo, chute_aereo e frente,
4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo25, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Rosto
magro/alongado, barba curta rala + cavanhaque, brinco, gorro
xadrez preto/branco, camiseta branca geek, jeans azul, magro
braços finos, proporção igual aos demais. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.570.0/code633: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios de cada golpe (ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Jão **0/942
  derivados zerados**; **total dos 11: 0**; Jão **600→624
  poses novas**; joao 898→922 sprites; zips 129
  partes/11.971 (nova parte9, j27 nela);
  fatorPoseJ27 1.1818f; preload só joao; Sombra sem duplicar.
- 3DS 0.545.0: 24/24 em atlas novo `extra_jao19`
  (rgba5551, frames 5138–5161, tokens FR_XJ19_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 7027 entradas/76.201.398 bytes,
  sha256 `236d5e1a2232…`. Vizinhos declarados onde os clips
  de golpe próprios esgotaram quadro livre sem hit:
  CLIP_JAO_APANH_AGACH_TICK_Q (14),
  CLIP_JAO_ESQUIVA_TICK_Q (4), CLIP_JAO_ROLAMENTO_TICK_Q (1)
  e CLIP_JAO_CAIR_TICK_Q (5), no manifesto-3ds.json
  (esquiva/rolamento/cair esgotaram no caminho).
- R36S 2.433.0: 24/24 `POSE_XJ27_*` com PNG próprio em
  joao-sequela (NPOSE 4518→4542, TEX_MAX 5105→5129,
  BASE_B 4447→4471, pose só-Jão ch=6), token trocado
  nos vizinhos declarados CLIP_TONTO_JHONATAN (12) e
  CLIP_TAUNT_JHONATAN (12) — tonto/taunt do Jão esgotaram
  quadros livres; Jhonatan fora do jogável —,
  canvas/âncora da pose-base (199–304×400/440).
  Corrigidos no caminho: BASE_B da troca e token
  POSE_XJ27 sem a primeira letra (renomeado + script).

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
super_prep com aura azul grande; empurrao_cd_prep palmas pra
frente lê ativo; chute_aereo_volta lê ativo; aéreos no ar;
ativas em slot sem `hit=` (completam prep/volta, não
o impacto). Blend Jão 0/942; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo27_jao.py`, FALHAS 0, inclui blend
0 e total 0 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-jao-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo27, um por vez; vereditos dele, voz
gravada, foto do Jhonatan, aparelho real e zerar conferindo;
subir tudo em bloco só depois de fechar tudo.
