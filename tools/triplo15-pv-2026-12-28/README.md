# Triplo15 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv15_*` do PV Pvoi, preparação e volta
de reação/movimentação (tonto, esquiva, cair, vitória,
rolamento, levantar, MAX, andar, apanhar aéreo, recuperação
aérea, derrota, bloquear), 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo14,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Magro não musculoso, braços finos, degradê,
bigode fino, cavanhaque curto, tatuagens, corrente dourada,
camiseta bege, calça verde escura, botas pretas. Folhas
geradas da direção aprovada, **não é desenho à mão literal
nem igual ao vídeo**. **Rodada triplo15 fechada nos 11.**

## Aplicação
- Mobile 0.447.0/code510: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip
  próprio, ticks/hitboxes/dano intactos. Blend PV
  **198→174/942**; PV **336→360 poses novas**; pv
  634→658 sprites; zips 97 partes/9.019 (sem parte nova);
  fatorPosePv1520261228 1.1818f na cadeia após J15;
  preload só pv; Sombra sem duplicar.
- 3DS 0.422.0: 24/24 em atlas novo `extra_pv7` (rgba5551,
  frames 2186–2209, tokens FR_XPV7_00..23, dono 11), só no
  par solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3952 entradas/46.714.134 bytes, sha256
  `64aae5c7103a…`. Clips próprios (tonto/vitória/MAX na cena
  de história do PV), declarados no manifesto-3ds.json.
- R36S 2.310.0: 24/24 `POSE_XPV15_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 1566→1590, TEX_MAX 1865→1889 pior
  par 1590+299, BASE_B 1495→1519, pose só-PV ch=10), token
  trocado em clip próprio/genérico/vizinho declarado
  (tonto/vitória próprios do PV; esquiva e rolamento no
  CLIP_CAIR_CHAO porque ROLAMENTO/ESQUIVA_DARK esgotaram;
  MAX e andar no CLIP_DERROTA_DARK), canvas/âncora da
  pose-base. Pinos acompanhados: ultima 1565→1589;
  tBloq mantido em 16 (base repetida).

## Blend total da rodada nos 11
Darkness 225/976, Batuta 204/928, Nuscas 249/942, Alex
241/942, Piu 186/942, Mushi 89/912, Sombra 9/672, Rafael
210/942, Gil 186/942, Jão 178/942, PV 174/942. **Total
restante: 1.951 slots derivados** (triplo15 tirou 264;
triplo14 fechou em 2.215). Poses novas: Darkness/Batuta
408 cada; outros 9, 360 cada.

## Ressalvas
Braços definidos em algumas; vitória_prep sorriso/grito
largo; MAX com aura grande nos pés; cair/derrota
horizontais; rolamento_prep engatinhando sem bola;
bloquear_prep punhos no rosto; voltas leem guarda;
canvas-base baixo no R36S em cair_prep/MAX_volta/andar_prep/
derrota (281×78), rolamento_volta/levantar_prep (181×171)
e bloquear (171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 174/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15_pv.py`, FALHAS 0, inclui blend PV
174 e total 1.951 contados), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo15-pv-2026-12-28/`. Host não é
aparelho.

Está em 71%, faltam 29% (recálculo é da conversa
principal). Nada subido, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subida
em bloco só quando ele mandar.
