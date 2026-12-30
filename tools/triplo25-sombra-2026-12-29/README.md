# Triplo25 Sombra — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `so25_*` do Sombra, meio/saída/subida/descida de
garra_frente, garra_baixa, garra_rasteira, avanco_sombra,
garra_aerea, apanhar, tonto, cair, rec_aerea, virar_agachado,
pouso_andar, pouso_agachado, corrida_inicio, andar_tras,
impacto_guarda_agachado, derrota, esquiva e vitoria,
4 folhas chroma verde 1600×800 3×2 da opção D olhos
vermelhos + contato triplo24, conferidas uma a uma,
**nenhuma descartada** (folha1 células 4/5 trocadas na
geração, rotuladas pela pose real), sem aprovação do Guigo
ainda. Capuz roxo rasgado, rosto vazio, olhos vermelhos,
garras abertas, proporção do Darkness, nada escrito do que
copiou. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido.

## Aplicação
- Mobile 0.553.0/code616: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência
  repetida sem `hit=` nos clips próprios/vizinhos
  declarados (garra_*/avanco/garra_aerea/tonto/rec/
  virar/pouso_andar/corrida/impacto/derrota/esquiva nos
  vizinhos VITORIA/IDLE/APANHAR/CAIR/DESCER/SUBIR/
  POUSO_AGACHADO/ANDAR_INICIO porque os clips próprios
  esgotaram referência repetida; pouso_agachado/
  andar_tras nos próprios; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Sombra **0/672**;
  Sombra **576→600 poses novas**; sombra 1054→1078
  sprites; zips 125 partes/11.563 (nova parte
  sprites-sombra-parte16); fatorPoseSo25 1.1818f;
  preload só sombra; cópia de estilos sem duplicar.
- 3DS 0.528.0: 24/24 em atlas novo `extra_sombra19`
  (rgba5551, frames 4730–4753, tokens FR_XS19_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6602 entradas/72.427.180
  bytes, sha256 `c39c7fe5b9df…`. Vizinhos declarados:
  8 no CLIP_CENA_HISTORIA_SOMBRA próprio (últimos livres)
  e 16 no CLIP_TREVA_TICK_Q (cair_ko próprio esgotado;
  ver manifesto-3ds.json).
- R36S 2.416.0: 24/24 `POSE_XSO25_*` com PNG próprio em
  sombra (NPOSE 4110→4134, TEX_MAX 4649→4673, BASE_B
  4039→4063, pose só-Sombra ch=11), token trocado no
  vizinho declarado CLIP_VITORIA (clips próprios
  esgotados; ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; saídas leem guarda;
impacto_guarda_agachado em pé (não agachado); esquiva
com manto grande; cair diagonal; rasteira horizontal;
tonto pendurado; canvas-base estreito no R36S em várias
(199–287×440); ativas em slot sem `hit=` (completam
meio/saída, não o impacto). Blend restante 0/672;
total dos 11: 70.

## Testes host (não é aparelho)
Frente (`testar_triplo25_sombra.py`, FALHAS 0, inclui
blend 0 e total 70 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo25-sombra-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo25 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
