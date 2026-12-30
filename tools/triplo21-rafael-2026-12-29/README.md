# Triplo21 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf21_*` do Rafael Magrão, preparação e volta
de taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.510.0/code573: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (apanhar aéreo/tonto no andar_tras,
  tonto_volta/cair/andar_tras_prep na vitória, andar_tras_volta
  na esquiva, impacto_guarda_volta na entrada; ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Rafael **90→66/942**; Rafael **480→504 poses
  novas**; rafael 778→802 sprites; zips 112 partes/10.531
  (sem parte nova); fatorPoseRf21 1.1818f; preload só
  rafael; Sombra sem duplicar.
- 3DS 0.485.0: 24/24 em atlas novo `extra_rafael13`
  (rgba5551, frames 3698–3721, tokens FR_XR13_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5527 entradas/62.189.719 bytes,
  sha256 `c377334dcee9…`. Clips próprios (apanhar aéreo,
  cair, rolamento, esquiva, andar_tras_prep, impacto
  agachado, derrota) e vizinhos declarados onde o próprio/
  genérico esgotou (taunt/vitória_volta/andar_tras_volta/
  sair_guarda na entrada, impacto na guarda no apanhar),
  no manifesto-3ds.json.
- R36S 2.373.0: 24/24 `POSE_XRF21_*` com PNG próprio em
  rafael-nazario (NPOSE 3078→3102, TEX_MAX 3521→3545,
  BASE_B 3007→3031, pose só-Rafael ch=8/9), token trocado
  nos clips próprios/vizinhos declarados (apanhar aéreo/
  impacto/impacto agachado no apanhar_baixo, cair no tonto
  próprio, rolamento/sair_guarda/andar_tras no taunt
  próprio, esquiva na vitória própria, derrota_volta no
  assenta_tonto), canvas/âncora da pose-base. Corrigidos
  no caminho: andar_tras fora dos quadros pinados
  POSE_ANDAR/POSE_ANDAR3 (foram pro taunt próprio) e
  derrota_prep fora do último quadro pinado POSE_CAIR15_B
  (foi pro assenta_tonto), com base/canvas atualizados,
  que derrubavam o `make teste`.

## Ressalvas
Braços definidos em algumas; voltas leem guarda/cambaleio;
cair horizontal; rolamento sem bola; derrota ajoelhado;
canvas-base baixo no R36S em apanhar_aereo_prep/
impacto_guarda_volta/impacto agachado (170×204); ativas
em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 66/942; total dos 11: 629.

## Testes host (não é aparelho)
Frente (`testar_triplo21_rafael.py`, FALHAS 0, inclui blend
66 e total 629 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigidos no caminho:
andar_tras e derrota_prep fora dos quadros pinados).
Mobile sem Java/Gradle local; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo21-rafael-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo21 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
