# Triplo24 Piu — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `p24_*` do Piu, preparação e volta de
chute_rodado, soco_esforçado, rasteira, recuo_tropeçando,
entrada, taunt, max, andar, correr, pular, apanhar e
esquiva, 4 folhas chroma magenta 1600×800 3×2 da opção C
cordão reto + contato triplo23, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Boné
azul-branco pra trás, azul detalhado, cordão dourado reto
centrado, magro, sem pato/microfone/notas. Folhas geradas
da referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.540.0/code603: canvas 520, pés na base, 24 poses
  substituindo referência repetida sem `hit=` (derivados
  zerados) do clip próprio, ticks/hitboxes/dano intactos
  (ver trocas-clips.json). Blend Piu **0→0/942**;
  Piu **552→576 poses novas**; piu 1063→1087 sprites;
  zips 122 partes/11.251 sem parte nova;
  fatorPoseP24 1.1818f; preload só piu; Sombra sem duplicar.
- 3DS 0.515.0: 24/24 em atlas novo `extra_piu17`
  (rgba5551, frames 4418–4441, tokens FR_XP17_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6277 entradas/69.236.482 bytes, sha256
  `18ac015fae3d…`. Vizinhos declarados onde o clip próprio
  esgotou (chute_rodado no IDLE e soco_esforçado no VITORIA,
  pois CHUTE/SOCO próprios esgotaram; ver manifesto-3ds.json).
- R36S 2.403.0: 24/24 `POSE_XP24_*` com PNG próprio em
  piu (NPOSE 3798→3822, TEX_MAX 4313→4337, BASE_B
  3727→3751, pose só-Piu ch=3/9), token trocado nos clips
  próprios (ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; voltas leem guarda; chute_rodado_prep lê agachado;
recuo_tropeçando_prep diagonal de palmas abertas; max_prep
aura azul nos pés; canvas-base baixo/estreito no R36S em
rasteira_prep/esquiva (170×204, 240×260) e entrada_volta/
max_volta (199×440); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Piu 0/942;
total dos 11: 149.

## Testes host (não é aparelho)
Frente (`testar_triplo24.py`, FALHAS 0, inclui blend 0 e
total 149 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-piu-2026-12-29/`. Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Mushi triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
