# Triplo17 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk17_*` do Darkness, preparação e volta de
rekka2, rekka3, recuo, teleporte, aérea, aérea cruzada,
empurrão CD, descendente, vitória, MAX, andar e tonto, 4 folhas
chroma verde 1600×800 3×2 da opção D + contato triplo16,
conferidas uma a uma, **nenhuma descartada**, sem aprovação do
Guigo ainda. Magrinho, cabelão cacheado roxo, bigode+cavanhaque,
lápis nos olhos, mãos sempre em garra, nunca punho nem projétil.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.459.0/code522: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **201→177/976**;
  Darkness **432→456 poses novas**; guigo 922→946 sprites;
  zips 100 partes/9.307 (sem parte nova); fatorPoseDk17
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.434.0: 24/24 em atlas novo `extra_darkness11`
  (rgba5551, frames 2474–2497, tokens FR_XD11_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4252 entradas/49.813.552 bytes, sha256
  `20ba26c34771…`. Vizinhos declarados onde o clip próprio
  esgotou: rekka2 no SOCO, rekka3 no CHUTE, recuo volta no
  CORRER (GARRA2/GARRA3 sem quadro livre, DASH_TRAS só 1).
- R36S 2.322.0: 24/24 `POSE_XD17_*` com PNG próprio em guigo
  (NPOSE 1854→1878, TEX_MAX 2177→2201, BASE_B 1783→1807,
  pose só-Darkness ch=0), token trocado nos clips próprios;
  vizinhos declarados onde o próprio esgotou/quebrava ciclo:
  recuo e andar no IDLE, teleporte prep no IDLE e volta na
  ENTRADA, aéreas/descendente no CAIR_AR, MAX no SUPER;
  canvas/âncora da pose-base (aéreas 320×300).

## Ressalvas
Braços definidos em algumas; vitória mãos cruzadas/escondidas;
MAX aura roxa nos pés; tonto mão na testa; aéreas parecidas
entre si; voltas leem guarda/ativa; canvas-base baixo no R36S
nas aéreas (320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
177/976; total dos 11: 1.678.

## Testes host (não é aparelho)
Frente (`testar_triplo17.py`, FALHAS 0, inclui blend 177 e total
1.678 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigido no caminho: recuo/
teleporte/andar fora dos clips de ciclo correr/andar, que
quebravam o ciclo). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo17-darkness-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
