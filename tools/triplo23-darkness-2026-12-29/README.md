# Triplo23 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk23_*` do Darkness, preparação e volta de
rekka2, rekka3, garra_recuo, garra_aerea_cruzada,
garra_empurrao_cd, bloquear_agachado, levantar, rec_aerea,
descer_defesa, subir_defesa, entrar_guarda_agachado e
sair_guarda_agachado, 4 folhas chroma verde 1600×800 3×2
da opção D + contato triplo22, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis
nos olhos, mãos sempre em garra, nunca punho nem projétil.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.525.0/code588: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **57→33/976**;
  Darkness **576→600 poses novas**; guigo 1066→1090 sprites;
  zips 116 partes/10.891 (sem parte nova);
  fatorPoseDk23 1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.500.0: 24/24 em atlas novo `extra_darkness17`
  (rgba5551, frames 4058–4081, tokens FR_XD17_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5902 entradas/65.712.842 bytes, sha256
  `ffc4e1b09367…`. Vizinhos declarados onde o clip próprio
  esgotou (rekka/recuo/aérea no CHUTE, empurrão/bloquear
  agachado no CAIR_KO, levantar no APANHAR, rec_aerea no
  CAIR_CHAO, descer/subir defesa no APANHAR_AGACHADO genérico,
  entrar/sair guarda agachado no BLOQUEAR_AGACH genérico;
  ver manifesto-3ds.json).
- R36S 2.388.0: 24/24 `POSE_XD23_*` com PNG próprio em guigo
  (NPOSE 3438→3462, TEX_MAX 3905→3929, BASE_B 3367→3391,
  pose só-Darkness ch=0), token trocado nos clips próprios
  GARRA_DARK1/2/3 e vizinho declarado SUPER_DARK_CHAMADA
  onde os próprios esgotaram (ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho: a
  adaptação do script trocou o token final do enum/POSE_NAME
  do PV22 pelo nome duplicado do PV21 — restaurado
  POSE_XPV22_ENTRAR_GUARDA_AGACHADO_VOLTA e
  extra_pv22_entrar_guarda_agachado_volta, script corrigido.

## Ressalvas
Braços definidos em algumas; casaco grande; empurrão prep
lê ativo estendido; recuo prep com garras altas; rec_aerea
prep com casaco como asa; voltas leem guarda; agachados da
folha4 semelhantes entre si; canvas-base estreito no R36S
em bloquear/levantar/descer/entrar/sair agachado
(199–200×440); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
33/976; total dos 11: 337.

## Testes host (não é aparelho)
Frente (`testar_triplo23.py`, FALHAS 0, inclui blend 33 e
total 337 contados e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo23-darkness-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal;
triplo22 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
