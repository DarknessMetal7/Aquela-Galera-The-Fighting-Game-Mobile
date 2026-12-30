# Triplo23 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt23_*` do Batuta, preparação e volta de
chute_pesado, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo22, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.526.0/code589: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: soco_aereo_volta no CHUTE_AEREO,
  descer_defesa_volta no DESCER, subir_defesa_volta no
  POUSO_AGACHADO, impacto_guarda_volta no VIRAR_DEFESA,
  impacto_guarda_agachado_volta no BLOQUEAR_AGACHADO,
  apanhar_aereo_volta e bloquear_agachado_prep no CAIR,
  bloquear_agachado_volta no APANHAR), ticks/hitboxes/dano
  intactos. Blend Batuta **36→12/928**; Batuta **576→600
  poses novas**; rodolpho 1083→1107 sprites; zips 116
  partes/10.915 (sem parte nova); fatorPoseBt23 1.1818f;
  preload só rodolpho; Sombra sem duplicar.
- 3DS 0.501.0: 24/24 em atlas novo `extra_batuta17`
  (rgba5551, frames 4082–4105, tokens FR_XB17_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5927 entradas/65.913.835 bytes, sha256
  `7053b5feb8ae…`. Vizinhos declarados onde o clip próprio
  esgotou (impacto/bloquear agachado no IDLE, demais na
  GUARDA; ver manifesto-3ds.json).
- R36S 2.389.0: 24/24 `POSE_XB23_*` com PNG próprio em
  rodolpho (NPOSE 3462→3486, TEX_MAX 3929→3977, BASE_B
  3391→3415, pose só-Batuta ch=1, espelho Batuta 467→491),
  token trocado nos clips próprios/vizinhos declarados (ver
  manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigido no caminho: início do loop de cache mantido em
  3174 (TEX subiu 48, NPOSE 24; subir o início quebrava o
  teto exato do teste de cache).

## Ressalvas
Braços definidos em algumas; aéreos e voltas leem guarda;
agachados semelhantes entre si; apanhar_aereo cabeça pra
trás; canvas-base baixo/estreito no R36S em
sair_guarda_agachado, subir_defesa_volta, impacto_guarda e
agachados (170–171 de largura, 204–244 de altura); ativas
em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante Batuta 12/928; total dos 11: 313.

## Testes host (não é aparelho)
Frente (`testar_triplo23.py`, FALHAS 0, inclui blend 12 e
total 313 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-batuta-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal;
triplo22 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
