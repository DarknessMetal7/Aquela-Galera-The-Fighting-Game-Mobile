# História+final do Darkness + paridade textual — 2026-12-26 (Frente 3, local, não subido)

Versões locais: Mobile **0.264.0/code327**, 3DS **0.240.0**, R36S **2.141.0**
(partida 0.263.0/code326, 0.239.0, 2.140.0). Está em 60%, faltam 40%; gate
fechado; Jhonatan fora; nada subido, nenhum CI, nenhum contato com o Guigo.
Host não é aparelho; folha gerada/derivado não é desenho à mão aprovado.

## Paridade textual corrigida
- **Falas do final R36S = Mobile/3DS**: tabelas FINAL_REACAO_* substituídas
  pelas falas canônicas (campeão primeiro, amigo reage, 2 linhas), nova
  `balaoFala2`, desenho sem excluir o campeão da posição, autoteste atualizado.
- **Verso dos cards nas três**: ilustrados dizem "ilustração aplicada ·
  aguardando veredito" (sem declarar aprovada); Jhonatan "visual provisório ·
  sem foto ainda".
- **Intro, falas e ordem iguais nas três**: "Alex, calma!" / "Eita!" /
  "Carregando..." / "Qua?!" um por vez (Mobile desenhada igual ao 3DS;
  3DS "Calma... já giro."→"Carregando..."; R36S "Ele tá estranho..."→"Eita!").

## Paridade restante (declarada, não mexida pra não quebrar)
- MP4 da intro no Mobile tem balões próprios e dura 15s; 3DS 10,6s; R36S 9,6s.
- Balões da intro no R36S começam antes do POW (210–455, POW 330); 3DS/Mobile
  desenhada depois do soco.
- Turma do final no 3DS: atlas parcial não reside dark6/meios → cai no
  equivalente (heap Old); história solo/interlúdio e ending solo residem.
- Slots pequenos do R36S (bloquear 199×244, levantar alt171) guardam pose em
  pé; `desenhaClipCena` compensa a altura da família (216/POSE_ALT) — sem isso
  o campeão saía miniatura na turma (visto em captura e corrigido).

## 24 poses h_* novas distintas do Darkness (120 → 144)
4 folhas chroma verde 1600×800 grade 3×2 da referência opção D, conferidas
uma a uma, nenhuma descartada, em
`~/workspace/jogo-luta-3ds/opcoes/darkness-historia-2026-12-26/folhas/`
(README próprio lá). Magrinho, cabelão cacheado roxo, bigode+cavanhaque,
lápis nos olhos, garras abertas. Ressalvas: acena_turma mão aberta de aceno
(não garra); passo_frente vizinho de avanca_garra; olhar_lateral costas
parciais; comemora sorriso largo; cruzados vizinhos entre si.
Ordem do clip (24 × 15 ticks = 360/6s, sem hit, ticks/hitboxes intactos,
nenhuma fala [PROPOSTA] nova, Sombra sem duplicar):
chega_passo, olha_lua, bracos_cruzados, estala_dedos, garras_abrem,
vira_guarda, aponta_garra, espera_cruzado, cabeca_baixa_pensa, garra_peito,
olhar_lateral, guarda_rival, cruzado_perfeito, estala_ansioso, respira_fundo,
garra_levantada, passo_frente, guarda_baixa, garra_escuridao, recua_susto,
avanca_garra, comemora_garra_alta, alivio_cruzado, acena_turma.
Toca em HISTORIA_INICIO (Darkness), interlúdio (líder/próximo Darkness) e
final (cena0 trecho chefão/final, turma campeão); cena da lua mantém vitória.
Demais lutadores inalterados (entrada/idle/vitória reciclados).

### Aplicação por plataforma (24/24/24)
- **Mobile**: `sprites/guigo/skin1/h_*.png` (guigo 610→634), canvas 520 pés
  na base, fator 1.1818f; nova `sprites-guigo-parte9.zip`, workflow 57
  partes/5.683 sprites. Recorte: `aplicar_historia.py` nesta pasta.
- **3DS**: imagem de slot derivado livre (var/meio livres do Darkness = 0):
  f47, f183, f187, f57, f184, f181, f180, f46, f192, f58, f193, f179, f165,
  f168, f159, f164, f188, f185, f162, f186, f167, f163, f194, f190 (ordem do
  clip). 2 canvas alargados (vira_guarda 1,18×, avanca_garra 1,278×).
  gfx.zip 1.962 entradas, 30.537.939 B, sha256
  `ca171f77ac77615d0c02a23b6ba2948c0640b2fc32231aaf649512d6241f5369`.
- **R36S**: slot derivado livre (guigo segue 187 PNG): andar15, idle15,
  idle25, taunt15, taunt25, virar, taunt25_b, idle25_c, tonto3_c, vitoria15,
  virar2, bloquear15, bloquear25, taunt15_c, levantar15, taunt25_c, andar25,
  bloquear15_b, bloquear15_c, hit25, bloquear25_b, vitoria25, levantar25,
  bloquear25_c. 3 canvas alargados (virar 1373‰, bloquear25_b 1229‰,
  vitoria25 1062‰), LARG_POSE_LARGA 166→169. Cenas de captura host 21
  (história) e 22 (final) adicionadas ao --captura-real-cena.
Gerador 3DS/R36S: `3ds/tools/gerar_historia_darkness_paridade_2026_12_26.py`
(historia-3ds|historia-r36s), manifestos
`tools/historia-darkness-paridade-2026-12-26.json` em cada repo;
reaplicação idempotente conferida: 0 slots regravados nas duas.

## Testes host (todos exit 0)
- `testar_historia_darkness.py` (nesta pasta): 152 checks, FALHAS 0.
- Levas anteriores rerodadas com pinos superados atualizados só no superado:
  triplo2-nuscas mobile, triplo4-darkness, triplo4-batuta, triplo2-nuscas
  paridade 3DS e R36S — FALHAS 0.
- HUD vídeo `docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`:
  FALHAS nenhuma. Cenários `3ds/tools/test_cenarios_usina.py`: OK (pino
  0.240.0). 3DS `check_syntax.sh` OK, `remontar_gfx.py` exit 0.
- Comprovação zerar Arcade/História 3×: Mobile Robolectric BUILD SUCCESSFUL
  (Sombra bloqueado→liberado, autosave/3 slots sem relock, narrador
  3/5/7/10 pt-BR, intro_video no log, 0 erros); 3DS host exit 0 (CAMPEAO
  zeradas 1→2→3, autosave, slots sem relock); R36S `make teste CFLAGS=-O0`
  TESTE HEADLESS: OK (rerodado após a compensação de altura).
- Cenas11HostTest (Mobile) BUILD SUCCESSFUL: 11 lutadores história/
  interlúdio/cutscene/ending animando, diff>0, nenhuma cena em branco.
- Captura luta Mobile: variantes gravadas, mas o teste terminou em
  FileNotFoundException ao gravar a saída final (argumento era pasta);
  a variante "pronto" virou `luta-darkness-batuta.png` conferida.

## Capturas reais host conferidas (não aparelho)
- Mobile `mobile/capturas-reais/historia-darkness-2026-12-26/`:
  historia-darkness-inicio.png (pose estala_dedos, magrinho, texto intacto),
  historia-darkness-final-turma.png (cena 2/4, Darkness cruzado no centro,
  balão "A gente conseguiu, parceiro!"), luta-darkness-batuta.png (Praça da
  Roldão, PRIMEIRO GOLPE!; tamanho do lutador não mexido), mais fotos
  cenas11-* e contato-darkness-h-aplicadas.png (contato, não é captura).
- 3DS `3ds/capturas-reais/historia-darkness-2026-12-26/`:
  historia-darkness-inicio.png (roteiro Arcade, pose dinâmica, escala ok),
  luta-darkness-batuta.png (ASSALTO 1). **Final 3DS sem captura**: o harness
  de roteiro não zera o Arcade; comprovação host cobre o final sem foto.
- R36S `capturas-reais/historia-darkness-2026-12-26/`:
  historia-darkness-inicio.png, historia-darkness-final-turma.png (campeão em
  altura normal após compensação), luta-darkness-batuta.png (PRIMEIRO GOLPE!).

## O que resta
Batuta história/final (24+16), Darkness final desenhado completo (16) +
vitória/K.O./entrada blend (~63 do padrão ~87), história dos demais
lutadores, voz gravada do narrador, aparelho real, veredito do Guigo sobre
poses h_* e cards. Pacote Projetos atualizado sem aplicar. Nada subido.
