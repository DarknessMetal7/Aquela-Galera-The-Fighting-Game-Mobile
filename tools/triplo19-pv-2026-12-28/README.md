# Triplo19 PV — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `pv19_*` do PV Pvoi, preparação e volta
de tonto, impacto de guarda, impacto de guarda agachado,
cair, sumiço, vitória, recuo, apanhar aéreo, andar para
trás, pouso para andar, rolamento e esquiva, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo18, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Magro não musculoso, braços finos, degradê, bigode fino,
cavanhaque curto, tatuagens, corrente dourada, camiseta
bege, calça verde escura, botas pretas. Folhas geradas da
direção aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido nesta rodada.
**Rodada triplo19 fechada nos 11.**

## Aplicação
- Mobile 0.491.0/code554: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto no apanhar/cair, cair_volta no
  andar_tras, sumiço no virar_defesa, recuo no andar_tras;
  ver trocas-clips.json), ticks/hitboxes/dano intactos. Blend PV
  **102→78/942**; PV **432→456 poses novas**; pv 730→754
  sprites; zips 109 partes/10.075 (sem parte nova);
  fatorPosePv19 1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.466.0: 24/24 em atlas novo `extra_pv11`
  (rgba5551, frames 3242–3265, tokens FR_XPV11_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5052 entradas/57.495.511 bytes,
  sha256 `0a95de65c83b…`. Clips próprios (impacto agachado,
  cair/cair_chao, recuo no correr, apanhar aéreo, rolamento,
  esquiva, andar), genéricos DARK declarados (tonto, impacto
  guarda prep, sumiço, vitória) e vizinhos próprios declarados
  (impacto guarda volta/pouso volta no apanhar porque bloquear
  genérico/próprio esgotaram, andar_tras volta/pouso prep no
  correr porque virar_andar/virar_correr genéricos e andar
  próprio esgotaram), no manifesto-3ds.json.
- R36S 2.354.0: 24/24 `POSE_XPV19_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 2622→2646, TEX_MAX 3017→3041,
  BASE_B 2551→2575, pose só-PV ch=10), token trocado nos
  clips próprios (tonto, vitória, recuo no taunt próprio) e
  vizinhos declarados (impacto/pouso na guarda_seg_pe,
  impacto agachado na guarda_seg_baixa, cair/apanhar_aereo
  no tonto próprio, sumiço/rolamento/esquiva no agachado,
  andar_tras prep na entrada e volta no taunt próprio porque
  entrada esgotou), canvas/âncora da pose-base. Pinos
  NCHAR*NPOSE 28842→29106 e ultima 2621→2645 corrigidos no
  caminho; tHit mantido em 20.

## Blend total da rodada nos 11
Darkness 129, Batuta 108, Nuscas 153, Alex 145, Piu 90,
Mushi 0, Sombra 0, Rafael 114, Gil 90, Jão 82, PV 78.
**Total restante: 989 slots derivados** (triplo19 tirou 233;
triplo18 fechou em 1.222; Mushi e Sombra já zerados).
Poses novas: Darkness/Batuta 504 cada; outros 9, 456 cada.

## Ressalvas
Braços definidos em algumas; tonto mãos na cabeça; vitória
punho alto; cair diagonal/horizontal; sumiço de costas;
voltas leem guarda; rolamento sem bola; pouso_prep lê
agachar; esquiva lê dash/agachar; canvas-base baixo no R36S
em impacto guarda/pouso (171×244), impacto agachado volta/
sumiço volta (170×204) e cair (259×400/257×400); ativas em
slot sem `hit=` (completam preparação/volta, não o impacto).
Blend restante 78/942.

## Testes host (não é aparelho)
Frente (`testar_triplo19_pv.py`, FALHAS 0, inclui blend
78 e total 989 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo19-pv-2026-12-28/`. Host não é
aparelho.

Está em 75%, faltam 25% (recálculo é da conversa
principal). Nada subido ainda, sem CI; subida em bloco
depois de fechar tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
