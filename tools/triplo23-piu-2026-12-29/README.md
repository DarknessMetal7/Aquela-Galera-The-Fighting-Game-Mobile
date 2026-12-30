# Triplo23 Piu — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `p23_*` do Piu, preparação e volta de
soco_baixo, rodado_esforcado, rodado_curto, apanhar_aereo,
pouso_agachado, entrar_guarda_agachado, sair_guarda_agachado,
corrida_inicio_parado, andar_tras, impacto_guarda_agachado,
derrota e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da opção C cordão reto + contato triplo22,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Boné azul-branco pra trás, azul detalhado,
cordão dourado reto centrado, magro, sem
pato/microfone/notas. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida
em bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido.

## Aplicação
- Mobile 0.529.0/code592: canvas 520, pés na base, 18 poses
  substituindo slot blend `p_b_*` sem `hit=` e 6 referência
  repetida sem `hit=` (blend esgotado) do clip próprio ou
  vizinho declarado (voltas de soco_baixo/rodado/apanhar no
  DERROTA, bloquear_agachado_prep no blend restante do
  IMPACTO_GUARDA_AGACHADO; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Piu **18→0/942**;
  Piu **528→552 poses novas**; piu 1039→1063 sprites;
  zips 118 partes/10.987 (nova parte piu11);
  fatorPoseP23 1.1818f; preload só piu; Sombra sem duplicar.
- 3DS 0.504.0: 24/24 em atlas novo `extra_piu16`
  (rgba5551, frames 4154–4177, tokens FR_XP16_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6002 entradas/66.587.993 bytes, sha256
  `9e7e1fa3e9bf…`. Vizinhos declarados onde o clip próprio
  esgotou (soco_baixo_volta/rodado_esforcado_prep no IDLE,
  rodado_esforcado_volta no VITORIA, rodado_curto_prep no
  TAUNT, rodado_curto_volta no ENTRADA; ver
  manifesto-3ds.json).
- R36S 2.392.0: 24/24 `POSE_XP23_*` com PNG próprio em
  piu (NPOSE 3534→3558, TEX_MAX 4025→4049, BASE_B
  3463→3487, pose só-Piu ch=3/9), token trocado nos clips
  próprios (ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; voltas leem guarda; rodado_esforcado_prep lê chute
alto; derrota_volta ajoelhado; agachados semelhantes entre
si; canvas-base baixo no R36S em
entrar_guarda_agachado_prep/sair_guarda_agachado/
impacto_guarda_agachado_prep/bloquear_agachado_prep
(170×204), apanhar_aereo/derrota_prep (320×300) e
derrota_volta (281×78); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
Piu 0/942; total dos 11: 247.

## Testes host (não é aparelho)
Frente (`testar_triplo23.py`, FALHAS 0, inclui blend 0 e
total 247 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo23-piu-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Mushi triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
