# Triplo8 Rafael — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `rf8_*` do Rafael Magrão (esquiva, tonto, cair, rolamento,
andar trás, taunt, entrada, MAX, vitória, rasteira, soco, chute, empurrão CD,
recuo, forte, levantar, rec aérea, derrota, soco aéreo, impacto guarda,
bloquear, agachar, especial prep, super prep), folhas chroma magenta da
direção aprovada em 2026-12-24 + contato triplo7, conferidas uma a uma,
nenhuma descartada, sem aprovação do Guigo ainda. Magro, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, bêbado cambaleando, proporção do Darkness.

## Aplicação
- Mobile 0.343.0/code406: canvas 520, pés na base, cada pose substituindo slot
  blend `r2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/dano intactos.
  Blend luta Rafael **366→342/918**; Rafael **216→240 poses novas**;
  514→538 sprites; zips 80 partes/7.579 sprites; fatorPoseRf8Rafael20261227
  1.1818f; preload só rafael; Sombra copia lendo a pasta, sem duplicar.
- 3DS 0.332.0: 24/24 em atlas novo `extra_rafael2` (rgba5551, frames 746–769,
  tokens FR_XR2_00..23, dono 9), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 2452 entradas/31892116 bytes. Forte no clip chute,
  soco aéreo no clip pular e agachar no clip bloquear-agachado (clips
  genéricos esgotados, declarado).
- R36S 2.223.0: 24/24 em slot variante/intermediário livre (rafael-nazario
  segue 187 PNG, ch=8), fit no canvas do slot sem LARG novo, 154 pinos de
  versão, zips rafael-nazario parte1/2 remontados.

## Ressalvas
Braços definidos em algumas poses; taunt aponta dedo; MAX com aura vermelha
grande nos pés; derrota horizontal no chão; empurrão de palmas abertas;
impacto guarda com braços altos; super com aura vermelha nas mãos; poses
ativas em slot sem `hit=`; poses largas menores no slot do R36S. Folhas
geradas da referência aprovada, não desenho à mão literal nem igual ao vídeo.

## Testes host (todos exit 0)
Frente (`testar_triplo8_rafael.py`, FALHAS 0), paridade idempotente
(remapear/atlas/paridade reaplicados sem mudança), 3DS check_syntax +
remontar_gfx, R36S `make teste` headless (TESTE HEADLESS: OK), Mobile captura
real Robolectric BUILD SUCCESSFUL (oponente Rafael, seleção grade 11 com
Sombra bloqueado, captura
`capturas-reais/triplo8-rafael-2026-12-27/`, HUD/retratos sem caixa preta;
contato não é captura). Host não é aparelho.

Está em 64%, faltam 36%, gate fechado, Jhonatan fora. Pacote Projetos
atualizado sem aplicar. Nada subido, sem CI.
