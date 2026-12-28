# Auditoria intro/história/final — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema auditado: intro/história/final nas três versões
(intro aparece e pula, título visível, história ao escolher e após
cada adversário, final ao zerar, card/Sombra, sem travar nem texto
cortado).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (nas três)

- As listas de quem usa a **cena de história própria do campeão no
  final** divergiam entre cenas/versões, embora a cena exista pros 11:
  - Mobile cena 1 (Usina/chefão caído): faltava o **Sombra (6)**;
  - 3DS cena 1: faltava o **PV (11)**;
  - R36S cenas 2/3 (turma na praça): faltavam **Jão (6), Gil (9) e
    PV (10)**.
  Nesses casos o campeão caía no clip de vitória reciclado em vez da
  cena própria (início/rival/penúltimo/chefão-final) que as outras
  cenas/versões já usavam. Correção: completar as três listas
  (2 ocorrências em cada arquivo: clip + deslocamento de tempo).
  Interlúdio com o chefão como próximo segue entrada/idle trevas de
  propósito (declarado no R36S), igual nas três — não mexido.
- Versões: **Mobile 0.349.0/code412 → 0.350.0/code413**,
  **3DS 0.337.0 → 0.338.0**, **R36S 2.229.0 → 2.230.0**
  (154 pinos internos do R36S trocados; READMEs das três atualizados).

## Auditado limpo (sem defeito provado)

- Intro Mobile: MP4 15s em res/raw, superfície por cima do Canvas,
  pula com toque/tecla/voltar, vigia de 4s cai na intro desenhada se
  não preparar; desenhada 10,6s, show lotado, Alex agride o Mushi,
  câmera sobe, logo/título da lua, TOQUE OU APERTE START, nada
  escrito no canto. 3DS intro do motor 636f (10,6s) pula em qualquer
  botão; R36S título em 575f, A avança/B pula, sem escrito no canto.
- História: início 6s/360f ao escolher no Arcade e interlúdio
  4s/240f após cada adversário vencido nas três, toque/A começa e
  B/PULAR pula pra luta com guarda curta, cena própria dos 11.
- Final: 4 cenas (Mobile/3DS 5/6/5/4,5s; R36S total 1230f), avança
  com toque/A, pula pro ending/tela FINAL, autosave armado ao zerar/
  ver o final (card/Sombra já auditados na rodada save/Sombra).
- Textos de história/final cabem nos painéis/legenda (maior linha
  ≤48 chars) e nas capturas reais, sem corte.

## Evidência (host, não é aparelho)

- `testar_auditoria_intro_historia_final.py` (nesta pasta): antes da
  correção FALHAS 3 (uma lista por versão); depois, 16/16 OK.
- Mobile captura real Robolectric `Cenas11HostTest` BUILD SUCCESSFUL
  em `capturas-reais/auditoria-intro-historia-final-2026-12-27/`
  (11 lutadores, história/interlúdio/cutscene/ending animando; intro
  desenhada e final do Sombra conferidos visualmente). Reprodução do
  MP4 no Redmi continua pendente — não é aparelho.
- 3DS `tools/check_syntax.sh`: OK (exit 0). R36S `make teste`
  headless: TESTE HEADLESS: OK (exit 0).
- Backups pré-correção nesta pasta (Mobile/3DS/R36S).

## Próximo sistema

Som/narrador ou controles/pause, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
