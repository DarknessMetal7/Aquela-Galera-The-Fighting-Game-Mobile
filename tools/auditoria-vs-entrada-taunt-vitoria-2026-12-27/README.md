# Auditoria VS/entrada/taunt/vitória por personagem — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: tela VS/entrada/taunt/vitória por personagem nas
três versões (nome/retrato/frase batem, sem travar, sem texto
cortado). **Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos

Antes: teste da frente com **60 falhas** (153 checagens). Frase de
taunt só existia em texto no Mobile e só pra 5 lutadores
(Batuta/Nuscas/Piu/Mushi/Alex) — Jão/Rafael/Gil/PV caíam na marca
💢 do Darkness e 3DS/R36S eram mudos no taunt. Frase de vitória só
existia completa no R36S; o 3DS tinha 6 frases próprias diferentes
das irmãs (novos e Sombra sem frase) e o Mobile não mostrava frase
nenhuma no fim da luta. Tela VS do Mobile não tinha o título sob o
nome que o 3DS já tinha, e 3DS/R36S escreviam "PIU POI" sem o
acento do PÓI do Mobile.

Correção — frases canônicas iguais nas três versões, só texto/desenho
(ticks/caixas/dano/save intactos):

- **Taunt dos 10** (Darkness/Sombra solo seguem sem texto nas irmãs,
  marca 💢 só no Mobile; assombrado fala a do estilo copiado):
  Batuta "Death metal punk!", Nuscas "Giro, troco de lado e já
  era!", Piu "Qua-qua! Tô me esforçando, calma!", Mushi "Talento eu
  tenho! Vem que eu projeto, amigo!", Alex "Eu já venci um dragão,
  juro! Podem concordar!", Jão "Diagnosticado. Sem mimimi,
  próximo.", Rafael "Falei que eu ganhava, falei ou não falei?!",
  Gil "No ritmo, sem perder o passo!", PV "Pvoi no talo! Vem que eu
  tô acelerado!". Mobile ganhou as 4 dos novos; 3DS
  (`fraseTauntQuem`, sobre a cabeça, centro preso em 250–710) e R36S
  (`fraseTauntCh`, escala 1, centro preso em 140–500) passaram a
  desenhar a frase na luta.
- **Vitória dos 11** (tabela que já era a do R36S): Darkness "A lua
  viu. A garra decidiu.", Batuta "Barba, peso e Punho Sísmico!",
  Nuscas "Girou, girou e derrubou!", Piu "Qua?! No beat, sempre!",
  Mushi "Judô de verdade não pede licença.", Alex "Some, volta e
  resolve.", Jão "Diagnosticado, sem mimimi!", Rafael "Falei, falei
  e ganhei!", Gil "No ritmo, até o fim!", PV "Pvoi no talo, sem
  freio!", Sombra "A sombra também é da galera." — a dele, sem
  escrever o que copiou. Mobile desenha no fim (quem ficou em campo
  no time/solo e no treino); 3DS trocou a cadeia de 6 frases pela
  tabela `fraseVitoriaQuem` dos 11 (campeão segue "VOCÊ DERROTOU O
  SOMBRA!").
- **VS**: Mobile ganhou o título sob o nome completo igual ao 3DS
  ("O CHEFÃO" pro Sombra); 3DS/R36S "PIU PÓI PANGUA" com acento.
  Nome completo Mobile = 3DS nos 12 defs; no R36S o Piu segue
  encurtado sem "(VICTOR SAGA)" porque o nome inteiro mede 322px e
  o painel do VS tem 264 — declarado, sem corte.
- Versões: **Mobile 0.378.0/code441 → 0.379.0/code442**,
  **3DS 0.358.0 → 0.359.0**, **R36S 2.246.0 → 2.247.0** (pinos
  internos de versão atualizados). Backups das três fontes nesta
  pasta (`*-antes-*`).

## Auditado limpo (sem defeito provado)

- Retrato bate com o lutador nas três: Mobile pasta única por
  lutador (12 pastas distintas, recorte de rosto por pasta), 3DS
  `retratoIdx` confere com a ordem do atlas de retratos (6 antigos +
  novos −1 + Sombra 11), R36S `CHAR_DIR` único e retrato do mesmo
  índice (Sombra = copiado nas trevas com olhos vermelhos).
- Entrada/taunt/vitória: clip próprio dos 11 no Mobile
  (`clipCena` entrada/taunt/vitoria, Jhonatan fora), assinatura
  tick a tick dos 6 + ciclo dos novos no 3DS, clip do personagem-base
  declarado no R36S (`chBaseClip`, sprite/golpe do lutador de
  verdade). Anúncio ROUND/LUTEM nas três, sem travar.
- Texto sem corte: frase de taunt ≤45 caracteres e de vitória ≤33;
  nome do VS no R36S ≤264px do painel (textoLarg escala 2), no
  Mobile/3DS fonte menor acima de 18 caracteres no painel de 380.
- Jhonatan fora das listas ativas/grade; frase dele fica só na
  tabela, nunca exibida.

## Testes (host, não é aparelho)

- `testar_auditoria_vs_entrada_taunt_vitoria.py` (nesta pasta):
  antes **60 falhas**, depois **FALHAS 0** (153 checagens).
- 3DS `tools/check_syntax.sh`: **OK** (avisos de stub pré-existentes).
- R36S `make teste` headless: **TESTE HEADLESS: OK**.
- Mobile captura real Robolectric: ver capturas abaixo.

## Capturas reais host conferidas

- `capturas-reais/auditoria-vs-entrada-taunt-vitoria-2026-12-27/`
  `captura-real-mobile-0.379-darkness-batuta-usina.png` — luta
  Darkness × Batuta na Usina, HUD/retratos/nomes certos.
- `captura-real-mobile-0.379-darkness-batuta-usina-selecao.png` —
  seleção grade 11, retrato/nome batendo, Sombra último bloqueado.
  Host não é aparelho.

## Próximo sistema sugerido

Placar/recordes por personagem, ou intro/história/final por
personagem. Aparelho real e subida em bloco só quando o Guigo mandar.
