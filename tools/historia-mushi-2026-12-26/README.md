# História/final do Mushi Sales Mushimba — 2026-12-26 (local, sem subir)

- 24 poses novas de cena `hm_*` (4 folhas chroma magenta 3×2 da folha E
  aprovada + contato triplo2, conferidas uma a uma, nenhuma folha
  descartada, sem aprovação do Guigo ainda; folha gerada da referência,
  não desenho à mão literal). Mushi: cabelo cacheado preto médio,
  bigode+cavanhaque, camiseta vermelha lisa, cargo cinza escura, tênis
  azul, magro não musculoso; sem avental/raio azul.
  Mushi 72 → 96 poses novas distintas.
- Mobile 0.277.0/code340: 606 sprites do Mushi, clip 24×15 ticks
  início/interlúdio/final (idx 4), textos intactos, nenhuma fala nova,
  Sombra sem duplicar, Jhonatan fora; 62 partes/5.995 sprites.
- 3DS 0.253.0: 24 slots `mushi_f30-f59/f159-f168` regravados (4 canvas
  alargados), gfx.zip 1.962 entradas, 29.859.365 bytes, sha256
  c78b005a6d02a2ae8ec9bd0b77f58b7d21647bcb542a4e215735fa63624b5849;
  turma do final cai no equivalente (heap Old), declarado.
- R36S 2.154.0: 24 slots meios/variantes livres, Mushi 187 PNG,
  LARG 229→233, cenas de captura 31 início/32 final.
- Ressalvas: `olhar_lateral` costas parciais; `cruzado_respiro`
  vizinho de `bracos_cruzados`; `comemora_bracos_altos` sorriso largo;
  `acena_turma` mão aberta.
- Testes host: frente `testar_historia_mushi.py` TUDO OK (100 checks);
  Cenas11 + comprovação Mobile zerando Arcade 3× BUILD SUCCESSFUL
  (log sem ERRO); 3DS check_syntax/remontar_gfx OK; R36S `make teste`
  headless OK (pino LARG 233). Geradores idempotentes (0 slots
  regravados).
- Capturas reais host conferidas (não aparelho): Mobile início/final
  turma em `mobile/capturas-reais/historia-mushi-2026-12-26/`; R36S
  início/final em
  `r36s-ports/aquela-galera/capturas-reais/historia-mushi-2026-12-26/`.
  3DS sem captura do final (harness).
- Falta: história/final de Sombra, Rafael, Gil, Jão, PV;
  triplo desenhado aprovado, voz gravada, foto do Jhonatan, vereditos,
  aparelho real. Está em 60%, faltam 40%, gate fechado, nada subido.
