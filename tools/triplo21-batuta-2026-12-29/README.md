# Triplo21 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt21_*` do Batuta, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
verde 1600×800 3×2 da opção D + contato triplo20, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Barbudo, fade, alargador, braço tatuado,
regata/bermuda cargo pretas, pulseiras de cravo. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Subida em bloco só depois de fechar tudo.

## Aplicação
- Mobile 0.504.0/code567: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (taunt no ENTRADA, rolamento volta no
  ESQUIVA, derrota volta no CAIR; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Batuta **84→60/928**;
  Batuta **528→552 poses novas**; rodolpho 1035→1059 sprites;
  zips 111 partes/10.387 (sem parte nova); fatorPoseBt21
  1.1818f; preload só rodolpho; Sombra sem duplicar.
  Defeito irmão corrigido no caminho: preload do triplo20 do
  Batuta estava no ramo guigo e faltava no rodolpho; agora
  bt20 e bt21 preloadam no ramo rodolpho.
- 3DS 0.479.0: 24/24 em atlas novo `extra_batuta15`
  (rgba5551, frames 3554–3577, tokens FR_XB15_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5377 entradas/60.751.934 bytes, sha256
  `c81a6ea2a930…`. Vizinhos declarados onde o clip próprio
  esgotou (taunt/andar_tras/sair_guarda no ENTRADA, esquiva
  no ROLAMENTO, impacto_guarda e impacto_agachado-volta no
  IDLE; ver manifesto-3ds.json).
- R36S 2.367.0: 24/24 `POSE_XB21_*` com PNG próprio em
  rodolpho (NPOSE 2934→2958, TEX_MAX 3353→3401, BASE_B
  2863→2887, pose só-Batuta ch=1, espelho Batuta 419→443),
  token trocado nos vizinhos declarados (em pé no
  VITORIA_BATUTA, demais no TONTO_BATUTA, clips
  próprios esgotados/pinados; ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho: pinos
  TEX_MAX/NPOSE/conta/ultima que não tinham atualizado
  (102 falhas), conta[1] de Alex/Mushi restaurado em 419,
  loop de cache mantido em 2694 e fórmula da Sombra
  proprias+golpes+2887.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
diagonal; derrota ajoelhado sem cair deitado; rolamento sem
bola; ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante Batuta 60/928; total dos 11:
725.

## Testes host (não é aparelho)
Frente (`testar_triplo21.py`, FALHAS 0, inclui blend 60 e
total 725 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-batuta-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
