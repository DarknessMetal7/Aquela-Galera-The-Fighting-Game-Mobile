# Auditoria menus/opções/ajuda/créditos — 2026-12-27 (local, sem subir)

Está em 65%, faltam 35%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- **Defeitos provados** (`testar_auditoria_menus_opcoes_ajuda_creditos.py`,
  19 falhas antes): a ajuda COMANDOS do Mobile ainda dizia
  "12 JOGÁVEIS" com golpes/SDM/projétil do Jhonatan (fora
  aguardando foto desde 2026-12-25), Sombra copiando os 5
  novos, Sobrevivência fechando "ciclo de 12" e cenário
  Aleatório "alterna Praça/Usina" (velho desde a auditoria
  de cenários). Os CRÉDITOS não nomeavam a turma toda:
  Mobile sem Gil/PV/Sombra, 3DS só originais+Sombra, R36S
  genérico "arte provisória dos novos". Os COMANDOS do 3DS
  listavam o SUPER do Jhonatan (TURNO COMPLETO), omitiam
  Alex/Mushi/Gil e mandavam ver os novos "na tela de baixo"
  (limpa desde a 0.177.0).
- **Correção nas três** (só texto/desenho): ajuda Mobile com
  11 jogáveis (10 + Sombra ao zerar), Jhonatan fora
  aguardando foto, 4 novos, ciclo de 11 e cenário girando
  Praça/Usina/Prática; créditos nomeando Darkness, Batuta,
  Nuscas, Piu, Mushi, Alex, Jão, Rafael Magrão, Gil
  Kurtinho, PV Pvoi, Jonathan aguardando foto e Sombra
  (R36S mantém a linha do port); comandos 3DS com o SUPER
  dos 10 jogáveis e "Novos: fichas no menu". Ticks,
  hitbox, dano, save e replay intactos.
- **Auditado limpo**: menu de 10 itens na mesma ordem nas
  três (gira sem travar), voltar de opções/créditos/comandos
  sem perder opção (Mobile salva na hora e volta menu/luta,
  3DS B volta salvando no SD, R36S B volta salvando),
  páginas de opções/comandos com teto e nenhuma tela morta
  achada. Largura das linhas novas conferida (R36S pela
  métrica `textoLarg`; Mobile/3DS dentro do painel).
- **Versões locais**: Mobile 0.360.0/code423, 3DS 0.344.0,
  R36S 2.234.0 (pinos internos atualizados).
- **Testes host** (não é aparelho): frente FALHAS 0; 3DS
  `tools/check_syntax.sh` OK; R36S `make teste` headless
  OK; Mobile captura real Robolectric BUILD SUCCESSFUL.
- **Capturas reais host conferidas**:
  `capturas-reais/auditoria-menus-opcoes-ajuda-creditos-2026-12-27/`
  (Darkness × Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos
  sem caixa preta; seleção grade 11, Sombra bloqueado,
  Jhonatan fora).
- **Próximo sistema**: seguir a fila de bugs um por vez
  (ex.: pausa/fim de luta ou seleção de cenário). Falta
  aparelho real e subida em bloco só quando ele mandar.
