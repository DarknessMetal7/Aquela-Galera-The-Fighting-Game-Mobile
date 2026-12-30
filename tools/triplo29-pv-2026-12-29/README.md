# Triplo29 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv29_*` do PV Pvoi: prep/volta de soco, chute,
especial, rasteira, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX, 4 folhas chroma magenta 1600×800 3×2 da
direção aprovada 2026-12-24 + contato triplo28, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda. Magro
não musculoso, braços finos, degradê, bigode fino, cavanhaque
curto, tatuagens, corrente dourada, camiseta bege, calça verde
escura, botas pretas. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido, sem CI. **Rodada triplo29 fechada nos 11.**

## Aplicação
- Mobile 0.593.0/code656: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (clips próprios;
  rasteira no vizinho taunt e soco_prep movida pro vizinho derrota
  depois que o teste balanceado pegou slot com hit escondido atrás
  de `copy(`, ver trocas-clips.json e corrigir_slots_hit.py),
  ticks/hitboxes/dano intactos. Derivados zerados;
  **total dos 11: 0**; PV **648→672 poses novas**; pv 946→970
  sprites; zips 135 partes/12.523 (sem parte nova);
  fatorPosePv29 1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.568.0: 24/24 em atlas novo `extra_pv20` (rgba5551,
  frames 5690–5713, tokens FR_XPV20_00..23, dono 11), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7602 entradas/81.801.393 bytes, sha256 `e938469056bb…`.
  Vizinhos declarados: CLIP_JHONATAN_CAIR_TICK_Q (14) +
  CLIP_JHONATAN_BLOQUEAR_AGACH_TICK_Q (8) +
  CLIP_JHONATAN_LEVANTAR_TICK_Q (2) — clips do PV esgotaram
  quadros livres; Jhonatan fora do jogável. Corrigido no caminho:
  include do extra_jao21 tinha sido substituído pelo extra_pv20
  duplicado (check_syntax pegou), restaurado.
- R36S 2.456.0: 24/24 `POSE_XPV29_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 5070→5094, TEX_MAX 5705→5729,
  BASE_B 4999→5023, pose só-PV ch=10), token trocado no vizinho
  declarado CLIP_IDLE_BATUTA (24) — armazenamento restrito ch=10,
  outro lutador cai no fallback BASE_B equivalente,
  ticks/caixas intactos. Canvas-base ~199–201×440.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rasteira_prep
perna estendida lê ativa; taunt dedo apontando; vitória_prep
braço erguido lê ativa; derrota_prep no ar; derrota_volta
ajoelhado; tonto mão na cabeça; super/MAX aura de fogo grande;
ativas em slot sem `hit=` (completam prep/volta, não o impacto).
Derivados zerados; **total dos 11: 0** (Darkness/Batuta 720 poses
novas cada, Nuscas/Alex/Piu/Mushi/Rafael 696, Sombra/Gil/Jão/PV
672).

## Testes host (não é aparelho)
Frente (`testar_triplo29_pv.py`, FALHAS 0, inclui blend total 0
contado e cadeias dono/atlas/índice), idempotência
(remapear/corrigir/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK e R36S `make teste` headless (log em
`r36s-teste.log`). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo29-pv-2026-12-29/`. Host não é aparelho.

Está em 85%, faltam 15% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada, foto do
Jhonatan, aparelho real e zerar conferindo; subir tudo em bloco
só depois de fechar tudo.
