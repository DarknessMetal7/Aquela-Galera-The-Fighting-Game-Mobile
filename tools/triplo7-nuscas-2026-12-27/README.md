# Triplo 7 do Nuscas — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `n7_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, dash
  frente, virar, freada, rasteira prep, chute rodado prep,
  giro avançando prep, giro recuo prep, empurrão CD prep,
  soco giratório saída), 4 folhas chroma magenta 1600×800
  3×2 da folha D + contato triplo6, conferidas uma a uma,
  nenhuma descartada: cabelo cacheado escuro, barba cheia,
  camiseta verde-oliva, cargo preta, tênis preto/branco,
  magro, proporção do Darkness, sem casaco/touca/computador.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: taunt aponta dedo, tonto lê queda
  trás, rolamento bola sem rosto, cair horizontal, MAX aura
  verde nos pés, virar de costas, freada sem poeira,
  empurrão palmas abertas, giro recuo braços cruzados;
  poses ativas em slot sem `hit=`.
- Mobile 0.327.0/code390: cada `n7_*` substitui slot blend
  `u_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **422→398/918**, Nuscas 192→**216 poses
  novas distintas**, 702→726 sprites, zips 75 partes/7.195,
  fatorPoseN7Nuscas20261227 1.1818f, preload só nuscas
  (Sombra sem duplicar).
- 3DS 0.307.0: **24/24 aplicadas** nos slots derivados
  livres nuscas_f30/31/32/34/37/39/40/43/44/45/46/54/57/58/
  59/159/160/161/163-168 (fit no canvas do slot, semântica
  aproximada declarada; eram os 24 f livres restantes).
  gfx.zip 2.152 entradas/28.813.331 bytes, sha256
  `528841b6…`, pinos de remontar_gfx atualizados.
- R36S 2.206.0: 24/24 em slot variante livre (nuscas segue
  187 PNG, ch=2), fit no canvas do slot sem LARG novo,
  154 pinos de versão trocados. Ressalva: poses largas
  menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_nuscas.py` FALHAS 0; 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-nuscas-2026-12-27/` (Darkness ×
  Nuscas na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  398/918 só no Nuscas), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
