# Triplo21 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl21_*` do Gil Kurtinho, preparação e volta
de taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.511.0/code574: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto na vitória/entrada, cair na
  entrada, esquiva na entrada, andar_tras na entrada/taunt,
  impacto na guarda no taunt/rolamento, sair_guarda_volta no
  rolamento; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Gil **66→42/942**; Gil **480→504 poses
  novas**; gil 778→802 sprites; zips 112 partes/10.555
  (sem parte nova); fatorPoseGl21 1.1818f; preload só gil;
  Sombra sem duplicar.
- 3DS 0.486.0: 24/24 em atlas novo `extra_gil13`
  (rgba5551, frames 3722–3745, tokens FR_XG13_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5552 entradas/62.394.582 bytes,
  sha256 `434f8f6328dd…`. Clips próprios (apanhar aéreo,
  cair, rolamento, esquiva, impacto agachado, derrota) e
  vizinhos declarados onde o próprio/genérico esgotou
  (taunt/vitória/andar_tras/sair_guarda na entrada, impacto
  na guarda no apanhar), no manifesto-3ds.json. Corrigidos
  no caminho: vitória genérica e dash_tras próprio esgotados
  foram pro vizinho entrada declarado.
- R36S 2.374.0: 24/24 `POSE_XGL21_*` com PNG próprio em
  gil-marvila (NPOSE 3102→3126, TEX_MAX 3545→3569,
  BASE_B 3031→3055, pose só-Gil ch=9), token trocado nos
  clips próprios/vizinhos declarados (cair no tonto próprio,
  rolamento/andar_tras no taunt próprio, esquiva na vitória
  própria, impacto_volta/impacto agachado/derrota_volta no
  taunt próprio porque apanhar_baixo/assenta_tonto esgotaram,
  derrota_prep no assenta_tonto), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair_volta
horizontal; rolamento sem bola; derrota ajoelhado;
canvas-base baixo no R36S em impacto_guarda_prep (170×204) e
apanhar_aereo (327×360); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 42/942;
total dos 11: 605.

## Testes host (não é aparelho)
Frente (`testar_triplo21_gil.py`, FALHAS 0, inclui blend 42
e total 605 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-gil-2026-12-29/`. Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Jão/PV triplo21 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
