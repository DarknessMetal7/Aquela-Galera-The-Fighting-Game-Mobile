# Triplo16 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n16_*` do Nuscas, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash frente/trás,
virar, pouso, freada e guarda baixa, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo15, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.450.0/code513: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (dash frente/freada no CORRER, virar
  no VIRAR_AGACHADO; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **249→225/942**;
  Nuscas **360→384 poses novas**; nuscas 870→894 sprites;
  zips 99 partes/9.091 (sem parte nova); fatorPoseN16
  1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.425.0: 24/24 em atlas novo `extra_nuscas8`
  (rgba5551, frames 2258–2281, tokens FR_XN8_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4027 entradas/47.518.692 bytes, sha256
  `a4b81ef63398…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.313.0: 24/24 `POSE_XN16_*` com PNG próprio em
  nuscas (NPOSE 1638→1662, TEX_MAX 1961→1985, BASE_B
  1567→1591, pose só-Nuscas ch=2/9, espelho Nuscas
  299→323), token trocado nos clips `_NUSCAS` próprios,
  canvas/âncora da pose-base. Pinos acompanhados no caminho:
  quadro 6 do dash frente agora POSE_XN16_DASH_FRENTE_PREP
  e loop de cache em 1518 (teto 1985).

## Ressalvas
Braços definidos em algumas; taunt_prep palma aberta; idle
prep/volta parecidas; agachar_prep mãos baixas; dash_tras_prep
lê queda para trás; virar_prep de costas; freada_prep lê dash
com risco branco; bloquear_agachado_prep rosto coberto;
voltas leem guarda; canvas-base baixo no R36S em
agachar/guarda baixa (170×204), dash frente (420×300) e
dash trás/freada_prep (269×300); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante Nuscas 225/942; total dos 11: 1.879.

## Testes host (não é aparelho)
Frente (`testar_triplo16.py`, FALHAS 0, inclui blend 225 e
total 1.879 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo16-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Alex triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
