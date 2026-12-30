# Triplo25 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk25_*` do Darkness, preparação/volta de
rekka2, recuo, virar_corrida, tonto (prep/balanço/cambaleio/
volta/recupera), subir, pouso_corrida, pouso_andar,
pouso_agachado, entrar_guarda, corrida_inicio, andar_tras e
impacto_guarda_agachado, 4 folhas chroma verde 1600×800 3×2
da opção D + contato triplo24, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis
nos olhos, mãos sempre em garra, nunca punho nem projétil.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.547.0/code610: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio
  (16 slots blend — todos os restantes do Darkness; 8
  referência repetida sem `hit=` onde o blend do clip
  esgotou, 3 delas no vizinho CLIP_ENTRADA_DARKNESS
  declarado), ticks/hitboxes/dano intactos. Blend Darkness
  **16→0/976 derivados zerados**; total dos 11 **137→121**;
  Darkness **624→648 poses novas**; guigo 1114→1138 sprites;
  zips 122 partes/11.419 (sem parte nova); fatorPoseDk25
  1.1818f; preload só guigo (triplo23/24/25 agora no ramo
  guigo — 23/24 estavam no ramo do PV, corrigido); Sombra
  sem duplicar.
- 3DS 0.522.0: 24/24 em atlas novo `extra_darkness19`
  (rgba5551, frames 4586–4609, tokens FR_XD19_00..23, dono
  0), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6452 entradas/71.016.923 bytes,
  sha256 `b476743ff9c4…`. Vizinhos declarados
  CLIP_CAIR_KO_Q (9) + CLIP_CAIR_CHAO_Q (15), clips próprios
  esgotados (ver manifesto-3ds.json). Corrigido no caminho:
  cadeia de atlas que pulava a faixa do extraPv16.
- R36S 2.410.0: 24/24 `POSE_XD25_*` com PNG próprio em guigo
  (NPOSE 3966→3990, TEX_MAX 4481→4505, BASE_B 3895→3919,
  pose só-Darkness ch=0), token trocado em clip próprio/
  vizinho declarado (GARRA_DARK2, ASSENTA_HIT_DARK,
  TAUNT_DARK, SOCO_BAIXO_DARK, SUPER_DARK_CHAMADA,
  SUPER_DARK, IDLE_DARK e genérico CLIP_VITORIA onde os
  próprios esgotaram; ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho:
  entrar_guarda_prep e pouso_andar_volta saíram dos quadros
  pinados de CLIP_DERROTA_DARK (POSE_CAIR15_B) e
  CLIP_SUPER_DARK_SEQ (POSE_ESP) pro vizinho genérico
  CLIP_VITORIA depois de derrubarem o `make teste`
  (derrota/super multi-hit).

## Ressalvas
Braços definidos em algumas; casaco grande; voltas leem
guarda; pouso_corrida/corrida_inicio no ar; andar_tras lê
andar pra frente; impacto agachado braços cruzados cobrindo
o rosto; subir_prep lê guarda; canvas-base estreito/baixo
no R36S em várias (170×204 nas de subir, 199–204×440 em
outras); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend Darkness 0/976;
total dos 11: 121.

## Testes host (não é aparelho)
Frente (`testar_triplo25.py`, FALHAS 0, inclui blend 0 e
total 121 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-darkness-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal;
triplo24 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
