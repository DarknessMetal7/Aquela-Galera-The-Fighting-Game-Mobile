# Triplo12 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf12_*` do Rafael Magrão, preparação e volta
dos golpes estilo bêbado (soco, soco baixo, soco aéreo,
chute, chute aéreo, rasteira, empurrão CD, especial, forte,
frente, recuo, super), 4 folhas chroma magenta 1600×800 3×2
da direção aprovada 2026-12-24 + contato triplo11,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Magrão, braços finos, topo descolorido,
bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, cambaleando estilo Chin, proporção do Darkness.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.411.0/code474: canvas 520, pés na base, cada
  pose substituindo slot blend `r2_b_*` sem `hit=`, ticks/
  hitboxes/dano intactos. Blend Rafael **306→282/942**;
  Rafael **264→288 poses novas**; rafael 562→586 sprites;
  zips 87 partes/8.155; fatorPoseRf1220261228 1.1818f;
  preload só rafael; Sombra sem duplicar. Vizinhos
  declarados: soco_volta no FORTE e soco_aereo_volta no
  PULAR (clips do golpe só tinham 1 blend livre cada).
- 3DS 0.386.0: 24/24 em atlas novo `extra_rafael4`
  (rgba5551, frames 1322–1345, tokens FR_XR4_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3052 entradas/37850761 bytes,
  sha256 `786f2fdb54c7…`. Clips genéricos/vizinhos
  declarados no manifesto-3ds.json.
- R36S 2.274.0: 24/24 `POSE_XRF12_*` com PNG próprio em
  rafael-nazario (NPOSE 702→726, TEX_MAX 929→953 pior par
  726+227, BASE_B 631→655, pose só-Rafael ch=8/9), token
  trocado em clip genérico/vizinho declarado (soco no
  VIRAR_GUARDA, soco_baixo_volta/rasteira_volta no
  AGACHAR_SUBIR, chute_volta no VIRAR, rasteira_prep no
  VIRAR_AGACHADO, empurrão no GUARDA_SAIDA, forte no
  TAUNT_RAFAEL, frente no ROLAMENTO, super no
  VITORIA_RAFAEL — genéricos esgotados), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às
  levas anteriores.

## Ressalvas
Braços definidos em algumas; soco_prep, chute_aereo
prep/volta e rasteira_prep leem golpe ativo;
empurrão_volta no ar; especial_volta e voltas leem
guarda/cambaleio; forte_prep com braço alto; super com
aura vermelha grande nas mãos; canvas-base baixo no R36S
em soco/empurrão/rasteira (pose encaixada no molde
guarda/agachado); ativas em slot sem `hit=` (o quadro do
golpe em si segue o de antes — a pose nova completa a
preparação/volta do movimento, não o impacto). Blend
restante 282/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_rafael.py`, FALHAS 0, inclui
blend 282 contado), idempotência (remapear/atlas/
empacotar reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo12-rafael-2026-12-28/`. Host não
é aparelho.

Nada subido, sem CI. Jhonatan fora. Próximo: Gil
triplo12 no mesmo método; vereditos dele, voz gravada,
aparelho real e zerar conferindo.
