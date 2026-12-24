# Auditoria hitbox/narrador/cards — 2026-12-23 (local, sem subir, NÃO pronto)

Versões auditadas: Mobile 0.181.0→**0.182.0**, 3DS **0.177.0** (sem mexer),
R36S 2.74.0→**2.75.0**. Caixas são compartilhadas pelos 12 (Darkness, Batuta,
Nuscas, Piu, Mushi, Alex, Sombra, Jão, Jhonatan, Rafael, Gil, PV) com exceções
abaixo, então a matriz todos-contra-todos colapsa em: conexão máxima
centro-a-centro = frente da hitbox + frente da hurtbox do defensor;
distância mínima = pushbox. Px absolutos não são comparáveis entre telas;
% do palco é a régua comum.

## Tabela (frente/conexão/push; % = conexão/largura do palco)

| medida | Mobile (palco 960) | 3DS (palco 400) | R36S (palco 640) |
|---|---|---|---|
| hurt em pé L×A | 106×341 (frente +53) | 38×~140 (frente +19; Batuta 35,2) | 64×204 (frente +32) |
| hurt agachado topo | 269 | ~100–112 | 160 |
| hurt caído | 196×72 (×1,18 larg.) | ~64×26 | 128×44 |
| push mínima | 96 (10,0% palco) | 44 (11,0%) | 54 (8,4%) |
| soco frente→conecta | 153→206 (21,4%) | 58→77 (19,3%) | 98→130 (20,3%) |
| chute frente→conecta | 147→200 (20,8%) | 60→79 (19,8%) | 110→142 (22,2%) |
| especial frente→conecta | 166→219 (22,8%) | 58→77 (projetil p/ vários) | 90–128→122–160 por lutador |
| garra Darkness | 163→216 (22,5%) | 60/58/54→79/77/73 | 112/116/120→144/148/152 |
| Rafael soco/chute | 179/172→232/225 (24,1/23,5%) | igual aos outros | igual nos normais (especial 128) |
| faixa Y soco (% hurt A) | 66–86% | 61–81% | 57–79% |
| faixa Y chute | 59–82% (alto) | 26–46% (baixo, intencional) | 49–92% |

## Divergências achadas

1. **Mobile: alcance da CPU ignorava o dx do quadro ativo** (+22,1 soco,
   +17,9 chute via caixaMundo dx×1,38). A auditoria de 2026-12-22 citou
   frente 131/conecta 184; o real é 153/206. CPU defendia/decidia ~20px
   tarde. **Corrigido em 0.182.0** só na leitura (`alcanceCorpoACorpo`,
   incl. Rafael ×1,20 real e garra); caixa/dano/frame data intactos.
2. **Rafael membros longos só no Mobile** (+20% normais). 3DS/R36S normais
   iguais. Igualar muda balanceamento — **não mexido, decisão do Guigo**.
3. **Batuta hurt 7,4% mais estreita só no 3DS** (35,2 vs 38; push igual
   pelo clamp 22). Comentário diz acompanhar sprite ×0,88. Não mexido.
4. **Garra do Darkness mais curta no 3DS**, principalmente etapa 3
   (conecta 73 = 18,3% palco vs 22,5% Mobile / 23,8% R36S). Não mexido
   (balanceamento).
5. **Chute do 3DS é baixo** (faixa 26–46%) e classificado alto p/ defesa;
   Mobile/R36S alto. Registrado como intencional na auditoria anterior.
6. Push mínima proporcional maior no 3DS (11,0%) e menor no R36S (8,4%).

## Narrador de combo (3 entediado / 5 entusiasmado / 7+ muito empolgado)

- Mobile: TTS pt-BR do Android (**não é voz gravada**), pitch/rate
  0,72/0,92 → 0,82/1,04 → 0,98+/1,14+ subindo por marco (7/10/13).
  Faltava a pontuação na frase/HUD: **corrigido em 0.182.0**
  ("..." / "!" / "!!" / "!!!", igual às irmãs).
- 3DS: chamada **sintetizada** própria por marco (3 notas graves descendo
  fracas; 5 subindo; 7+ 4 notas rápidas agudas+sino), texto com pontuação
  crescente. Sem voz.
- R36S: chamada **sintetizada** idem (330→247Hz baixo; 587→880;
  784+ subindo a cada marco), texto idem. Sem voz.
- Marcos uma vez por combo nas três; PvP convidado ouve no 3DS/Mobile.

## Cards que giram

Molde igual nas três: frente só personagem na cor do tema, verso com
nome/estilo/nome real/apelido/vida-golpes/golpes/super/história, giro
scaleX=|cos| trocando no meio, bloqueado silhueta+??? sem spoiler,
libera zerando o Arcade com o personagem. **Gap honesto: a frente é o
sprite idle do jogo ampliado nas três — não é ilustração nova nível
folha fiel que o Guigo pediu; isso exige arte aprovada por ele, não
inventado aqui.** Melhorado dentro do existente: R36S ganhou halo+
sombra procedural atrás do personagem (2.75.0), igual Mobile/3DS.
Diferenças restantes: galeria Mobile sprite inteiro, 3DS retrato
100×100 na grade, R36S card único + miniaturas; selo "visual
provisório" na frente só no R36S (Mobile/3DS avisam no verso).

## Testes host

- `tools/testar_auditoria_hitbox_narrador_cards_2026_12_23.py`: 18/18.
- Testes existentes de hitbox/cards e headless R36S: ver relatório da leva.
- Sem compilação APK/3DS nem teste em aparelho nesta leva; nada subido.
