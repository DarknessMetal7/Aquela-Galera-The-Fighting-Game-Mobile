# Triplo16 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt16_*` do Batuta, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash frente/trás,
virar, pouso, freada e guarda baixa, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo15, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda cargo
pretas, pulseiras de cravo. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.449.0/code512: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio ou
  vizinho declarado (idle_volta, dash frente, dash_tras_volta,
  virar e freada sem blend livre no clip próprio; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Batuta **204→180/928**; Batuta **408→432 poses novas**;
  rodolpho 915→939 sprites; zips 99 partes/9.067 (nova
  parte10 do rodolpho); fatorPoseBt16 1.1818f; preload só
  rodolpho; Sombra sem duplicar.
- 3DS 0.424.0: 24/24 em atlas novo `extra_batuta10`
  (rgba5551, frames 2234–2257, tokens FR_XB10_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4002 entradas/47.297.463 bytes, sha256
  `5b111a9f9877…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.312.0: 24/24 `POSE_XB16_*` com PNG próprio em
  rodolpho (NPOSE 1614→1638, TEX_MAX 1913→1961, BASE_B
  1543→1567, pose só-Batuta ch=1/9, espelho Batuta
  299→323), token trocado nos clips `_BATUTA` próprios,
  canvas/âncora da pose-base. Pinos acompanhados no caminho:
  NPOSE+323, loop de cache em 1494 e quadro 6 do dash frente
  agora POSE_XB16_DASH_FRENTE_PREP.

## Ressalvas
Braços definidos em algumas; correr prep/volta parecidas;
taunt_prep apontando dedo; dash_tras_prep lê queda para trás;
virar_prep de costas; freada_prep lê dash; guarda baixa prep
com cabeça baixa; voltas leem guarda/ativa; canvas-base baixo
no R36S em agachar/guarda baixa (170×204), dash frente
(420×300) e dash trás/freada_prep (269×300); ativas em slot
sem `hit=` (completam preparação/volta, não o impacto).
Blend restante Batuta 180/928; total dos 11: 1.903.

## Testes host (não é aparelho)
Frente (`testar_triplo16.py`, FALHAS 0, inclui blend 180 e
total 1.903 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo16-batuta-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
