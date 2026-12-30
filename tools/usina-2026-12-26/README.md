# Usina do Metal — fundo novo 2026-12-26 (madrugada)

Estado honesto: 60%, faltam 40%; não pronto, não igual ao vídeo.
Sem bump (Mobile 0.259.0/code322, 3DS 0.235.0, R36S 2.136.0),
nada subido, sem CI. Jhonatan fora. Só cenário/overlay de desenho;
gameplay/hitbox/posições/ticks/dano/save e sprites intactos.

## Fundo gerado (asset nosso, original)

- Gerado: `gerados/media-generation-original-2d-arcade-fighting-ga-0-72f0a560-bbdd-4362-b1d4-14ae642bb344.webp`
  (1920x1088, 1 geração, 0 descartes — conferido visualmente:
  letreiro pequeno "USINA DO METAL" correto e integrado à parede,
  sem OPEN/CERVEJA, sem personagens no palco).
- Master tratado (brilho +7%, cor +5%): `usina-master-1920.png`.
- Profundidade: prateleiras de garrafas âmbar desfocadas atrás,
  balcão de madeira no meio com reflexo quente, piso de madeira
  escura com reflexo âmbar na frente; luz âmbar dominante, roxo
  só filete neon sob o balcão; plateia genérica pequena e escura
  nas laterais atrás do balcão.
- Derivados paleta P (formato de sempre): `usina-960x540.png`
  (428.815 B) e `usina-448x252.png` (101.533 B).
- Backups do fundo antigo e das partes do gfx.zip: `backups/`
  (mobile-bar-antes, 3ds-cenario_bar-antes, r36s-main-antes,
  3ds-gfx.zip.parte1/2-antes).

## Aplicado nas três versões

- Mobile: `app/src/main/assets/cenarios/bar.png` substituído
  (960x540 P). Overlay: véu da Usina 62→38 (borda 14→8) e
  escurecimento do piso 120→70 pra não apagar o reflexo novo.
  Guindaste recuado/plateia silhueta/barris/feixes mantidos.
- 3DS: `gfx/cenario_bar.png` substituído (448x252 P, atlas
  cenarios.t3s rgba5551 igual). Overlay: banho roxo lateral
  pulso→pulso/2 e reflexo do piso 150→92 (âmbar, roxo só acento).
  Fornalhas/lâmpadas/grade de plateia mantidos.
- R36S: era 100% código (exterior roxo + estantes/letreiros de
  código em desenhaLuzCena). Agora carrega o mesmo PNG em
  `gamedata/cenarios/bar.png` (960x540 P, dentro dos tetos do
  loader) desenhado 704x396 ancorado no rodapé com parallax leve;
  por cima só camadas vivas (guindaste, feixes, plateia genérica
  em silhueta quente escura, barris, brasas, reflexo do piso).
  desenhaLuzCena da Usina vira só luz quente/reflexo (sem estante
  de garrafas, balcão, OPEN/CERVEJA/USINA gigantes, arcos ou
  luminárias de código duplicando o fundo pintado). Exterior
  procedural antigo fica como reserva se o PNG faltar.
  Correção achada na captura: torre do guindaste herdava o âmbar
  das luzes (barra amarela sólida) — agora escura.

## Empacotamento

- 3DS gfx.zip remontado com o cenario_bar novo: 1961 entradas
  (contagem igual), testzip limpo, 30.549.983 B,
  sha256 47970af9e784acd2daab0f863752500afafe51d24b294d2120fb2ba02929d897;
  partes regeradas (15.274.992 + 15.274.991 B) e pinos de
  `tools/remontar_gfx.py` atualizados; comentário de tamanho no
  workflow atualizado. Workflow/contagens não mudam.
- R36S: workflow copia `gamedata/` inteiro — bar.png entra sem
  contagem nova (contagens são de sprites). Mobile: asset comum.

## Capturas reais host antes/depois

- Mobile: `mobile/capturas-reais/usina-2026-12-26/`
  (antes = captura 0.259 triplo3; depois = captura-real cenário 2).
- 3DS: `3ds/capturas-reais/usina-2026-12-26/`
  (antes = captura-3ds-pos da comparação HUD; depois = capturar.sh).
- R36S: `r36s-ports/aquela-galera/capturas-reais/usina-2026-12-26/`
  (antes = captura-r36s-pos; depois = make captura-real).
- Conferido: HUD legível, nome BATUTA sem corrente por cima,
  lutadores proporcionais, sem caixa preta, sem letreiro gigante.

## Testes host

- `testar_usina_2026_12_26.py` (nesta pasta): 15/15, exit 0.
- `docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`:
  20/20, exit 0.
- `3ds/tools/remontar_gfx.py`: exit 0.
- Pré-existentes velhos (não desta rodada, pinos de versão
  0.162.0/0.50.0 e elementos removidos em 2026-12-22):
  `3ds/tools/test_cenarios_usina.py` exit 1,
  `mobile/tools/testar_cenarios_usina_viva_v50.py` exit 1.

## Ressalvas

- Host apenas; aparelho real e veredito do Guigo pendentes.
- Fundo pintado novo ainda não é "igual ao vídeo" (60%/40%).
- R36S plateia segue blocos pixel (silhueta escura) sobre fundo
  pintado; 3DS mantém fornalhas/tubos neon laterais do overlay.
