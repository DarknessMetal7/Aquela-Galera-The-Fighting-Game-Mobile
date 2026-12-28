# Cenários Praça da Roldão + Sala de Prática — 2026-12-26 (madrugada)

Estado honesto: **60%, faltam 40%**; não pronto, não igual ao
vídeo, gate fechado. Jhonatan fora do jogável. Bump local
coerente: **Mobile 0.261.0/code324 → 0.262.0/code325,
3DS 0.237.0 → 0.238.0, R36S 2.138.0 → 2.139.0**.
**Nada subido ao GitHub, sem CI.** Só desenho/asset de
cenário: gameplay, hitboxes, ticks, posições, dano, save e
sprites intactos; tamanho do lutador no Mobile não mexido.

## Fundos gerados (assets nossos, originais)

- Praça da Roldão: `gerados/media-generation-original-2d-arcade-fighting-ga-0-0edb8289-a77d-480b-8ea4-9a8939583f70.webp`
  (1920x1088, 1 geração, 0 descartes — conferido visualmente:
  coreto central com luz âmbar, torre do relógio à esquerda
  sem números/texto, fonte à esquerda, barraca de churrasco
  listrada à direita sem letreiro, lua crescente, chão de
  pedra com medalhão e poças refletindo os postes; nenhum
  texto, nenhuma pessoa).
- Sala de Prática: `gerados/media-generation-original-2d-arcade-fighting-ga-0-043c4979-bee2-4ade-bcb0-b7147341e32f.webp`
  (1920x1088, 1 geração, 0 descartes — espelho grande central
  refletindo luar, janelas altas com lua crescente, sacos de
  pancada nas laterais, estante de pesos, suporte de armas
  de madeira, ventilador de parede, tatame azul/vermelho com
  reflexo das luminárias; nenhum texto, nenhuma pessoa).
  Sai a cidade roxa chapada que era a "Prática" no
  Mobile/3DS; a identidade segue a sala que o R36S já tinha
  por código (espelho/sacos/tatame).
- Masters tratados (brilho +5%, cor +4%):
  `praca-master-1920.png`, `pratica-master-1920.png`.
- Derivados paleta P: `praca-960x540.png` (313.705 B),
  `praca-448x252.png` (80.368 B), `pratica-960x540.png`
  (304.942 B), `pratica-448x252.png` (74.054 B).
- Backups dos fundos antigos, partes do gfx.zip e fontes:
  `backups/` (mobile-treino/terror-antes,
  3ds-cenario_treino/terror-antes, cenarios.t3s-antes,
  gfx.zip.parte1/2-antes, MainActivity/3ds-main/r36s-main
  -antes, os 2 testes vermelhos -antes).

## Aplicado nas três versões (mesmo visual, controle à parte)

- **Mobile:** `cenarios/praca.png` novo e `cenarios/treino.png`
  substituído (960x540 P). Praça deixa de ser só código
  (`obterCenario` carrega praca.png; `desenharPracaLuta`
  vira reserva se o asset faltar). Zoom 1,04 e véu leve
  (38) igual à Usina nos dois fundos novos; matriz de cor
  leve (sem véu chapado); luz da Prática vira luar frio e o
  pulso do piso vira filete frio no tatame. Cordões da
  Praça reancorados nos postes/coreto pintados; vagalumes/
  folhas mantidos. Workflow confere `cenarios/praca.png`.
- **3DS:** `gfx/cenario_praca.png` novo no atlas de cenários
  (4 imagens, `ATLAS_CENARIOS_N` 3→4, Praça = imagem 3) e
  `gfx/cenario_treino.png` substituído (448x252 P). Zoom
  1,04, véu/halo/vinheta leves nos fundos novos (Terror
  segue pesado). Camada viva nova da Praça sobre o fundo:
  plateia atrás da grade vibrando, vagalumes e folhas (sem
  faixa/banda de código duplicando o coreto pintado); palco
  por código vira reserva. Prática: scanline/anéis/pilares
  holográficos recuam e esfriam sobre o dojo pintado.
- **R36S:** era 100% código nos dois. Agora carrega os
  mesmos PNGs em `gamedata/cenarios/praca.png` e
  `treino.png` (960x540 P, dentro dos tetos do loader),
  desenhados 704x396 ancorados no rodapé com parallax leve
  (método da Usina); por cima só camadas vivas (plateia da
  grade + vagalumes na Praça; poeira na luz + brilho das
  luminárias na Prática). Procedural antigo de cada uma
  fica como reserva se o PNG faltar. Véu da luz de cena
  leve nos fundos pintados (Terror segue 58). Cenas de
  captura real 18/19/20 (Praça/Prática/Terror) adicionadas
  só ao harness de captura, sem gameplay.

## Corredor do Terror (chefão Sombra)

Conferido nas três versões com captura real e **mantido sem
redesenho**: fundo já tem profundidade (corredor escuro,
janela com lua, névoa baixa, piso com reflexo frio), HUD
legível, nome do cenário no HUD, sem letreiro competindo.
Nenhum defeito claro achado; asset/código do Terror
intactos nesta rodada.

## Empacotamento

- 3DS `gfx.zip` remontado de `gfx/`: **1962 entradas**
  (era 1961, +cenario_praca), testzip limpo, 30.619.683 B,
  sha256 `97059e7630013201b8929b5753c304915c9049af7bb0f87d2d8012c325524c8b`;
  partes regeradas (15.309.841 + 15.309.842 B), pinos de
  `tools/remontar_gfx.py` e comentário do workflow
  atualizados.
- Mobile: assets soltos no repo (workflow confere os 4
  cenários + logo); partes/contagens de sprites intactas
  (56 partes / 5.635 sprites).
- R36S: workflow copia `gamedata/` inteiro — praca/treino
  entram sem contagem nova. Pinos `strcmp(VERSAO,...)`
  154 trocados para 2.139.0.

## Testes vermelhos antigos resolvidos

- `3ds/tools/test_cenarios_usina.py` e
  `mobile/tools/testar_cenarios_usina_viva_v50.py` estavam
  vermelhos por obsolescência (pinos 0.162.0/0.50.0 e
  elementos removidos de propósito em 2026-12-22: plateia
  das tribos/caneca/caixas/equalizador/confete/giroflex).
  Asserções atualizadas para a forma atual com justificativa
  no cabeçalho de cada teste (mesma intenção: orçamento de
  primitivas, determinismo, elementos vivos, paleta,
  parallax, CHAO, gfx atual). **Exit 0 nos dois.** Não era
  defeito do jogo.

## Capturas reais host antes/depois (conferidas visualmente)

- Mobile: `mobile/capturas-reais/cenarios-2026-12-26/`
  (antes/depois praca e pratica; antes terror).
- 3DS: `3ds/capturas-reais/cenarios-2026-12-26/`
  (antes/depois praca e pratica via opção real no save
  host; terror na luta do chefão da comprovação).
- R36S: `r36s-ports/aquela-galera/capturas-reais/cenarios-2026-12-26/`
  (antes/depois praca/pratica/terror, cenas 18/19/20).
- Conferido: HUD legível, nome do cenário no HUD,
  lutadores proporcionais, sem caixa preta, sem letreiro
  competindo; plateia/cordões/vagalumes vivos por cima.

## Testes host (exit codes)

- `testar_cenarios_2026_12_26.py` (nesta pasta): exit 0
  (assets/formatos, mesmo asset Mobile=R36S, atlas 4,
  gfx.zip 1962/sha/partes, workflow, versoes).
- Gate host `tools/testar_gate_host_2026_12_26.py`: exit 0.
- HUD `docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`:
  exit 0 (20/20). Usina `tools/usina-2026-12-26/
  testar_usina_2026_12_26.py`: exit 0 (pinos gfx novos).
- Os 2 vermelhos antigos atualizados: exit 0 nos dois.
- Levas recentes Mobile (triplo2/2-batuta/3/3-batuta/
  4-darkness/4-batuta): exit 0 as seis (pinos de versao e
  janela do README atualizados).
- Paridades 3DS (triplo2/2-batuta/3/3-batuta/4/4-batuta):
  exit 0 as seis (gfx 1962, janela do README).
- Paridades R36S (idem): exit 0 as seis.
- 3DS `tools/remontar_gfx.py`: exit 0; `tools/check_syntax.sh`:
  exit 0.
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade
  3x, Robolectric): exit 0, BUILD SUCCESSFUL.
- 3DS `tools/captura-real/comprovacao.sh` (zera 3x +
  reabrir, foto do Terror na luta do chefao via
  COMPROVACAO_CAPTURA_TERROR): exit 0. Correcao de harness:
  `capturar.sh`/`comprovacao.sh` ganharam
  `-I"$RAIZ/tools/stubs"` (audio.c nao recompilava sem o
  stub do narrador quando harness.c mudava).
- R36S `make teste CFLAGS=-O0`: exit 0 (TESTE HEADLESS OK,
  zera 3x). Regressao minha corrigida: a metrica interna
  de lote (retangulos/chamadas > 2) caiu pra ~1,97 porque
  os fundos pintados trocam retangulos procedurais em lote
  por 1 textura; alfa fixo nos vagalumes/poeira (lote) e
  teto da metrica ajustado pra 1,9 com justificativa no
  codigo — menos desenho, nao mais.

## Ressalvas honestas

- Host apenas; aparelho real e veredito do Guigo pendentes.
- Fundos pintados novos ainda não são "igual ao vídeo"
  (60%/40%); coreto/torre/fonte/barraca e espelho/sacos
  são pintura estática com camadas vivas por cima, não
  animação quadro a quadro do cenário.
- R36S: faixa escura no topo (imagem ancorada no rodapé,
  método da Usina) e cordões da luz de cena no alto do céu
  da Praça; plateia da grade é silhueta em blocos.
- Mobile: lutador segue grande (~62–67% da tela) — decisão
  pendente do Guigo, não mexido.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na
ordem das versões):

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/assets/cenarios/praca.png` (novo) e
   `app/src/main/assets/cenarios/treino.png` (novo fundo)
2. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
3. `app/build.gradle.kts` (0.262.0/325)
4. `tools/testar_cenarios_usina_viva_v50.py` (atualizado),
   testes das levas com pinos de versão atualizados,
   `tools/usina-2026-12-26/testar_usina_2026_12_26.py`,
   `tools/captura-real/app/src/test/.../CapturaRealTest.kt`
   (harness Terror)
5. `README.md` e, se quiser registro,
   `tools/cenarios-2026-12-26/` (scripts + manifestos, sem
   `backups/` grandes) e `capturas-reais/cenarios-2026-12-26/`
6. `.github/workflows/build.yml` (confere praca.png) — por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.238.0), `gfx/cenarios.t3s`
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe; já contém praca/treino novos) e
   `tools/remontar_gfx.py`
3. `tools/test_cenarios_usina.py` (atualizado), testes de
   paridade com pinos atualizados,
   `tools/captura-real/harness.c` + `comprovacao.c`
   (harness Terror), `README.md`, capturas em
   `capturas-reais/cenarios-2026-12-26/`
4. `.github/workflows/build.yml` (tamanho/contagem) — por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.139.0, pinos, fundos PNG, cenas 18–20)
2. `gamedata/cenarios/praca.png`, `gamedata/cenarios/treino.png`
3. Testes de paridade com pinos atualizados, `README.md`,
   capturas em `capturas-reais/cenarios-2026-12-26/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só
então chamar o Guigo pra testar (celular primeiro,
desinstalar antigo/instalar novo; depois 3DS/R36S). Verde
não é pronto nem igual ao vídeo.
