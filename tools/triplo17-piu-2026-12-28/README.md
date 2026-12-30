# Triplo17 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p17_*` do Piu, preparação e volta de
rodado, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da opção C cordão reto + contato
triplo16, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Boné azul-branco pra trás,
camiseta/jeans azuis, cordão dourado reto centrado nas
poses em pé, magro, proporção do Darkness, sem
pato/microfone/notas. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**.

## Aplicação
- Mobile 0.463.0/code526: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  ou vizinho declarado onde o clip próprio esgotou (ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Piu **162→138/942**; Piu **384→408 poses novas**;
  piu 895→919 sprites; zips 101 partes/9.403 (sem parte
  nova); fatorPoseP17 1.1818f; preload só piu; Sombra sem
  duplicar.
- 3DS 0.438.0: 24/24 em atlas novo `extra_piu10`
  (rgba5551, frames 2570–2593, tokens FR_XP10_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4352 entradas/50.768.654 bytes, sha256
  `66a6d21328d7…`. Clips próprios/vizinhos declarados no
  manifesto-3ds.json (rodado/recuo no AGACHAR porque o clip
  próprio esgotou slot livre).
- R36S 2.326.0: 24/24 `POSE_XP17_*` com PNG próprio em
  piu (NPOSE 1950→1974, TEX_MAX 2297→2321, BASE_B
  1879→1903, pose só-Piu ch=3/9), token trocado nos
  clips `_PIU` próprios/vizinhos declarados, canvas/âncora
  da pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; agarrão/empurrão palmas
abertas; super com aura azul grande; MAX chama nos pés;
recuo_prep braços abertos; vitória sorriso; tonto mão na
testa; esquiva_prep lê agachar; andar prep/volta
parecidas; voltas leem guarda; canvas-base baixo no R36S
em recuo/aéreo/esquiva; ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante Piu 138/942; total dos 11: 1.582.

## Testes host (não é aparelho)
Frente (`testar_triplo17_piu.py`, FALHAS 0, inclui blend
138 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-piu-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Mushi triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
