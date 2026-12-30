# Triplo22 Sombra — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `so22_*` do Sombra, preparação e volta de
virar_defesa, cair, levantar, tonto, virar_agachado, pouso,
pouso_corrida, pouso_andar, pouso_agachado, entrar_guarda,
sair_guarda_passo e entrar_guarda_agachado, 4 folhas chroma
verde 1600×800 3×2 da opção D olhos vermelhos + contato
triplo21, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Capuz roxo rasgado, rosto vazio,
olhos vermelhos, garras abertas, proporção do Darkness,
nada escrito do que copiou. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.520.0/code583: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência repetida
  sem `hit=` nos clips próprios/vizinhos declarados
  (virar_defesa/levantar/virar_agachado/pouso_corrida/
  sair_guarda_passo nos vizinhos SAIR_GUARDA_PASSO/DERROTA
  porque os clips próprios esgotaram referência repetida;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Sombra **0/672**; Sombra **504→528 poses novas**;
  sombra 982→1006 sprites; zips 115 partes/10.771 (sem
  parte nova); fatorPoseSo22 1.1818f; preload só sombra;
  cópia de estilos sem duplicar.
- 3DS 0.495.0: 24/24 em atlas novo `extra_sombra16`
  (rgba5551, frames 3938–3961, tokens FR_XS16_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5777 entradas/64.575.200 bytes, sha256
  `2e1f914ad01c…`. Clips genéricos DARK próprios esgotaram
  quadro livre sem hit: vizinhos declarados CAIR_CHAO/
  CAIR_KO, próprios QUEDA_PEND/LEVANTAR/TONTO onde havia
  livre (ver manifesto-3ds.json).
- R36S 2.383.0: 24/24 `POSE_XSO22_*` com PNG próprio em
  sombra (NPOSE 3318→3342, TEX_MAX 3785→3809, BASE_B
  3247→3271, pose só-Sombra ch=11), token trocado nos
  vizinhos declarados (VITORIA/CHUTE_BAIXO/CHUTE; clips
  genéricos DARK próprios esgotados e ANDAR/CORRER
  pinados no ciclo — pouso_corrida/andar foram pro vizinho
  CHUTE depois de derrubarem o `make teste`; ver
  manifesto-r36s.json), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
diagonal; pouso_corrida no ar; canvas-base baixo no R36S
em virar_agachado/entrar_guarda_agachado_volta (170×204) e
pouso_corrida (303×383); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 0/672; total dos 11: 437.

## Testes host (não é aparelho)
Frente (`testar_triplo22_sombra.py`, FALHAS 0, inclui blend
0 e total 437 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-sombra-2026-12-29/`.
Host não é aparelho.

Está em 78%, faltam 22% (recálculo é da conversa principal;
triplo21 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo22 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
