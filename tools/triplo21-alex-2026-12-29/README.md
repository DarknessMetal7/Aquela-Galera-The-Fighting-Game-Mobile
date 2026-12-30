# Triplo21 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a21_*` do Alex, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo20, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.506.0/code569: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (taunt/vitória volta no ENTRADA,
  impacto agachado no IMPACTO_GUARDA; ver trocas-clips.json),
  ticks/hitboxes/dano intactos.
  Blend Alex **121→97/942**; Alex **480→504 poses
  novas**; alex 996→1020 sprites; zips 112 partes/10.435
  (nova parte12); fatorPoseA21 1.1818f; preload só
  alex; Sombra sem duplicar.
- 3DS 0.481.0: 24/24 em atlas novo `extra_alex14`
  (rgba5551, frames 3602–3625, tokens FR_XA14_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5427 entradas/61.214.968 bytes, sha256
  `94476095c5c7…`. Clips próprios do Alex (taunt/vitória/
  apanhar aéreo/tonto/queda/rolamento/esquiva/recuo/
  bloquear/bloquear agachado/cair KO/idle; ver
  manifesto-3ds.json).
- R36S 2.369.0: 24/24 `POSE_XA21_*` com PNG próprio em
  alex (NPOSE 2982→3006, TEX_MAX 3425→3449, BASE_B
  2911→2935, pose só-Alex ch=5/9, espelho Alex
  419→443), token trocado nos clips próprios (andar_tras
  no CLIP_ANDAR_ALEX, impacto guarda na GUARDA_SEG_PE,
  impacto agachado na GUARDA_SEG_BAIXA, sair guarda na
  GUARDA_SAIDA; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: pino conta[1] do
  espelho Alex 419→443 no teste intro/telas (1 falha).

## Ressalvas
Braços definidos em algumas; sorriso largo; tonto mãos na
cabeça; cair diagonal; rolamento sem bola, volta
engatinhando; voltas leem guarda; derrota ajoelhado sem
cair deitado; canvas-base baixo no R36S em impacto_guarda_prep/
sair_guarda_prep (171×244), impacto agachado (170×204),
cair_volta (181×171), derrota (281×78) e cair_prep
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Alex
97/942; total dos 11: 677.

## Testes host (não é aparelho)
Frente (`testar_triplo21.py`, FALHAS 0, inclui blend 97 e
total 677 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-alex-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Piu triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
