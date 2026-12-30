# Triplo15 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a15_*` do Alex, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma magenta 1600×800 3×2 da
opção D + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Careca, bandana
azul royal, camiseta preta, cargo azul royal, munhequeiras
pretas, não musculoso, proporção do Darkness, sem
paletó/chapéu/jaqueta/gravata/chama. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.440.0/code503: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  (todos os 24 no clip próprio, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Alex **265→241/942**;
  Alex **336→360 poses novas**; alex 852→876 sprites;
  zips 94 partes/8.851 (sem parte nova); fatorPoseA15
  1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.415.0: 24/24 em atlas novo `extra_alex8`
  (rgba5551, frames 2018–2041, tokens FR_XA8_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3777 entradas/45.016.023 bytes, sha256
  `55efa81b439d…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.303.0: 24/24 `POSE_XA15_*` com PNG próprio em
  alex (NPOSE 1398→1422, TEX_MAX 1697→1721, BASE_B
  1327→1351, pose só-Alex ch=5/9, espelho Alex
  275→299), token trocado nos clips `_ALEX` de reação,
  canvas/âncora da pose-base. Corrigido no caminho: pino
  espelho Alex conta[1] 275→299 no teste intro/telas.

## Ressalvas
Braços definidos em algumas; sorriso largo; tonto com
estrelas; esquiva_prep lê dash; MAX com aura azul grande
nos pés; derrota_volta horizontal; voltas leem guarda;
canvas-base baixo no R36S em cair/derrota_volta (281×78),
levantar (181×171), esquiva/rolamento (240×260) e bloquear
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 241/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15.py`, FALHAS 0, inclui blend 241
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo15-alex-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Piu triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
