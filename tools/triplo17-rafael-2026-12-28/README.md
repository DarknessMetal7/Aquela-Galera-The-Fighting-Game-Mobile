# Triplo17 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf17_*` do Rafael Magrão, preparação e volta
de ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo16, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magrão, braços
finos, topo descolorido, bigode fino + faixa no queixo,
piercing, faixa vermelha na cintura, cambaleando estilo
Chin, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.466.0/code529: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (ver trocas-clips.json — agarrão/
  empurrão e voltas de especial/super/aéreo no TONTO porque
  os clips próprios esgotaram), ticks/hitboxes/dano intactos.
  Blend Rafael **186→162/942**; Rafael **384→408 poses
  novas**; rafael 682→706 sprites; zips 103 partes/9.475
  (sem parte nova); fatorPoseRf17 1.1818f; preload só
  rafael; Sombra sem duplicar.
- 3DS 0.441.0: 24/24 em atlas novo `extra_rafael9`
  (rgba5551, frames 2642–2665, tokens FR_XR9_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4427 entradas/51.599.338 bytes,
  sha256 `4d742cfe8b30…`. Clips próprios (andar, dash trás,
  esquiva, apanhar aéreo), cena de história (ombrada/
  agarrão) e vizinhos declarados onde os próprios
  esgotaram (apanhar, cair, levantar, bloquear, rolamento,
  apanhar agachado), no manifesto-3ds.json.
- R36S 2.329.0: 24/24 `POSE_XRF17_*` com PNG próprio em
  rafael-nazario (NPOSE 2022→2046, TEX_MAX 2369→2393,
  BASE_B 1951→1975, pose só-Rafael ch=8/9), token trocado
  em clip próprio (vitória, tonto, taunt) e genéricos DARK
  declarados, canvas/âncora da pose-base. Corrigido no
  caminho: aéreo_volta saiu do CLIP_ANDAR_DARK (quebrava o
  ciclo de andar) e dos genéricos apanhar/cair/idle
  (quebravam testes pinados) para o CLIP_TAUNT_RAFAEL.

## Ressalvas
Braços definidos em algumas; agarrão_prep palmas abertas
estendidas; especial/super energia azul grande; MAX chama
grande nos pés e braços altos; empurrão_prep palmas
abertas; vitória_prep sorriso largo; tonto mão na testa;
esquiva_prep lê agachar; voltas leem guarda/cambaleio;
canvas-base baixo no R36S em aéreo_prep (287×380) e
tonto (257×400/232×440); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 162/942.

## Testes host (não é aparelho)
Frente (`testar_triplo17_rafael.py`, FALHAS 0, inclui blend
162 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-rafael-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo17 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
