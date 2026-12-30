# Triplo12 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt12_*` do Batuta, preparação e volta dos
golpes (soco, soco baixo, chute pesado, rasteira, ombrada,
agarrão, sísmico, especial, MAX, empurrão CD, aéreo, recuo),
4 folhas chroma verde 1600×800 3×2 da opção D, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Barbudo, fade, alargador, braço tatuado, regata/
bermuda cargo pretas, pulseiras de cravo. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.405.0/code468: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Batuta **300→276/928**; Batuta
  **312→336 poses novas**; rodolpho 819→843 sprites; zips
  86 partes/8.011 (nova parte9); fatorPoseBt1220261228
  1.1818f; preload só rodolpho; Sombra sem duplicar.
  `soco_volta` e `ombrada_volta` em clip vizinho declarado
  (soco/ombrada só tinham 1 slot blend livre cada).
- 3DS 0.380.0: 24/24 em atlas novo `extra_batuta6`
  (rgba5551, frames 1178–1201, tokens FR_XB6_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 2902 entradas/36463876 bytes, sha256
  `10298a124607…`. Clips vizinhos declarados no manifesto.
- R36S 2.268.0: 24/24 `POSE_XB12_*` com PNG próprio em
  rodolpho (NPOSE 558→582, TEX_MAX 761→785, BASE_B 487→511,
  pose só-Batuta ch=1/9), token trocado em clip próprio/
  vizinho declarado, canvas/âncora da pose-base. Extras
  fora dos zips de sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; `empurrao_volta` lê empurrão
ativo (palmas estendidas); `especial_volta` e `soco_volta`
leem soco ativo; voltas de chute/recuo/MAX leem guarda;
`soco_prep` lê guarda; ativas em slot sem `hit=` (o quadro
do golpe em si segue o de antes — a pose nova completa a
preparação/volta do movimento, não o impacto). Blend
restante 276/928.

## Testes host (não é aparelho)
Frente (`testar_triplo12.py`, FALHAS 0, inclui blend 276),
idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK** (pino espelho Batuta 203→227). Mobile: sem Java/
Gradle local, captura Robolectric não rodada nesta leva;
contato das aplicadas em
`capturas-reais/triplo12-batuta-2026-12-28/` (contato não
é captura do jogo). Host não é aparelho.

Está em 68%, faltam 32% (leva fecha frente do Batuta;
porcentagem sobe com o conjunto das frentes, recálculo da
conversa principal). Gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%). Nada subido, sem CI —
Mobile 0.404 segue em conferência, esta leva é local por
cima dela (0.405).

## Próximo
Nuscas triplo12 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
