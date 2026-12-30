# Triplo18 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt18_*` do Batuta, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma verde 1600×800 3×2 da opção D + contato
triplo17, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Barbudo, fade, alargador, braço
tatuado, regata/bermuda cargo pretas, pulseiras de cravo.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.471.0/code534: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (pular_volta no REC_AEREA e
  agachar_volta no BLOQUEAR_AGACHADO, clips próprios
  esgotados; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Batuta **156→132/928**;
  Batuta **456→480 poses novas**; rodolpho 963→987 sprites;
  zips 103 partes/9.595 (sem parte nova); fatorPoseBt18
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.446.0: 24/24 em atlas novo `extra_batuta12`
  (rgba5551, frames 2762–2785, tokens FR_XB12_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4552 entradas/52.785.118 bytes, sha256
  `a84a8e24dac1…`. Vizinho declarado: bloquear_volta no
  CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q (bloquear próprio
  esgotado), pular no REC_AEREA, andar_tras no ANDAR.
- R36S 2.334.0: 24/24 `POSE_XB18_*` com PNG próprio em
  rodolpho (NPOSE 2142→2166, TEX_MAX 2489→2537, BASE_B
  2071→2095, pose só-Batuta ch=1/9, espelho Batuta
  347→371), token trocado nos clips próprios/vizinhos
  declarados (pular/rec_aerea no APANHAR_AEREO, bloquear
  volta no BLOQUEAR_BAIXO, agachar no GUARDA_SEG_BAIXA,
  cair/rolamento no CAIR_CHAO, levantar no ASSENTA_GETUP,
  esquiva no VIRAR_GUARDA, andar_tras no IDLE),
  canvas/âncora da pose-base. Pinos corrigidos no caminho:
  NPOSE+347→+371 (4 ocorrências) e loop de cache mantido
  em 1974 para encher o teto 2537.

## Ressalvas
Braços definidos em algumas; taunt_prep palma aberta;
voltas leem guarda; cair_volta horizontal; rolamento_prep
cabeça tucked sem rosto visível; esquiva_prep lê
agachar/dash; canvas-base baixo no R36S em
bloquear_prep/esquiva (171×244), agachar (170×204),
pular_volta/cair/rolamento_volta/rec_aerea_volta (320×300)
e rolamento_prep (281×78 achatado); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante Batuta 132/928; total dos 11: 1.414.

## Testes host (não é aparelho)
Frente (`testar_triplo18.py`, FALHAS 0, inclui blend 132 e
total 1.414 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigidos no caminho: pinos
NPOSE+371 e loop de cache 1974). Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo18-batuta-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
