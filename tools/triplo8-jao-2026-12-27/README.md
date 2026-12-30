# Triplo8 Jão — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `j8_*` do Jão Sequela (esquiva, tonto, cair, rolamento,
andar trás, taunt, entrada, MAX, vitória, rasteira, soco, chute, empurrão CD,
recuo, forte, levantar, rec aérea, derrota, soco aéreo, impacto guarda,
bloquear, agachar, especial prep, super prep), folhas chroma magenta da
direção aprovada em 2026-12-24 + contato triplo7, conferidas uma a uma,
nenhuma descartada, sem aprovação do Guigo ainda. Rosto magro/alongado,
barba curta rala + cavanhaque, brinco, gorro xadrez preto/branco, camiseta
branca geek, jeans azul, magro braços finos, proporção do Darkness.

## Aplicação
- Mobile 0.345.0/code408: canvas 520, pés na base, cada pose substituindo slot
  blend `j2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/dano intactos.
  Blend luta Jão **338→314/918**; Jão **216→240 poses novas**;
  514→538 sprites; zips 81 partes/7.627 sprites (parte nova
  sprites-joao-parte5); fatorPoseJ8Jao20261227 1.1818f; preload só joao;
  Sombra copia lendo a pasta, sem duplicar.
- 3DS 0.334.0: 24/24 em atlas novo `extra_jao3` (rgba5551, frames 794–817,
  tokens FR_XJ3_00..23, dono 7), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 2502 entradas/32266779 bytes, sha256
  `b81bb28db90c…`. Rasteira no clip apanhar-agachado, soco/chute/forte no
  clip correr, empurrão CD no clip dash-frente, impacto no clip apanhar,
  recuo/bloquear/especial no clip idle e agachar no clip
  bloquear-agachado (clips genéricos esgotados, declarado).
- R36S 2.225.0: 24/24 em slot variante/intermediário livre (joao-sequela
  segue 187 PNG, ch=6), fit no canvas do slot sem LARG novo, 154 pinos de
  versão.

## Ressalvas
Braços definidos em algumas poses; taunt aponta dedo; tonto mãos na
cabeça; cair/derrota horizontais; rolamento mão no chão; MAX chamas roxas
nos pés; vitória braços baixos; empurrão palmas abertas; impacto braços
altos; especial/super chama roxa grande nas mãos/pés; poses ativas em slot
sem `hit=`; poses largas menores no slot do R36S. Folhas geradas da
referência aprovada, não desenho à mão literal nem igual ao vídeo.

## Testes host (todos exit 0)
Frente (`testar_triplo8_jao.py`, FALHAS 0), paridade idempotente
(remapear/atlas/paridade/empacotar reaplicados sem mudança), 3DS
check_syntax + remontar_gfx, R36S `make teste` headless (TESTE HEADLESS:
OK), Mobile captura real Robolectric BUILD SUCCESSFUL (oponente Jão,
seleção grade 11 com Sombra bloqueado, captura
`capturas-reais/triplo8-jao-2026-12-27/`, HUD/retratos sem caixa preta;
contato não é captura). Host não é aparelho.

Está em 64%, faltam 36%, gate fechado, Jhonatan fora. Pacote Projetos
atualizado sem aplicar. Nada subido, sem CI.
