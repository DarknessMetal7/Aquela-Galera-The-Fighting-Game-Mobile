# Triplo17 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n17_*` do Nuscas, preparação e volta de
rodado, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo16,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Cabelo cacheado escuro, barba cheia,
camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.461.0/code524: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (agarrão/empurrão no AGACHAR porque
  EMPURRAO_CD sem blend livre; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **225→201/942**;
  Nuscas **384→408 poses novas**; nuscas 894→918 sprites;
  zips 100 partes/9.355 (sem parte nova); fatorPoseN17
  1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.436.0: 24/24 em atlas novo `extra_nuscas9`
  (rgba5551, frames 2522–2545, tokens FR_XN9_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4302 entradas/50.251.585 bytes, sha256
  `ebda485a06f0…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.324.0: 24/24 `POSE_XN17_*` com PNG próprio em
  nuscas (NPOSE 1902→1926, TEX_MAX 2249→2273, BASE_B
  1831→1855, pose só-Nuscas ch=2/9, espelho Nuscas
  323→347), token trocado nos clips `_NUSCAS` próprios/
  vizinhos declarados (andar no IDLE, aéreo no CAIR_AR),
  canvas/âncora da pose-base. Pino do loop de cache
  acompanhado no caminho: início 1734→1758 (teto 2273).

## Ressalvas
Braços definidos em algumas; agarrão/empurrão palmas
abertas; especial/super com folhas e aura grandes; MAX
chama nos pés; recuo_prep de costas; vitória_prep punho
alto; tonto mão na testa; esquiva_prep lê dash/agachar;
voltas leem guarda; canvas-base baixo no R36S em
recuo/aéreo (320×300 e 355×360/277×300) e esquiva
(240×260); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Nuscas
201/942; total dos 11: 1.630.

## Testes host (não é aparelho)
Frente (`testar_triplo17.py`, FALHAS 0, inclui blend 201 e
total 1.630 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigido no caminho: pino do
loop de cache 1734→1758). Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo17-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Alex triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
