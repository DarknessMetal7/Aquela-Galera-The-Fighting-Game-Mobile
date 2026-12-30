# Triplo13 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv13_*` do PV Pvoi estilo Joe, preparação e
volta da movimentação (andar, correr, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada), 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo12, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços finos,
degradê curto, bigode fino, cavanhaque curto, tatuagens,
corrente dourada, camiseta bege, calça verde escura, botas
pretas, proporção do Darkness. Folhas geradas da direção
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Com o PV, **o triplo13 fecha nos 11**.

## Aplicação
- Mobile 0.425.0/code488: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend PV **246→222/942**; PV
  **288→312 poses novas**; pv 586→610 sprites; zips 89
  partes/8.491 (sem parte nova); fatorPosePv1320261228
  1.1818f; preload só pv; Sombra sem duplicar. Vizinho
  declarado: dash_frente no ANDAR_INICIO (dash_frente sem
  slot blend livre).
- 3DS 0.400.0: 24/24 em atlas novo `extra_pv5`
  (rgba5551, frames 1658–1681, tokens FR_XPV5_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3402 entradas/40.918.950 bytes,
  sha256 `f4ad19ae5efa…`. Clips tick do PV onde existem
  (andar/correr/defender/dash_tras/apanhar/cair/levantar/
  esquiva) e genéricos/vizinhos declarados no
  manifesto-3ds.json (pular/dash_frente no VIRAR_CORRER_Q,
  pouso/agachar_volta no PV_BLOQUEAR_AGACH_TICK_Q,
  agachar no BLOQUEAR_AGACH_TICK_Q, taunt/vitória no
  TONTO_Q, entrada no BLOQUEAR_TICK_Q — ENTRADA_Q e
  VIRAR_AGACHADO_Q esgotados). **Defeito irmão corrigido:**
  bloco residente do Gil (extra_gil5) tinha virado duplicata
  do Rafael na leva do Jão e o atlas do Gil nunca carregava;
  restaurado (extraGil5/extraRafael5/extraPv5 carregam 1x
  cada, conferido).
- R36S 2.288.0: 24/24 `POSE_XPV13_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 1038→1062, TEX_MAX 1289→1313 pior
  par 1062+251, BASE_B 967→991, pose só-PV ch=10), token
  trocado em clip genérico/vizinho declarado (agachar e
  esquiva_volta no ASSENTA_ESQUIVA, dash_tras no
  ASSENTA_DASHBACK, esquiva no ROLAMENTO — ESQUIVA_DARK
  esgotado), canvas/âncora da pose-base. Pino acompanhado:
  tHit 18→19 (pv13 apanhar +1 pose distinta). Extras fora
  dos zips de sprites, igual às levas anteriores.

## Blend total da rodada nos 11
Darkness 273/976, Batuta 252/928, Nuscas 297/942, Alex
289/942, Piu 234/942, Mushi 137/912, Sombra 57/672, Rafael
258/942, Gil 234/942, Jão 226/942, PV 222/942.
**Total restante: 2.479 slots derivados** (rodada triplo13
tirou 264, 24 por lutador; triplo12 fechou em 2.743).
Poses novas: Darkness/Batuta 360 cada; os outros 9, 312
cada.

## Ressalvas
Braços definidos em algumas, sem musculoso demais;
dash_tras lê avanço pra frente; esquiva engatinhando no
chão; taunt com palma aberta chamando; apanhar com cabeça
pra trás exagerada; cair_volta horizontal deitado; voltas
leem guarda; canvas-base baixo no R36S em
defender/cair/levantar/esquiva (pose encaixada no molde);
ativas em slot sem `hit=` (o quadro do golpe em si segue o
de antes — a pose nova completa a preparação/volta do
movimento, não o impacto). Blend restante 222/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13_pv.py`, FALHAS 0, inclui blend
222 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo13-pv-2026-12-28/`. Host não é
aparelho.

Nada subido, sem CI. Jhonatan fora. Triplo13 fechado nos
11; recálculo da porcentagem pela conversa principal;
próximas levas, vereditos dele, voz gravada, foto do
Jhonatan, aparelho real e zerar conferindo.
