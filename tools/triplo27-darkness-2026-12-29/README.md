# Triplo27 Darkness — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `dk27_*` do Darkness, prep/volta de garra
cruzada/baixa/gancho/rasteira, rekka1/rekka3, garra aérea
cruzada/largo, taunt, vitória, MAX e bloquear, 4 folhas
chroma verde 1600×800 3×2 da opção D + contato triplo25,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Magrinho, cabelão cacheado roxo, bigode +
cavanhaque, lápis nos olhos, mãos sempre em garra, nunca
punho nem projétil. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida
em bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido.

## Aplicação
- Mobile 0.561.0/code624: canvas 520, pés na base, cada
  pose substituindo referência repetida sem `hit=` do clip
  próprio (derivados já zerados; parsing balanceado pra o
  `hit=` não se esconder atrás de `hurt=...copy(...)`),
  ticks/hitboxes/dano intactos. Blend Darkness **0/976
  derivados zerados**; total dos 11 **0**; Darkness
  **648→672 poses novas**; guigo 1138→1162 sprites; zips
  126 partes/11.755 (sem parte nova); fatorPoseDk27
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.536.0: 24/24 em atlas novo `extra_darkness20`
  (rgba5551, frames 4922–4945, tokens FR_XD20_00..23, dono
  0), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6802 entradas/74.206.898 bytes,
  sha256 `703c641ef2dd…`. Vizinhos declarados
  CLIP_CAIR_CHAO_Q (17) + CLIP_APANHAR_TICK_Q (7), clips
  próprios esgotados (ver manifesto-3ds.json).
- R36S 2.424.0: 24/24 `POSE_XD27_*` com PNG próprio em
  guigo (NPOSE 4302→4326, TEX_MAX 4865→4889, BASE_B
  4231→4255, pose só-Darkness ch=0), token trocado nos
  vizinhos declarados CLIP_TAUNT genérico (9) +
  CLIP_CAIR_CHAO genérico (13) + CLIP_DERROTA genérica (2),
  canvas/âncora da pose-base. Corrigido no caminho: enum
  mantinha POSE_XA26_PRE_PULO_PREP duplicado no lugar de
  POSE_XRF26_BLOQUEAR_VOLTA (derrubou o primeiro
  `make teste`), restaurado e script corrigido.

## Ressalvas
Braços definidos em algumas; casaco grande; voltas leem
guarda; largo_prep lê ativo; MAX com aura roxa grande nos
pés; bloquear_volta com aura residual; vitória prep/volta
em quadros vizinhos do clip; canvas-base baixo/estreito
no R36S em várias (181×171, 281×78, 320×300, 199–304×440);
ativas em slot sem `hit=` (completam prep/volta, não o
impacto). Blend Darkness 0/976; total dos 11: 0.

## Testes host (não é aparelho)
Frente (`testar_triplo27.py`, FALHAS 0, inclui blend total
0 contado, sem hit balanceado e cadeias dono/atlas/índice),
idempotência (aplicar/remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-darkness-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal;
triplo26 fechou com derivados zerados nos 11). Nada subido
ainda, sem CI. Jhonatan fora.

## Próximo
Batuta triplo27 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
