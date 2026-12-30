# Triplo22 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt22_*` do Batuta, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
verde 1600×800 3×2 da opção D + contato triplo21, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Barbudo, fade, alargador, braço tatuado,
regata/bermuda cargo pretas, pulseiras de cravo. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Subida em bloco só depois de fechar
tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.515.0/code578: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Batuta **60→36/928**;
  Batuta **552→576 poses novas**; rodolpho 1059→1083 sprites;
  zips 114 partes/10.651 (sem parte nova); fatorPoseBt22
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.490.0: 24/24 em atlas novo `extra_batuta16`
  (rgba5551, frames 3818–3841, tokens FR_XB16_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5652 entradas/63.350.048 bytes, sha256
  `cd92d973a01d…`. Vizinhos declarados onde o clip próprio
  esgotou (pouso_corrida no CORRER, pouso_andar no ANDAR,
  pouso_agachado no AGACHAR, entrar_guarda_agachado_volta no
  IDLE; ver manifesto-3ds.json). Corrigido no caminho:
  declaração do atlas saiu duplicada extraDarkness16 e foi
  trocada por extraBatuta16 (check_syntax pegou).
- R36S 2.378.0: 24/24 `POSE_XB22_*` com PNG próprio em
  rodolpho (NPOSE 3198→3222, TEX_MAX 3641→3689, BASE_B
  3127→3151, pose só-Batuta ch=1, espelho Batuta 443→467),
  token trocado nos vizinhos declarados (em pé/guarda no
  VITORIA_BATUTA, demais no TONTO_BATUTA, clips próprios
  pinados; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: define TEX_MAX não tinha
  atualizado (pino duplo na adaptação), agora 3689.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
diagonal; pouso_corrida lê corrida; entrar_guarda_agachado
cabeça baixa; canvas-base baixo no R36S em cair/tonto/
virar_agachado_prep/pouso_agachado/entrar_agachado (400 de
altura); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Batuta
36/928; total dos 11: 509.

## Testes host (não é aparelho)
Frente (`testar_triplo22.py`, FALHAS 0, inclui blend 36 e
total 509 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-batuta-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo22 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
