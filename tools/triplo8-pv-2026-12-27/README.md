# Triplo8 PV — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `pv9_*` do PV Pvoi (esquiva, tonto, cair, rolamento,
andar trás, taunt, entrada, MAX, vitória, rasteira, soco, chute, empurrão CD,
recuo, forte, levantar, rec aérea, derrota, soco aéreo, impacto guarda,
bloquear, agachar, especial prep, super prep), folhas chroma magenta da
direção aprovada em 2026-12-24 + contato triplo7, conferidas uma a uma,
nenhuma descartada, sem aprovação do Guigo ainda. Magro sem musculoso
excessivo, degradê curto, bigode fino, cavanhaque curto, tatuagens,
corrente dourada, camiseta bege lisa, calça verde escura, botas pretas,
quicando estilo Joe, proporção do Darkness. Com esta rodada o triplo8
fecha nos 9 (Darkness/Batuta triplo9).

## Aplicação
- Mobile 0.346.0/code409: canvas 520, pés na base, cada pose substituindo slot
  blend `pv2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/dano intactos.
  Blend luta PV **334→310/918**; PV **216→240 poses novas**;
  514→538 sprites; zips 81 partes/7.651 sprites;
  fatorPosePv9Pv20261227 1.1818f; preload só pv;
  Sombra copia lendo a pasta, sem duplicar.
- 3DS 0.335.0: 24/24 em atlas novo `extra_pv2` (rgba5551, frames 818–841,
  tokens FR_XPV2_00..23, dono 11), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 2527 entradas/32430422 bytes, sha256
  `afc9b68fe9e3…`. Andar-trás no clip dash-trás, rasteira no clip
  apanhar-agachado, soco/chute/forte/especial no clip correr, empurrão CD no
  clip dash-frente, recuo/bloquear/agachar no clip idle e impacto no clip
  apanhar (clips genéricos esgotados, declarado).
- R36S 2.226.0: 24/24 em slot variante/intermediário livre (paulo-vitor-pv
  segue 187 PNG, ch=10), fit no canvas do slot sem LARG novo, 154 pinos de
  versão.

## Ressalvas
Taunt sorriso largo aponta dedo; tonto estrelas em espiral; cair/derrota
horizontais; MAX chamas douradas nos pés; especial redemoinho dourado
grande; super esferas douradas nas mãos; soco aéreo saída lê soco;
empurrão braços abertos; recuo/forte vizinhos; poses ativas em slot
sem `hit=`; poses largas menores no slot do R36S. Folhas geradas da
referência aprovada, não desenho à mão literal nem igual ao vídeo.

## Testes host (todos exit 0)
Frente (`testar_triplo8_pv.py`, FALHAS 0), paridade idempotente
(remapear/atlas/paridade/empacotar reaplicados sem mudança), 3DS
check_syntax + remontar_gfx, R36S `make teste` headless (TESTE HEADLESS:
OK), Mobile captura real Robolectric BUILD SUCCESSFUL (oponente PV,
seleção grade 11 com Sombra bloqueado, captura
`capturas-reais/triplo8-pv-2026-12-27/`, HUD/retratos sem caixa preta;
contato não é captura). Host não é aparelho.

Está em 64%, faltam 36%, gate fechado, Jhonatan fora. Pacote Projetos
atualizado sem aplicar. Nada subido, sem CI.
