# Triplo21 Sombra — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `so21_*` do Sombra, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
verde 1600×800 3×2 da opção D olhos vermelhos + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Capuz roxo rasgado, rosto vazio,
olhos vermelhos, garras abertas, proporção do Darkness,
nada escrito do que copiou. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.509.0/code572: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência repetida
  sem `hit=` nos clips próprios/vizinhos declarados (taunt e
  apanhar_aereo no VIRAR_DEFESA/SAIR_GUARDA_PASSO porque os
  clips próprios esgotaram referência repetida; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Sombra **0/672**; Sombra **480→504 poses novas**; sombra
  958→982 sprites; zips 112 partes/10.507 (sem parte nova);
  fatorPoseSo21 1.1818f; preload só sombra; cópia de estilos
  sem duplicar.
- 3DS 0.484.0: 24/24 em atlas novo `extra_sombra15`
  (rgba5551, frames 3674–3697, tokens FR_XS15_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5502 entradas/61.962.317 bytes, sha256
  `dec07a9bf584…`. Clips genéricos DARK esgotaram slot livre
  em taunt/esquiva/andar_tras/impacto/sair_guarda: vizinhos
  declarados no manifesto-3ds.json (entrada e apanhar).
- R36S 2.372.0: 24/24 `POSE_XSO21_*` com PNG próprio em
  sombra (NPOSE 3054→3078, TEX_MAX 3497→3521, BASE_B
  2983→3007, pose só-Sombra ch=11), token trocado nos clips
  próprios/vizinhos declarados (apanhar_aereo/impacto no
  APANHAR_BAIXO, cair/rolamento/derrota_volta no
  ASSENTA_TONTO, esquiva no CORRER, sair_guarda no TAUNT;
  ver manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigidos no caminho: andar_tras_prep fora do quadro
  pinado POSE_ANDAR3 (foi pro quadro 31 do ANDAR) e
  derrota_volta fora do último quadro pinado POSE_CAIR15_B
  (foi pro ASSENTA_TONTO), que derrubavam o `make teste`.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
diagonal; rolamento sem bola, prep engatinhando; derrota
ajoelhado sem cair deitado; canvas-base baixo no R36S em
apanhar_aereo_prep/impacto_guarda/impacto agachado
(170×204), esquiva (258×360), derrota (320×300) e
andar_tras (234×422); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 0/672;
total dos 11: 653.

## Testes host (não é aparelho)
Frente (`testar_triplo21_sombra.py`, FALHAS 0, inclui blend
0 e total 653 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-sombra-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo21 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
