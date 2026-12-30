# Triplo12 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a12_*` do Alex, preparação e volta dos
golpes (soco preciso, soco baixo, chute baixo, rasteira,
corte costas, agarrão, avanço rápido, especial sumiço,
MAX, empurrão CD, aéreo, recuo), 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo11, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Careca, bandana azul royal, camiseta preta, cargo
azul royal, munhequeiras pretas, não musculoso, proporção
do Darkness, sem paletó/chapéu/jaqueta/gravata/chama.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.407.0/code470: canvas 520, pés na base, cada
  pose substituindo slot blend `a_b_*` sem `hit=`, ticks/
  hitboxes/dano intactos. Blend Alex **337→313/942**;
  Alex **264→288 poses novas**; alex 780→804 sprites;
  zips 86 partes/8.059; fatorPoseA1220261228 1.1818f;
  preload só alex; Sombra sem duplicar. Agarrão em clip
  vizinho declarado (EMPURRAO_CD, sem clip de agarrão).
- 3DS 0.382.0: 24/24 em atlas novo `extra_alex5`
  (rgba5551, frames 1226–1249, tokens FR_XA5_00..23, dono
  5), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 2952 entradas/36940888 bytes,
  sha256 `b2082b32ecb2…`. Clips vizinhos declarados no
  manifesto (agarrão/empurrão no AVANCO).
- R36S 2.270.0: 24/24 `POSE_XA12_*` com PNG próprio em
  alex (NPOSE 606→630, TEX_MAX 809→857 pior par
  630+227, BASE_B 535→559, pose só-Alex ch=5/9), token
  trocado em clip próprio/vizinho declarado, canvas/
  âncora da pose-base. `a12_avanco_prep` no quadro 3 do
  DASH_FRENTE (quadro 6 pinado DASH2_C no teste quadros
  Alex). Extras fora dos zips de sprites, igual às levas
  anteriores.

## Ressalvas
Braços definidos em algumas; sorriso largo; bandana sem
a faixa na testa na folha1 (só o nó atrás); `corte_prep`
com arco azul grande; `avanco_prep`/`especial_prep` com
rastro grande azul/roxo; MAX com aura azul grande nos
pés; `agarrao_prep` lê empurrão de palmas abertas;
voltas leem guarda; ativas em slot sem `hit=` (o quadro
do golpe em si segue o de antes — a pose nova completa a
preparação/volta do movimento, não o impacto). Blend
restante 313/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_alex.py`, FALHAS 0, inclui blend
313), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS check_syntax OK, R36S `make teste`
headless **OK** (pinos TEX_MAX/NPOSE/conta preload Alex
227 atualizados; quadro pinado do dash preservado).
Mobile: sem Java/Gradle local, captura Robolectric não
rodada nesta leva; contato das aplicadas em
`capturas-reais/triplo12-alex-2026-12-28/` (contato não
é captura do jogo). Host não é aparelho.

Está em 68%, faltam 32% (leva fecha frente do Alex;
porcentagem sobe com o conjunto das frentes, recálculo da
conversa principal). Gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%). Nada subido, sem CI.

## Próximo
Piu triplo12 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
