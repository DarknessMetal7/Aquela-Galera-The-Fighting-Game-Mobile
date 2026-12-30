# Triplo19 Batuta — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `bt19_*` do Batuta, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
sísmico, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda cargo
pretas, pulseiras de cravo. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.482.0/code545: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (sísmico no CLIP_TAUNT_BATUTA e recuo
  no CLIP_ANDAR_TRAS_BATUTA, clips próprios sem slot blend;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Batuta **132→108/928**; Batuta **480→504 poses
  novas**; rodolpho 987→1011 sprites; zips 107 partes/9.859
  (sem parte nova); fatorPoseBt19 1.1818f; preload só
  rodolpho; Sombra sem duplicar.
- 3DS 0.457.0: 24/24 em atlas novo `extra_batuta13`
  (rgba5551, frames 3026–3049, tokens FR_XB13_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4827 entradas/55.431.527 bytes, sha256
  `60d2d47ffea0…`. Vizinho declarado: impacto de guarda no
  CLIP_BATUTA_GUARDA_TICK_Q (bloquear próprio esgotado),
  recuo/andar_tras/pouso_andar no CLIP_BATUTA_ANDAR_TICK_Q.
- R36S 2.345.0: 24/24 `POSE_XB19_*` com PNG próprio em
  rodolpho (NPOSE 2406→2430, TEX_MAX 2777→2825, BASE_B
  2335→2359, pose só-Batuta ch=1, espelho Batuta 371→395),
  token trocado nos clips próprios/vizinhos declarados
  (impacto guarda e pouso_andar no GUARDA_SEG_PE, impacto
  agachado no GUARDA_SEG_BAIXA, cair e rolamento no
  AGACHADO, recuo no TAUNT, apanhar aéreo no APANHAR,
  andar_tras no ENTRADA, esquiva no VIRAR_AGACHADO),
  canvas/âncora da pose-base. Corrigidos no caminho: enum
  trocava o último token do Darkness por duplicata do PV
  (restaurado) e `poseBaseB` ainda limitava em 2406
  (agora 2430; sem isso 8 frentes de clips/recuperação
  davam ok 0).

## Ressalvas
Braços definidos em algumas; vitória prep flexiona o braço;
cair volta engatinhando; sísmico volta ajoelhado com a mão
no chão; voltas leem guarda; rolamento prep cabeça baixa
sem bola; canvas-base baixo no R36S em impacto agachado
volta/rolamento prep/esquiva (170×204) e pouso_andar
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Batuta
108/928; total dos 11: 1.174.

## Testes host (não é aparelho)
Frente (`testar_triplo19.py`, FALHAS 0, inclui blend 108 e
total 1.174 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (TESTE HEADLESS: OK, após as
correções de enum/poseBaseB acima). Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo19-batuta-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo19 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
