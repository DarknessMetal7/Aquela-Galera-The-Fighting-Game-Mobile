# Triplo13 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p13_*` do Piu, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da opção C cordão reto + contato triplo12,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Boné azul-branco pra trás,
camiseta/jeans azuis, cordão dourado reto centrado nas
poses em pé, magro, proporção do Darkness, sem
pato/microfone/notas. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**.

## Aplicação
- Mobile 0.419.0/code482: canvas 520, pés na base, cada
  pose substituindo slot blend `p_b_*` sem `hit=` do clip
  de movimentação, ticks/hitboxes/dano intactos. Blend
  Piu **258→234/942**; Piu **288→312 poses novas**; piu
  799→823 sprites; zips 88 partes/8.347; fatorPoseP13
  1.1818f; preload só piu; Sombra sem duplicar.
  `correr_volta` em clip vizinho declarado (FREDA e
  CORRIDA_INICIO sem slot blend livre; foi pra CORRER).
- 3DS 0.394.0: 24/24 em atlas novo `extra_piu6`
  (rgba5551, frames 1514–1537, tokens FR_XP6_00..23,
  dono 3), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3252 entradas/39.711.497
  bytes, sha256 `e89c3d68c28a…`. Clips próprios de
  movimentação do Piu declarados no manifesto-3ds.json.
- R36S 2.282.0: 24/24 `POSE_XP13_*` com PNG próprio em
  piu (NPOSE 894→918, TEX_MAX 1145→1169, BASE_B
  823→847, pose só-Piu ch=3/9), token trocado nos clips
  `_PIU` de movimentação, canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas
  anteriores.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; andar/correr
parecidas; `dash_tras_prep` lê queda; taunt com palma
aberta; voltas leem guarda; canvas-base baixo no R36S
em agachar/defender/cair/levantar (pose encaixada no
molde agachado/guarda/chão); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 234/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13_piu.py`, FALHAS 0, inclui blend
234 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo13-piu-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Mushi triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
