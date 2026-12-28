# Auditoria acessibilidade/opções — 2026-12-27 (local, sem subir)

Está em 65%, faltam 35%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- **Defeito provado** (`testar_auditoria_acessibilidade_opcoes.py`,
  8 falhas antes): a opção Flashes Reduzidos/Desligados não
  cobria tudo que pisca. Título/intro/pontuações piscavam nas
  três versões, o flash vermelho da intro e o desenho reserva
  (piscando a 28Hz) do Mobile ignoravam a escala, a luz de
  aviso do guindaste piscava cheia e, no 3DS, o flash branco
  do sprite era força cheia (0,75) no Reduzido — só o clarão
  de tela reduzia.
- **Correção nas três**: fora do Normal, título/intro/
  pontuações ficam firmes (igual HUD), flash da intro e halo
  do guindaste escalam 35%/0, desenho reserva não pisca,
  letreiro/luz dos cenários reserva firmes e o sprite do 3DS
  usa `0,75*escalaFlashAcess()` (35% no Reduzido, 0 no
  Desligado), igual Mobile/R36S. Só desenho: ticks, hitbox,
  dano, save e replay intactos.
- **Auditado limpo**: persistência e clamp/faixa de todas as
  opções (Mobile SharedPreferences por chave isolada, 3DS
  RFAC1 atômico com checksum, R36S config.txt clamp), tamanho
  dos botões de toque escala desenho+área juntos (40×escala),
  dificuldade 0..3, som/música ligam/desligam na hora,
  tremor 35%/0, contraste/indicadores no HUD e nenhuma
  opção morta nas três. Sem opção de tamanho de texto —
  texto fixo legível, não é opção quebrada.
- **Versões locais**: Mobile 0.355.0/code418, 3DS 0.339.0,
  R36S 2.232.0 (154 pinos de versão do teste interno
  atualizados).
- **Testes host** (não é aparelho): frente FALHAS 0; 3DS
  `tools/check_syntax.sh` OK; R36S `make teste` headless OK
  (acessibilidade 1.53.0 ok 1); Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- **Capturas reais host conferidas**:
  `capturas-reais/auditoria-acessibilidade-opcoes-2026-12-27/`
  (Darkness × Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos
  sem caixa preta, SOCO/CHUTE/ESPECIAL/TAUNT; seleção grade
  11, Sombra bloqueado, Jhonatan fora).
- **Próximo sistema**: desempenho/memória já auditado;
  seguir fila de bugs (ex.: PvP/replay ou controles, um por
  vez). Falta aparelho real e subida em bloco só quando ele
  mandar.
