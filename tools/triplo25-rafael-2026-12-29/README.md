# Triplo25 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf25_*` do Rafael Magrão, meio/saída/recupera
de correr, corrida_inicio, pre_pulo, pouso_agachado, max,
virar_defesa, descer, subir, andar_inicio, andar_fim,
entrar_guarda_agachado, unico e frente, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo24, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magrão, braços
finos, topo descolorido, bigode fino + faixa no queixo,
piercing, faixa vermelha na cintura, cambaleando estilo
Chin, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.554.0/code617: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio (23
  slots blend `r2_b_*` + 1 referência repetida em
  frente_recupera, onde o blend do clip esgotou; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Rafael **27→4/942**; Rafael **576→600 poses novas**;
  rafael 874→898 sprites; zips 125 partes/11.587 (sem
  parte nova); fatorPoseRf25 1.1818f; preload só rafael;
  Sombra sem duplicar.
- 3DS 0.529.0: 24/24 em atlas novo `extra_rafael17`
  (rgba5551, frames 4754–4777, tokens FR_XR17_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6627 entradas/72.652.244 bytes,
  sha256 `f0a6c28d126c…`. Vizinhos declarados
  CLIP_RAFAEL_CAIR_CHAO_TICK_Q (15) e
  CLIP_RAFAEL_APANHAR_TICK_Q (9, cair_ko esgotou quadros
  livres) onde clip próprio/genérico esgotou, no
  manifesto-3ds.json.
- R36S 2.417.0: 24/24 `POSE_XRF25_*` com PNG próprio em
  rafael-nazario (NPOSE 4134→4158, TEX_MAX 4673→4697,
  BASE_B 4063→4087, pose só-Rafael ch=8/9), token trocado
  nos vizinhos declarados CLIP_VITORIA_RAFAEL (14) e
  CLIP_TAUNT_RAFAEL (10, vitória esgotou livres),
  canvas/âncora da pose-base (199–304×440).

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; max com aura laranja grande; unico_meio chute
alto lê ativo; frente lê andar; canvas-base estreito no
R36S em várias (199–204×440); ativas em slot sem `hit=`
(completam meio/saída, não o impacto). Blend restante
4/942; total dos 11: 47. Corrigido no caminho: troca do
enum R36S mantinha POSE_XMU25_ESQUIVA_MEIO no lugar do
POSE_XSO25_VITORIA_SAIDA (derrubou o `make teste` antes).

## Testes host (não é aparelho)
Frente (`testar_triplo25_rafael.py`, FALHAS 0, inclui blend
4 e total 47 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-rafael-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo25 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
