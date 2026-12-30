# Triplo16 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk16_*` do Darkness, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash frente/trás,
virar, pouso, freada e guarda baixa, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo15, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis nos
olhos, mãos sempre em garra, nunca punho nem projétil. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**.

## Aplicação
- Mobile 0.448.0/code511: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio ou
  vizinho declarado (idle, dash frente, virar e freada sem blend
  livre no clip próprio; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Darkness **225→201/976**;
  Darkness **408→432 poses novas**; guigo 898→922 sprites;
  zips 98 partes/9.043 (nova parte14); fatorPoseDk16
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.423.0: 24/24 em atlas novo `extra_darkness10`
  (rgba5551, frames 2210–2233, tokens FR_XD10_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3977 entradas/47.061.152 bytes, sha256
  `ca502f12dc11…`. Defeito irmão corrigido: a cadeia de atlas
  tinha perdido o trecho do Rafael (`frame<2138?extraRafael7`),
  restaurado e conferido no teste da frente.
- R36S 2.311.0: 24/24 `POSE_XD16_*` com PNG próprio em guigo
  (NPOSE 1590→1614, TEX_MAX 1889→1913, BASE_B 1519→1543,
  pose só-Darkness ch=0), token trocado nos clips `_DARK`
  próprios; vizinho declarado: dash trás em
  CLIP_ASSENTA_DASHBACK_DARK (DASH_TRAS esgotado), canvas/âncora
  da pose-base.

## Ressalvas
Braços definidos em algumas; idle prep/volta parecidas; dash
trás prep lê queda para trás; virar prep de costas; freada prep
lê dash; guarda baixa com cabelo cobrindo o rosto; voltas leem
guarda/ativa; canvas-base baixo no R36S em agachar/guarda baixa
(170×204) e dash frente/freada prep (altura 300); ativas em
slot sem `hit=` (completam preparação/volta, não o impacto).
Blend restante Darkness 201/976; total dos 11: 1.927.

## Testes host (não é aparelho)
Frente (`testar_triplo16.py`, FALHAS 0, inclui blend 201 e total
1.927 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo16-darkness-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
