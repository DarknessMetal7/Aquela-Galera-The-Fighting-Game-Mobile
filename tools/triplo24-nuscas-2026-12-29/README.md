# Triplo24 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n24_*` do Nuscas, preparação e volta de
giro_troca_lado, giro_muda_lado, entrada, taunt, max, andar,
correr, pular, apanhar, tonto, rolamento e esquiva, 4 folhas
chroma magenta 1600×800 3×2 da opção D + contato triplo23,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Cabelo cacheado escuro, barba cheia, camiseta
verde-oliva, cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.538.0/code601: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: max_volta no ENTRADA, andar_volta e
  correr_volta no DERROTA, pois MAX/ANDAR/CORRER só tinham
  1 slot blend cada; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **57→33/942**;
  Nuscas **552→576 poses novas**; nuscas 1062→1086 sprites;
  zips 122 partes/11.203 (sem parte nova);
  fatorPoseN24 1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.513.0: 24/24 em atlas novo `extra_nuscas16`
  (rgba5551, frames 4370–4393, tokens FR_XN16_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6227 entradas/68.765.277 bytes, sha256
  `755011aeeae8…`. Clips próprios (giro troca/muda no GIRO;
  ver manifesto-3ds.json).
- R36S 2.401.0: 24/24 `POSE_XN24_*` com PNG próprio em
  nuscas (NPOSE 3750→3774, TEX_MAX 4265→4289, BASE_B
  3679→3703, pose só-Nuscas ch=2/9, espelho Nuscas
  491→515), token trocado nos clips próprios
  (ver manifesto-r36s.json), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
taunt_prep apontando dedo; max_prep aura de folhas nos pés
e max_volta palmas abertas; esquiva_prep lê corrida;
rolamento sem bola (prep mão no chão, volta ajoelhado);
tonto sem espiral/estrela; giro_muda_lado_prep no ar;
canvas-base baixo/estreito no R36S em rolamento/esquiva
(240×260), tonto_prep (257×400), pular (207×307) e
entrada_prep (199×440); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
Nuscas 33/942; total dos 11: 173.

## Testes host (não é aparelho)
Frente (`testar_triplo24.py`, FALHAS 0, inclui blend 33 e
total 173 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo24-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Alex triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
