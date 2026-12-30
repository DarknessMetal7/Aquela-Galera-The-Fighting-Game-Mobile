# História/final do Piu Pói Pangua — 2026-12-26 (local, sem subir)

- 24 poses novas de cena `hp_*` (4 folhas chroma magenta 3×2 da folha C
  aprovada + contato triplo2, conferidas uma a uma, nenhuma folha
  descartada, sem aprovação do Guigo ainda; folha gerada da referência,
  não desenho à mão literal). Piu: boné azul/branco virado, camiseta
  azul, jeans azul, tênis azul/branco, cordão dourado reto/simétrico/
  centrado sempre, magro não musculoso; sem nota/instrumento.
  Piu 72 → 96 poses novas distintas.
- Mobile 0.276.0/code339: 607 sprites do Piu, clip 24×15 ticks
  início/interlúdio/final (idx 3), textos intactos, nenhuma fala nova,
  Sombra sem duplicar, Jhonatan fora; 62 partes/5.971 sprites.
- 3DS 0.252.0: 24 slots `piu_f30-f59/f159-f168` regravados (2 canvas
  alargados), gfx.zip 1.962 entradas, 29.936.241 bytes, sha256
  8ff78fdac66c932e8bfe961676b191b5db8888eaf0585694a44c75e3cd90158c;
  turma do final cai no equivalente (heap Old), declarado.
- R36S 2.153.0: 24 slots meios/variantes livres, Piu 187 PNG,
  LARG 228→229, cenas de captura 29 início/30 final.
- Ressalvas: `mao_chamando` aponta pra frente; `comemora_bracos_altos`
  sorriso largo; `recua_susto` braços altos; `cruzado_respiro` olhos
  fechados.
- Testes host: frente `testar_historia_piu.py` TUDO OK (100 checks);
  Cenas11 + comprovação Mobile zerando Arcade 3× BUILD SUCCESSFUL;
  3DS check_syntax/remontar_gfx OK; R36S `make teste` headless OK
  (pino LARG 229). Geradores idempotentes (0 slots regravados).
- Capturas reais host conferidas (não aparelho): Mobile início/final
  turma em `mobile/capturas-reais/historia-piu-2026-12-26/`; R36S
  início/final em
  `r36s-ports/aquela-galera/capturas-reais/historia-piu-2026-12-26/`.
  3DS sem captura do final (harness).
- Falta: história/final de Mushi, Sombra, Rafael, Gil, Jão, PV;
  triplo desenhado aprovado, voz gravada, foto do Jhonatan, vereditos,
  aparelho real. Está em 60%, faltam 40%, gate fechado, nada subido.
