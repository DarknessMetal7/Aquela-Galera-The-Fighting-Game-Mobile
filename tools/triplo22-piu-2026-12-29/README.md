# Triplo22 Piu — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `p22_*` do Piu, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
magenta 1600×800 3×2 da opção C cordão reto + contato
triplo21, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Boné azul-branco pra trás, azul
detalhado, cordão dourado reto centrado, magro, sem
pato/microfone/notas. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida
em bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido.

## Aplicação
- Mobile 0.518.0/code581: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (virar_defesa/tonto/pouso/
  sair_guarda_passo sem blend no clip próprio; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Piu **42→18/942**; Piu **504→528 poses novas**; piu
  1015→1039 sprites; zips 114 partes/10.723 (sem parte
  nova); fatorPoseP22 1.1818f; preload só piu; Sombra sem
  duplicar.
- 3DS 0.493.0: 24/24 em atlas novo `extra_piu15`
  (rgba5551, frames 3890–3913, tokens FR_XP15_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5727 entradas/64.034.176 bytes, sha256
  `69993e026f61…`. Vizinhos declarados onde o clip próprio
  esgotou (pouso_volta no ANDAR, entrar_guarda_volta e
  sair_guarda_passo_prep no BLOQ_TROCA,
  sair_guarda_passo_volta e entrar_guarda_agachado_volta no
  IDLE; ver manifesto-3ds.json).
- R36S 2.381.0: 24/24 `POSE_XP22_*` com PNG próprio em
  piu (NPOSE 3270→3294, TEX_MAX 3737→3761, BASE_B
  3199→3223, pose só-Piu ch=3/9), token trocado nos clips
  próprios (vizinho declarado: sair_guarda_passo_volta no
  VITORIA_PIU; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigidos no caminho: loop de cache que enche
  o teto 2982→3006 e pino do teste clips-piu-5 que comparava
  a pose crua do quadro trocado (agora compara a pose-base).

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; voltas leem guarda; cair diagonal; levantar
ajoelhado; tonto com espirais; pouso_corrida no ar;
sair_guarda_passo_volta lê parado; canvas-base baixo no
R36S em virar_defesa/entrar_guarda/sair_guarda_passo
(171×244) e levantar_prep/virar_agachado/pouso_volta/
pouso_agachado_prep (170×204); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
Piu 18/942; total dos 11: 437.

## Testes host (não é aparelho)
Frente (`testar_triplo22.py`, FALHAS 0, inclui blend 18 e
total 437 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-piu-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Mushi triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
