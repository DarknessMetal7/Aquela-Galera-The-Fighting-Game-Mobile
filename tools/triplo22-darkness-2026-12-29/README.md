# Triplo22 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk22_*` do Darkness, preparação e volta de
max, andar, tonto, cair, esquiva, virar agachado, descer,
pouso, pouso andar, pouso agachado, entrar guarda agachado e
impacto guarda agachado, 4 folhas chroma verde 1600×800 3×2
da opção D + contato triplo21, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis
nos olhos, mãos sempre em garra, nunca punho nem projétil.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.514.0/code577: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **81→57/976**;
  Darkness **552→576 poses novas**; guigo 1042→1066 sprites;
  zips 114 partes/10.627 (nova parte guigo16);
  fatorPoseDk22 1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.489.0: 24/24 em atlas novo `extra_darkness16`
  (rgba5551, frames 3794–3817, tokens FR_XD16_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5627 entradas/63.141.033 bytes, sha256
  `6be8fa3b70bf…`. Vizinhos declarados onde o clip próprio
  esgotou (max/andar/pouso_andar no CHUTE, esquiva/virar
  agachado/pouso/pouso agachado/entrar guarda/impacto no
  CAIR_CHAO; ver manifesto-3ds.json). **Defeito irmão
  corrigido:** cadeias dono/atlas/índice do `extra_gil13`
  (triplo21) estavam ausentes — frames do Gil caíam no
  atlas/dono do Jão com índice negativo; agora
  frame<3746?10/extraGil13/frame-3722.
- R36S 2.377.0: 24/24 `POSE_XD22_*` com PNG próprio em guigo
  (NPOSE 3174→3198, TEX_MAX 3617→3641, BASE_B 3103→3127,
  pose só-Darkness ch=0), token trocado nos vizinhos
  declarados (em pé/agachados no VITORIA, tonto/cair/esquiva/
  descer no TONTO, clips próprios esgotados/pinados; ver
  manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigido no caminho: andar no clip próprio quebrava o
  ciclo pinado (poses 010) — R36S restaurado do backup e
  reaplicado com andar no VITORIA.

## Ressalvas
Braços definidos em algumas; casaco grande; aura roxa
grande no max_prep; voltas leem guarda; cair diagonal;
agachados da folha4 um pouco grandes; canvas-base estreito
no R36S em entrar/impacto guarda agachado (199–204×440);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Darkness 57/976; total dos 11:
533.

## Testes host (não é aparelho)
Frente (`testar_triplo22.py`, FALHAS 0, inclui blend 57 e
total 533 contados e cadeia Gil13), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo22-darkness-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
