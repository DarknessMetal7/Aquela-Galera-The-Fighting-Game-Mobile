# História/final do Nuscas — 24 poses de cena (2026-12-26)

Rodada local, sem subir/CI (decisão do Guigo: continuar local).
Versões: Mobile 0.274.0/code337, 3DS 0.250.0, R36S 2.151.0.
Progresso honesto mantido: está em 60%, faltam 40%, gate fechado.

## O que entrou
- 4 folhas novas (chroma magenta, grade 3×2) da folha D aprovada do
  Nuscas, conferidas uma a uma, nenhuma descartada:
  `opcoes/nuscas-historia-2026-12-26/folhas/`. Cabelo cacheado preto,
  barba, camiseta verde-oliva, cargo preta, magro; sem casaco, touca,
  computador nem janela de erro. Folha gerada das referências
  aprovadas — não é desenho à mão literal, sem aprovação do Guigo.
- 24 poses `hn_*`: início 6, rival 6, penúltimo 6, chefão/final 6
  (inclui samambaia_prep_cena com folhas de samambaia, comemoração e
  alívio). Nuscas: 72 → 96 poses novas distintas; sprites Mobile
  582 → 606 (zip novo `sprites-nuscas-parte7.zip`, workflow 61
  partes / 5.923 sprites).
- Aplicadas nas três nos mesmos pontos do Darkness/Batuta: clip de
  cena 24×15 ticks no início/interlúdio/final, gates de cena
  estendidos ao idx 2, textos existentes intactos, nenhuma fala nova.
- 3DS: imagem nos slots derivados livres f30–f59/f159–f168 (trava
  triplo/triplo2), gfx.zip 1.962 entradas, sha256
  eecc24957abc5a795f973ea3907ac808024efbaed512a758f61db423a41778db.
- R36S: imagem em meios/variantes livres (187 PNG), cenas de captura
  host 25/26, LARG_POSE_LARGA 226 → 227 entradas.
- Sombra sem duplicar (lê a pasta do copiado); Jhonatan fora.

## Testes host
- Frente: `testar_historia_nuscas.py` 100 checks, TUDO OK.
- Mobile Cenas11HostTest: BUILD SUCCESSFUL (11 lutadores).
- Mobile comprovação Robolectric: BUILD SUCCESSFUL, zera Arcade 3×,
  log sem ERRO (`comprovacao/`).
- 3DS check_syntax OK, remontar_gfx exit 0, comprovação exit 0.
- R36S `make teste`: TESTE HEADLESS OK.

## Capturas reais host conferidas
- Mobile `capturas-reais/historia-nuscas-2026-12-26/`:
  historia-nuscas-inicio.png (cabeça baixa respirando),
  historia-nuscas-final-turma.png (cena 2/4, braços cruzados no
  centro, fala existente). contato-nuscas-hn-aplicadas.png é contato
  das 24 aplicadas, não captura.
- R36S `capturas-reais/historia-nuscas-2026-12-26/`: início (mão no
  peito) e final (centro, fala existente; turma parcial é o desenho
  atual da cena R36S).
- 3DS sem captura do final (harness não zera) — declarado.

## Falta
História/final de Alex, Piu, Mushi, Sombra, Rafael, Gil, Jão, PV;
triplo desenhado integral aprovado um a um; voz gravada; foto boa do
Jhonatan; vereditos do Guigo; aparelho real; subir só quando ele
mandar.
