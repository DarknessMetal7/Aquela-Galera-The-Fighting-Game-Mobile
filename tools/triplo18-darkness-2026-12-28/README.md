# Triplo18 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk18_*` do Darkness, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma verde 1600×800 3×2 da opção D + contato
triplo17, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrinho, cabelão cacheado roxo,
bigode+cavanhaque, lápis nos olhos, mãos sempre em garra,
nunca punho nem projétil. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.470.0/code533: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **177→153/976**;
  Darkness **456→480 poses novas**; guigo 946→970 sprites;
  zips 103 partes/9.571 (sem parte nova); fatorPoseDk18
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.445.0: 24/24 em atlas novo `extra_darkness12`
  (rgba5551, frames 2738–2761, tokens FR_XD12_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4527 entradas/52.589.424 bytes, sha256
  `aeebe563ec78…`. Vizinho declarado: pular no
  CLIP_DARK_REC_AEREA_TICK_Q (CLIP_DARK_PULAR_TICK_Q e pouso
  sem quadro livre sem hit).
- R36S 2.333.0: 24/24 `POSE_XD18_*` com PNG próprio em guigo
  (NPOSE 2118→2142, TEX_MAX 2465→2489, BASE_B 2047→2071,
  pose só-Darkness ch=0), token trocado nos clips próprios;
  vizinhos declarados onde o próprio esgotou: pular e
  rec_aerea no CLIP_APANHAR_AEREO_DARK, bloquear volta no
  CLIP_BLOQUEAR_BAIXO_DARK, agachar no
  CLIP_GUARDA_SEG_BAIXA_DARK, cair prep e rolamento no
  CLIP_CAIR_CHAO_DARK, levantar no CLIP_ASSENTA_GETUP_DARK,
  esquiva no CLIP_VIRAR_GUARDA_DARK, andar_tras no
  CLIP_IDLE_DARK; canvas/âncora da pose-base. Pino tHit
  18→19 acompanhado (dk18 apanhar +1 pose distinta).

## Ressalvas
Braços definidos em algumas; casaco grande em cair/rolamento;
taunt volta lê guarda; bloquear volta braços baixos; voltas
leem guarda/ativa; canvas-base baixo no R36S em
bloquear prep/esquiva (171×244), agachar (170×204),
pular/cair/rolamento volta (320×300) e rolamento prep
(281×78 achatado); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
153/976; total dos 11: 1.438.

## Testes host (não é aparelho)
Frente (`testar_triplo18.py`, FALHAS 0, inclui blend 153 e total
1.438 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigido no caminho: pino tHit
18→19). Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo18-darkness-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
