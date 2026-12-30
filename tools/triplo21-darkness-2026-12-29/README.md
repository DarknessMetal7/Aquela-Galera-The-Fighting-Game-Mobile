# Triplo21 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk21_*` do Darkness, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
verde 1600×800 3×2 da opção D + contato triplo20, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Magrinho, cabelão cacheado roxo, bigode+cavanhaque,
lápis nos olhos, mãos sempre em garra, nunca punho nem
projétil. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo.

## Aplicação
- Mobile 0.503.0/code566: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **105→81/976**;
  Darkness **528→552 poses novas**; guigo 1018→1042 sprites;
  zips 111 partes/10.363 (sem parte nova); fatorPoseDk21
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.478.0: 24/24 em atlas novo `extra_darkness15`
  (rgba5551, frames 3530–3553, tokens FR_XD15_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5352 entradas/60.553.771 bytes, sha256
  `876f6bbd8150…`. Vizinhos declarados onde o clip próprio
  esgotou (taunt/andar_tras/sair_guarda no ENTRADA, esquiva
  no ROLAMENTO, impacto_guarda e impacto_agachado-volta no
  IDLE; ver manifesto-3ds.json).
- R36S 2.366.0: 24/24 `POSE_XD21_*` com PNG próprio em guigo
  (NPOSE 2910→2934, TEX_MAX 3329→3353, BASE_B 2839→2863,
  pose só-Darkness ch=0), token trocado nos vizinhos
  declarados (em pé no VITORIA, demais no TONTO, clips
  próprios esgotados/pinados; ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho: pinos
  TEX_MAX/NPOSE/conta/ultima que não tinham atualizado
  (91 falhas) e vizinhos ANDAR/TAUNT que quebravam ciclos
  pinados — R36S restaurado do backup e reaplicado.

## Ressalvas
Braços definidos em algumas; casaco grande em cair/derrota;
voltas leem guarda/idle; cair horizontal; derrota ajoelhado
sem cair deitado; rolamento sem bola; canvas-base baixo no
R36S em impacto_guarda_agachado_prep (170×204) e derrota
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
81/976; total dos 11: 749.

## Testes host (não é aparelho)
Frente (`testar_triplo21.py`, FALHAS 0, inclui blend 81 e
total 749 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-darkness-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
