# Auditoria anúncios/textos da luta + música por cenário — 2026-12-27

Local, sem subir, sem CI, não pronto. **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos (9 falhas antes → 0 depois)

Teste: `testar_auditoria_anuncios_musica_cenario.py` (30 checagens,
geometria das fontes reais de cada versão).

1. **Anúncio grande cortava no R36S** — tamanho fixo 4 (K.O. 6) numa
   tela de 640px com `textoLarg = n*6*s - s`: "SOMBRA DESBLOQUEADA!
   FICHA LIBERADA!" media 860px, "SOMBRA LIBERADA (SEM SALVAR NO
   CARTÃO)" 908px, "GRAVANDO: VOCÊ CONTROLA O BONECO!" 788px e ficha
   longa de time até 1028px — cortava dos dois lados. Correção:
   tamanho desce pela largura até caber em 600px (K.O. segue 6,
   curto segue 4, "PENÚLTIMA LUTA: DARKNESS!" segue 4 com 596px).
   Pinos de versão do teste interno atualizados (154).
2. **Combo grande cortava no Mobile** — "7 GOLPES!!"/"10 GOLPES!!!"
   centrado em cx 168/792 com pop+emoção (escala até ~1,5) passava
   da borda. Correção: teto de escala pela largura medida
   (`measureText`, 324px = 2*168 − margem); fonte estreita não
   encolhe, só o que estourava assenta. Frase falada intacta.

3DS intocado nesta rodada (anúncios/combo já cabiam: PRIMEIRO
GOLPE tam40–48 centrado, K.O./TEMPO tam54, frase do combo
tam27–30 na faixa de 380).

## Auditado limpo

- PRIMEIRO GOLPE/K.O./combo legíveis sem corte nas três depois da
  correção; anúncio central Mobile por comprimento (>24 tam40,
  11–24 tam54, ≤10 tam84, com pop) cabe em 960; um aviso por vez
  no R36S (`avisoHudPermitido`), sem texto do que o Sombra copiou
  nas três.
- Música por cenário: tema certo em cada palco nas três (Mobile
  cenario 1 Prática/2 Usina/3 Terror/4 Praça = tema; 3DS IDs
  1 Usina/2 Terror/3 Prática/4 Praça = enum de música; R36S
  0 Usina/1 Praça/2 Prática/3 Terror com tabelas raiz/riff/gate
  próprias), menu fora da luta, splash em silêncio no Mobile.
- Sem duplicar: Mobile guarda tema igual + para antes de tocar +
  geração anti-corrida na thread; 3DS um canal NDSP, limpa antes
  de enfileirar e guarda tema igual; R36S gerador único no
  callback, tema troca no sequenciador sem segunda voz. Ambiente:
  vento no Terror e murmúrio de plateia com teto no R36S.

## Testes e capturas (host, não aparelho)

- `testar_auditoria_anuncios_musica_cenario.py`: 9 falhas antes,
  **30/30 OK** depois.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes, árvore
  intocada).
- R36S `make teste` headless: **TESTE HEADLESS: OK** (exit 0,
  após atualizar os 154 pinos de versão).
- Capturas reais host conferidas (motor R36S, SDL dummy/software,
  PRIMEIRO GOLPE legível sem corte, HUD/retratos ok):
  `r36s-ports/aquela-galera/capturas-reais/auditoria-anuncios-musica-cenario-2026-12-27/captura-real-r36s-2.240-darkness-batuta-usina.png`
  (quadro 32) e `...-usina-f89.png` (quadro 89, congelada do
  super "GARRAS DO ECLIPSE!" sem corte). Cópia da primeira no
  pacote Projetos. Captura Mobile nova não gerada (sem Gradle/SDK
  no host); prova do combo Mobile é geométrica no teste.
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.369.0.kt.bak`,
  `main-r36s-antes-2.239.0.c.bak`.

## Versões locais

Mobile **0.370.0/code433**, 3DS **0.350.0** (intocado), R36S
**2.240.0**. READMEs Mobile/R36S atualizados; pacote Projetos
atualizado, **não aplicado**.

Próximo sistema sugerido: HUD/energia/timer ou entrada/controles
(SOCD/buffer) em profundidade.
