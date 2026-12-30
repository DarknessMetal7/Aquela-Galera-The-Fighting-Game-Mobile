# Triplo24 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a24_*` do Alex, preparação e volta de
avanco_baixo_forte, chute_baixo, soco_aereo, apanhar, tonto,
derrota, impacto_guarda_agachado, pular, virar_corrida,
andar_fim, entrada e andar, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo23, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.539.0/code602: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: entrada_volta e andar_volta no blend
  do DERROTA, pois ENTRADA/ANDAR só tinham 1 slot blend cada;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Alex **49→25/942**; Alex **552→576 poses novas**;
  alex 1068→1092 sprites; zips 122 partes/11.227 (sem parte
  nova); fatorPoseA24 1.1818f; preload só alex; Sombra sem
  duplicar. Corrigido no caminho: cadeia fatorPose com
  Bt24 duplicado e sem N24 (agora Bt24→N24→A24).
- 3DS 0.514.0: 24/24 em atlas novo `extra_alex17`
  (rgba5551, frames 4394–4417, tokens FR_XA17_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6252 entradas/69.007.200 bytes, sha256
  `17ee73c58506…`. Clips próprios/vizinhos declarados
  (avanco/chute_baixo no CHUTE, soco_aereo/pular no PULAR,
  derrota no CAIR_KO, impacto agachado no BLOQUEAR_AGACH,
  andar_fim/andar no ANDAR; ver manifesto-3ds.json).
- R36S 2.402.0: 24/24 `POSE_XA24_*` com PNG próprio em
  alex (NPOSE 3774→3798, TEX_MAX 4289→4313, BASE_B
  3703→3727, pose só-Alex ch=5/9, espelho Alex
  491→515), token trocado nos clips próprios/vizinhos
  declarados (ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; chute_baixo_prep joelho alto; soco_aereo_prep no
ar; apanhar_prep palma aberta e cabeça pra trás; tonto
mãos na cabeça; derrota ajoelhado; entrada_prep apontando
dedo; canvas-base baixo no R36S em avanco/chute_baixo/
impacto agachado (170×204), derrota_volta (281×78),
pular_volta (207×307) e tonto_prep (257×400); ativas em
slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante Alex 25/942; total dos 11: 149.

## Testes host (não é aparelho)
Frente (`testar_triplo24.py`, FALHAS 0, inclui blend 25 e
total 149 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `tools/check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo24-alex-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Piu triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
