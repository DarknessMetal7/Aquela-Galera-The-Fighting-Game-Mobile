# Triplo21 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j21_*` do Jão Sequela, preparação e volta
de taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.512.0/code575: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto na esquiva/entrada, cair na
  entrada, esquiva na entrada, andar_tras na entrada/taunt,
  impacto na guarda no taunt/rolamento, sair_guarda_volta no
  rolamento; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Jão **58→34/942**; Jão **480→504 poses
  novas**; joao 778→802 sprites; zips 112 partes/10.579
  (sem parte nova); fatorPoseJ21 1.1818f; preload só joao;
  Sombra sem duplicar.
- 3DS 0.487.0: 24/24 em atlas novo `extra_jao14`
  (rgba5551, frames 3746–3769, tokens FR_XJ14_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5577 entradas/62.609.745 bytes,
  sha256 `63e89e753b8d…`. Clips próprios (cair, rolamento,
  esquiva, impacto agachado, derrota) e vizinhos declarados
  onde o próprio/genérico esgotou (taunt/vitória/apanhar
  aéreo/andar_tras/sair_guarda na entrada, impacto na guarda
  no apanhar), no manifesto-3ds.json. Corrigido no caminho:
  apanhar aéreo próprio e genérico esgotados foram pro
  vizinho entrada declarado.
- R36S 2.375.0: 24/24 `POSE_XJ21_*` com PNG próprio em
  joao-sequela (NPOSE 3126→3150, TEX_MAX 3569→3593,
  BASE_B 3055→3079, pose só-Jão ch=6), token trocado nos
  clips próprios/vizinhos declarados (cair no tonto próprio,
  rolamento/andar_tras no taunt próprio, esquiva na vitória
  própria, apanhar aéreo/impacto/impacto agachado/derrota no
  taunt próprio porque apanhar_baixo/assenta_tonto
  esgotaram), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair_volta
horizontal; rolamento sem bola; derrota ajoelhado; esquiva
agachada; canvas-base baixo no R36S em tonto/cair_prep
(257–259×400); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 34/942;
total dos 11: 581.

## Testes host (não é aparelho)
Frente (`testar_triplo21_jao.py`, FALHAS 0, inclui blend 34
e total 581 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-jao-2026-12-29/`. Host não é
aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
PV triplo21 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
