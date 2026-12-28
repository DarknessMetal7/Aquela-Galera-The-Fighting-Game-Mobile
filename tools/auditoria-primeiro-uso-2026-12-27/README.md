# Auditoria primeiro uso/abertura — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: primeiro uso/abertura nas três
versões (sem save, sem permissão/storage, tela inicial,
intro pulável, sem travar nem tela preta).
**Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Resultado: limpo, nenhum defeito provado, nenhum bump

Mobile **0.373.0/code436**, 3DS **0.354.0**, R36S **2.243.0**
inalterados.

## Auditado limpo (com evidência em host)

- **Sem permissão na abertura (Mobile):** manifest sem
  permissão de storage/mídia; `requestPermissions` só nos
  dois pedidos do PvP (Wi-Fi Direct/Bluetooth), chamados só
  do fluxo PvP — abrir e jogar não pede nada. Save em
  SharedPreferences privado; log externo opcional com
  espelho interno e escrita que nunca lança (sem storage
  externo o jogo abre igual).
- **Sem save = padrão igual nas três:** tempo 60,
  dificuldade Normal, som/música ligados, cenário Usina do
  Metal (ids próprios de cada versão), slot 1, zeradas 0
  (Sombra bloqueado), cards nenhum. 3DS sem SD e R36S sem
  config/placar/treino: loaders retornam no padrão, log
  sem escrita segue o jogo, áudio sem dspfirm/driver abre
  mudo.
- **Tela inicial sem tela preta:** Mobile tema escuro
  `#0B0614` desde o 1º quadro, vídeo da intro por cima do
  Canvas com o JogoView invisível, vigia de 4s sem preparar
  (ou erro do vídeo) cai na intro desenhada, fim cai no
  título, falha de construção abre a TelaErroView com o
  caminho do log em vez de fechar. 3DS splash→intro→título
  e R36S intro→título desenhados pelo motor; vídeo/SDL/
  janela/renderer falhando mostram erro visível e saem
  limpo (R36S com fallback de renderer software).
- **Intro pulável e anda sozinha:** Mobile toque (carência
  350ms), START/Enter/espaço/A/B e voltar pulam o vídeo;
  desenhada 10,6s. 3DS qualquer botão pula splash (170f) e
  intro (636f); sem tocar chega ao título em 807 quadros
  (~13,5s, simulado). R36S A avança/B pula pro menu; título
  em 575 quadros (~9,6s, simulado), depois attract ocioso.
- **Pausa/retoma na intro (Mobile, simulado do fonte):**
  pausar tocando retoma tocando; pausar antes de preparar
  deixa a vigia cair na intro desenhada — sem travar em
  tela preta nos dois caminhos.

## Evidência (host, não é aparelho)

- `testar_auditoria_primeiro_uso.py` (nesta pasta):
  **42/42 OK, FALHAS 0** (permissões, defaults das três,
  timers simulados, guardas de storage/áudio/vídeo).
- R36S `make teste` headless: **TESTE HEADLESS: OK**
  (exit 0).
- 3DS `tools/check_syntax.sh`: OK (exit 0; warnings
  antigos de stubs).
- Capturas reais host R36S (SDL2 dummy+software, cena 1):
  `r36s-ports/aquela-galera/capturas-reais/auditoria-primeiro-uso-2026-12-27/intro-show-quadro119.png`
  (show da intro, turma nomeada, sem caixa preta) e
  `intro-titulo-quadro599.png` (logo/título visível,
  "SEM APERTAR NADA, ENTRA A DEMONSTRAÇÃO CPU X CPU").
  Conferidas visualmente.
- Mobile sem gradlew local: compilação só no CI quando o
  Guigo mandar subir; reprodução do MP4 no Redmi continua
  pendente — não é aparelho.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
