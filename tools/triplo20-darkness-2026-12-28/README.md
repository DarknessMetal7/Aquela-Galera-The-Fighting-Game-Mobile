# Triplo20 Darkness — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `dk20_*` do Darkness, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo19, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis nos
olhos, mãos sempre em garra, nunca punho nem projétil. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Subida em bloco só depois de fechar
tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.492.0/code555: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **129→105/976**;
  Darkness **504→528 poses novas**; guigo 994→1018 sprites;
  zips 109 partes/10.099 (sem parte nova); fatorPoseDk20
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.467.0: 24/24 em atlas novo `extra_darkness14`
  (rgba5551, frames 3266–3289, tokens FR_XD14_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5077 entradas/57.866.563 bytes, sha256
  `ea77006633a4…`. Vizinhos declarados onde o clip próprio
  esgotou (max/subir/sair no IDLE, andar/virar/pouso no
  CORRER, bloquear/agachar-volta/descer no BLOQUEAR_AGACH,
  rec_aerea no QUEDA_PEND; ver manifesto-3ds.json).
- R36S 2.355.0: 24/24 `POSE_XD20_*` com PNG próprio em guigo
  (NPOSE 2646→2670, TEX_MAX 3041→3065, BASE_B 2575→2599,
  pose só-Darkness ch=0), token trocado nos vizinhos
  declarados (max no SUPER, andar/virar/subir/pouso no TAUNT,
  bloquear na GUARDA_SEG_PE, bloquear agachado/descer/sair na
  GUARDA_SEG_BAIXA, agachar/levantar no AGACHADO, rec_aerea no
  APANHAR_BAIXO; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: enum trocou token do PV19
  (restaurado), pouso no CORRER quebrou ciclo de correr e
  virar/descer/subir nas transições pinadas quebraram o teste
  de clips; R36S restaurado do backup e reaplicado nos
  vizinhos acima.

## Ressalvas
Braços definidos em algumas; max aura roxa grande; bloquear
volta lê idle; rec_aerea prep deitado no ar; virar corrida
volta mão meio fechada; voltas leem guarda/idle; canvas-base
baixo no R36S em bloquear (171×244), bloquear agachado prep/
agachar volta/levantar (170×204); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
Darkness 105/976; total dos 11: 965.

## Testes host (não é aparelho)
Frente (`testar_triplo20.py`, FALHAS 0, inclui blend 105 e
total 965 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após as correções de vizinhos
acima). Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-darkness-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
