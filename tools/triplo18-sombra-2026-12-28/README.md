# Triplo18 Sombra — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `so18_*` do Sombra, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma verde 1600×800 3×2 da opção D +
contato triplo17, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Capuz roxo rasgado, rosto vazio,
olhos vermelhos, garras abertas, proporção do Darkness, nada
escrito do que copiou. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Guigo
autorizou subir tudo depois de fechar tudo; nada subido nesta
rodada.

## Aplicação
- Mobile 0.476.0/code539: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência
  repetida `s2_*` sem `hit=` nos clips próprios/vizinhos
  declarados (pular_volta no pouso; ver trocas-clips.json),
  sem apagar pose nenhuma, ticks/hitboxes/dano intactos.
  Blend Sombra **0/672**; Sombra **408→432 poses novas**;
  sombra 886→910 sprites; zips 103 partes/9.715 (sem parte
  nova); fatorPoseSo18 1.1818f; preload só sombra; cópia de
  estilos sem duplicar.
- 3DS 0.451.0: 24/24 em atlas novo `extra_sombra12`
  (rgba5551, frames 2882–2905, tokens FR_XS12_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4677 entradas/54.024.138 bytes, sha256
  `fbdc50f1d832…`. Clips genéricos DARK declarados no
  manifesto-3ds.json (pular/pouso esgotaram slot sem hit,
  vizinho rec_aerea declarado).
- R36S 2.339.0: 24/24 `POSE_XSO18_*` com PNG próprio em
  sombra (NPOSE 2262→2286, TEX_MAX 2633→2657, BASE_B
  2191→2215, pose só-Sombra ch=11), tokens trocados em
  clips genéricos DARK/vizinhos declarados (pular/pouso no
  apanhar_aereo, bloquear no bloquear_baixo, agachar no
  agachado, cair_prep/rec_aerea na derrota, levantar no
  assenta_getup, rolamento no cair_chao, esquiva no
  virar_guarda, andar_tras no idle — clips próprios
  esgotaram slot livre), canvas/âncora da pose-base. Pino
  tHit 19→20 acompanhado (apanhar +1 pose no clip genérico).

## Ressalvas
Braços definidos em algumas; entrada_prep com fumaça roxa
grande nos pés; bloquear com mãos altas; cair_volta
horizontal; rolamento_prep bola sem rosto; esquiva_prep lê
agachar/dash; voltas leem guarda; canvas-base baixo no R36S
em bloquear/agachar_prep (170×204), cair_prep/rolamento_prep
(281×78 achatado), esquiva (171×244) e
cair_volta/rolamento_volta/rec_aerea (320×300); ativas em
slot sem `hit=` (completam preparação/volta, não o impacto).
Blend restante 0/672; total dos 11: 1.318.

## Testes host (não é aparelho)
Frente (`testar_triplo18_sombra.py`, FALHAS 0, inclui blend 0
e total 1.318 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigido no caminho:
pino tHit 19→20). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo18-sombra-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida em
bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo18 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho real
e zerar conferindo; só depois subir tudo em bloco com
conferência verde.
