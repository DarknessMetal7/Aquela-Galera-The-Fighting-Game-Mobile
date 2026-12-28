# Triplo11 Batuta — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `bt11_*` do Batuta nos golpes registrados na
auditoria de movimentação/fluidez (soco baixo, empurrão CD,
agarrão, ombrada, recuo guarda, chute pesado, rasteira,
chute aéreo, soco aéreo, sísmico forte, punho especial e
MAX — meio e saída de cada um), 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo10, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.394.0/code457: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Batuta **324→300/928**;
  Batuta **288→312 poses novas**; rodolpho 795→819 sprites;
  zips 81 partes/7.747; fatorPoseBt1120261227 1.1818f;
  preload só rodolpho; Sombra sem duplicar.
- 3DS 0.369.0: 24/24 em atlas novo `extra_batuta5` (rgba5551,
  frames 914–937, tokens FR_XB5_00..23, dono 1), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2627 entradas/33728800 bytes, sha256
  `8cc17d4fef16…`. Clips vizinhos declarados: soco baixo no
  AGACHAR, empurrão/ombrada na PRENSA, agarrão/sísmico/
  especial no PUNHO/AGARRAO, recuo no BLOQUEAR, chute/
  rasteira no CHUTE, aéreos no PULAR, MAX no MAX.
- R36S 2.257.0: 24/24 `POSE_XB11_*` com PNG próprio em
  rodolpho (NPOSE 294→318, TEX_MAX 474→498, BASE_B 223→247,
  pose só-Batuta ch=1/9), token trocado em clip próprio/
  vizinho declarado, canvas/âncora da pose-base. Extras
  fora dos zips de sprites, igual às levas anteriores
  (subida em bloco inclui os PNG soltos).

## Ressalvas
`empurrao_meio` só uma palma visível; `agarrao_saida` e
`max_saida` leem guarda/idle; `rasteira_saida` lê corrida;
`sismico_forte_saida` lê carga; sísmico/especial/MAX com
brilho esverdeado do chroma; braços definidos em algumas;
poses ativas em slot sem `hit=` (o quadro do golpe em si
segue o de antes — a pose nova completa o meio/saída do
movimento, não o impacto). Blend restante 300/928.

## Testes host (todos exit 0)
Frente (`testar_triplo11_batuta.py`, FALHAS 0, inclui blend
300), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS check_syntax OK, R36S `make teste`
headless **OK** (pinos de preload/cache/DARKD atualizados
para NPOSE 318), Mobile captura real Robolectric BUILD
SUCCESSFUL (Darkness × Batuta na Usina + seleção grade 11
com Sombra bloqueado, capturas em
`capturas-reais/triplo11-batuta-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Nuscas nova leva nos golpes registrados, no mesmo método;
depois Alex e os demais, um por vez.
