# Triplo 5 do Sombra — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so5_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX,
  freada, apanhar, apanhar aéreo, bloquear, agachar,
  dash trás, virar, pouso, idle, impacto guarda), 4
  folhas chroma verde 1600×800 3×2 da folha D aprovada +
  contato triplo4, conferidas uma a uma, nenhuma
  descartada: capuz roxo rasgado, rosto vazio, olhos
  vermelhos, garras abertas, proporção do Darkness, sem
  texto do que copiou. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  taunt garra baixa; MAX aura grande e garra semicerrada;
  bloquear manto escudo; agachar garra semicerrada;
  rolamento bola; apanhar costas parciais; poses ativas
  em slot sem `hit=`.
- Mobile 0.309.0/code372: cada `so5_*` substitui slot
  blend `s2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **227→203/672**,
  Sombra 144→**168 poses novas distintas**, 622→646
  sprites, zips 70 partes/6.763 (parte nova
  sprites-sombra-parte9), fatorPoseSo5Sombra20261226
  1.1818f, preload só sombra (cópia sem duplicar).
- 3DS 0.285.0: **0/24 aplicadas** — atlas var/meio/f do
  Sombra esgotado (sem slot livre), precisa atlas novo
  em frente própria (as 7 do triplo4 seguem na mesma
  fila); gfx.zip inalterado 1.962 entradas/27.333.097
  bytes, sha256 `cf0e49c2…`. Sem tocar levas anteriores.
- R36S 2.186.0: 24/24 em slot variante/intermediário
  livre (sombra segue 187 PNG, ch=11), LARG 446→459
  (sombra 71→84), 154 pinos de versão trocados.
  Ressalva: agachar15/esquiva3 slot pequeno,
  correr/esquiva canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo5_sombra.py` FALHAS 0; paridade R36S
  idempotente (0 regravados), 3DS 0 slots; 3DS
  check_syntax OK; R36S `make teste` headless OK (após
  atualizar pino LARG 446→459/sombra 71→84); Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-sombra-2026-12-26/` (contato
  não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  203/672 só no Sombra), atlas novo no 3DS pras poses
  so4/so5 sem slot, voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
