# Triplo21 Mushi — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `mu21_*` do Mushi, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da opção E + contato triplo20,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.508.0/code571: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; andar_tras no vizinho
  CLIP_ENTRADA_MUSHI declarado, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Mushi **0→0/912**;
  Mushi **480→504 poses novas**; mushi 990→1014 sprites;
  zips 112 partes/10.483 (sem parte nova); fatorPoseMu21
  1.1818f; preload só mushi; Sombra sem duplicar.
- 3DS 0.483.0: 24/24 em atlas novo `extra_mushi13`
  (rgba5551, frames 3650–3673, tokens FR_XMU13_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5477 entradas/61.650.016 bytes, sha256
  `edf932236d6a…`. Vizinhos declarados: impacto_guarda_volta
  no BLOQ_TROCA, impacto agachado volta no AGACHAR, sair
  guarda no IDLE. Corrigido no caminho: residente do Alex
  carregava extraPiu14 (atlasResidente[2]), agora
  extraAlex14 com atlasResidente[5].
- R36S 2.371.0: 24/24 `POSE_XMU21_*` com PNG próprio em
  mushi (NPOSE 3030→3054, TEX_MAX 3473→3497, BASE_B
  2959→2983, pose só-Mushi ch=4/9, espelho Mushi 419→443),
  token trocado nos clips próprios/vizinhos declarados
  (andar_tras no ANDAR, impacto guarda na GUARDA_SEG_PE,
  impacto agachado na GUARDA_SEG_BAIXA, sair guarda na
  GUARDA_SAIDA; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigidos no caminho: pinos NPOSE+443 e
  espelho Mushi 419→443.

## Ressalvas
Braços definidos em algumas; taunt apontando dedo; tonto
estrelas na cabeça; cair diagonal; rolamento sem bola,
prep engatinhando; voltas leem guarda; derrota ajoelhado
sem cair deitado; canvas-base baixo no R36S em
impacto_guarda_prep/sair_guarda_prep (171×244), impacto
agachado (170×204), cair_volta (181×171), derrota (281×78),
cair_prep (320×300) e rolamento/esquiva (240×260); ativas em
slot sem `hit=` (completam preparação/volta, não o impacto).
Blend restante Mushi 0/912; total dos 11: 653.

## Testes host (não é aparelho)
Frente (`testar_triplo21_mushi.py`, FALHAS 0, inclui blend 0
e total 653 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-mushi-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Sombra triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
