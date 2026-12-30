# Triplo27 — Sombra (2026-12-29, local, sem subir)

24 poses novas `so27_*` de preparação/volta: garra_frente, garra_baixa,
vitoria, derrota, bloquear, agachar, apanhar, esquiva, garra_rasteira,
tonto, rolamento, cair (cada um `_prep` e `_volta`).

## Folhas e conferência

- 4 folhas chroma verde 1600×800 (grade 3×2) em
  `~/workspace/jogo-luta-3ds/opcoes/sombra-triplo27-2026-12-29/folhas/`,
  geradas da referência D (olhos vermelhos) + contato triplo25.
- Conferidas uma a uma, nenhuma descartada: capuz/manto roxo rasgado,
  rosto vazio preto, olhos vermelhos, garras abertas, nada escrito do
  que copiou.
- Ressalvas: braços definidos e pele visível em antebraços/pés em
  algumas, voltas leem guarda, derrota ajoelhado/engatinhando,
  rolamento sem bola, cair diagonal, manto grande em algumas.
- Folha gerada da referência **não é desenho à mão literal nem igual
  ao vídeo, sem aprovação do Guigo**. Contato das aplicadas (não é
  captura do jogo):
  `mobile/capturas-reais/triplo27-sombra-2026-12-29/contato-sombra-so27-aplicadas.png`.

## Aplicação nas três versões (ticks/hitbox/dano intactos)

- **Mobile 0.567.0/code630** (`TRIPLO27_SOMBRA_2026_12_29`): Sombra
  600→624 poses novas, blend 0/672, total dos 11 = 0. Referências
  repetidas internas esgotadas: as 24 substituíram slots base `s2_*`
  sem `hit=` repetidos entre clips do Sombra, clip próprio/vizinho
  declarado em `trocas-clips.json`. `fatorPoseSo2720261229` 1.1818f na
  cadeia após o Mushi; preload só no ramo `"sombra"`, cópia de estilos
  sem duplicar. Empacotado na parte existente
  `sprites-sombra-parte16.zip`: 127 partes / 11.899 sprites, Sombra
  1.102 PNGs; workflow atualizado.
- **3DS 0.542.0**: atlas novo `extra_sombra20`, frames 5066–5089,
  tokens `FR_XS20_00..23`, dono 6, só par solo/seleção com fallback
  equivalente, sem apagar nada. Vizinhos declarados (cena/cair_ko
  esgotaram quadros livres): 9 poses em `CLIP_TREVA_TICK_Q`, 15 em
  `CLIP_SUPER_SEQ_TICK_Q`, sempre quadros sem `hit=`. `gfx.zip` 6.952
  entradas / 75.543.018 bytes, sha256 `61a3bf11f541…`
  (`manifesto-3ds.json`).
- **R36S 2.430.0**: `POSE_XSO27_*` com PNG próprio em
  `gamedata/sprites/sombra/skin1`, NPOSE 4446→4470, BASE_B 4375→4399,
  TEX_MAX 5033→5057, só-Sombra ch=11. Vizinhos declarados (vitória/
  taunt genéricos esgotaram quadros livres): 18 em `CLIP_DERROTA`,
  4 em `CLIP_GUARDA_ENTRADA_BAIXA`, 2 em `CLIP_ASSENTA_TONTO`
  (`manifesto-r36s.json`); canvas-base baixo (281×78) em várias poses
  do CLIP_DERROTA, declarado no manifesto.

## Testes host

- `testar_triplo27_sombra.py`: FALHAS 0 (24 poses 1× sem `hit=` com
  parser balanceado, 24 trocas, versões, fator/preload, zips
  127/11899, Sombra 1102, atlas/cadeias 3DS, R36S
  NPOSE/TEX_MAX/BASE_B, blend Sombra 0 e total dos 11 = 0).
- Idempotência: remapear "ja aplicado", empacotar "ja empacotado",
  atlas 3DS/R36S "ja aplicado".
- 3DS `check_syntax.sh` OK (avisos pré-existentes de comentário/stubs).
- R36S `make teste` headless: TESTE HEADLESS OK, exit 0.
- Mobile sem Java/Gradle local; host não é aparelho.

## Estado

Derivados zerados nos 11, blend total 0. Manter **83%, faltam 17%**
até a rodada triplo27 fechar nos 11 (faltam Rafael, Gil, Jão, PV, um
por vez). Jhonatan fora. Subir só depois de fechar tudo, em bloco.
Não pronto, sem aprovação visual do Guigo.
