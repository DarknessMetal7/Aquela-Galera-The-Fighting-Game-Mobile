# Triplo19 Darkness — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `dk19_*` do Darkness, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
rekka3, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis nos
olhos, mãos sempre em garra, nunca punho nem projétil. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Subida em bloco só depois de fechar
tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.481.0/code544: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Darkness **153→129/976**;
  Darkness **480→504 poses novas**; guigo 970→994 sprites;
  zips 107 partes/9.835 (nova parte guigo15); fatorPoseDk19
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.456.0: 24/24 em atlas novo `extra_darkness13`
  (rgba5551, frames 3002–3025, tokens FR_XD13_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4802 entradas/55.233.202 bytes, sha256
  `fe5810396202…`. Vizinhos declarados: impacto agachado no
  CLIP_DARK_BLOQUEAR_TICK_Q (agachar só 1 slot livre), recuo,
  andar_tras e pouso_andar no CLIP_DARK_ANDAR_TICK_Q
  (dash-tras/pouso esgotados).
- R36S 2.344.0: 24/24 `POSE_XD19_*` com PNG próprio em guigo
  (NPOSE 2382→2406, TEX_MAX 2753→2777, BASE_B 2311→2335,
  pose só-Darkness ch=0), token trocado nos clips
  próprios/vizinhos declarados: impacto guarda e pouso_andar
  no CLIP_GUARDA_SEG_PE_DARK, impacto agachado no
  CLIP_GUARDA_SEG_BAIXA_DARK, cair e rolamento no
  CLIP_AGACHADO_DARK, recuo no CLIP_TAUNT_DARK, apanhar aéreo
  no CLIP_APANHAR_DARK, andar_tras no CLIP_ENTRADA_DARK,
  esquiva no CLIP_VIRAR_AGACHADO_DARK; canvas/âncora da
  pose-base. Corrigido no caminho: primeira aplicação pôs
  cair/recuo/andar_tras/pouso nos clips ANDAR/CAIR_CHAO e
  quebrou ciclo de andar (poses 100) e pinos da derrota;
  R36S restaurado do backup e reaplicado nos vizinhos acima.

## Ressalvas
Braços definidos em algumas; impacto agachado volta lê
aéreo/agachado; recuo prep/volta lê idle/guarda; andar_tras
lê andar para frente; rolamento prep cabeça escondida no
cabelo/casaco; apanhar aéreo volta bola de casaco; voltas
leem guarda/ativa; canvas-base baixo no R36S em impacto
agachado/rolamento/esquiva (170×204) e pouso_andar
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Darkness
129/976; total dos 11: 1.198.

## Testes host (não é aparelho)
Frente (`testar_triplo19.py`, FALHAS 0, inclui blend 129 e
total 1.198 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após a correção de vizinhos
acima; andar poses 111, derrota ok 1). Mobile sem
Java/Gradle local, captura Robolectric não rodada; contato
das aplicadas (não é captura do jogo) em
`capturas-reais/triplo19-darkness-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Batuta triplo19 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
