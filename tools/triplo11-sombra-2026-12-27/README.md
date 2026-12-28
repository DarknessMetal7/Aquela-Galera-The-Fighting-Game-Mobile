# Triplo11 Sombra — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `so11_*` do Sombra nos clips próprios registrados
na auditoria de movimentação/fluidez (vitória x3, entrada x2,
taunt x2, MAX x2, cair x3, levantar x3, rolamento x3, esquiva
x3, derrota x2, rec aérea — meio/saída/recuperação), 4 folhas
chroma verde 1600x800 3x2 da opção D + contato triplo8,
conferidas uma a uma, **nenhuma descartada**, sem aprovação do
Guigo ainda. Capuz roxo rasgado, rosto vazio, olhos vermelhos,
garras abertas, proporção do Darkness, nada escrito do que
copiou. Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**.

**Correção de irmão:** o preload triplo11 do Piu e do Mushi
estava no ramo do Alex no Mobile; corrigido, cada um no seu
ramo, e o do Sombra nasceu no ramo sombra.

## Aplicação
- Mobile 0.399.0/code462: canvas 520, pés na base, cada pose
  substituindo slot blend `s2_b_*` sem `hit=` do clip próprio,
  ticks/hitboxes/dano intactos. Blend Sombra **129->105/672**;
  Sombra **240->264 poses novas**; sombra 718->742 sprites;
  zips 82 partes/7.867; fatorPoseSo1120261227 1.1818f;
  preload só sombra.
- 3DS 0.374.0: 24/24 em atlas novo `extra_sombra5` (rgba5551,
  frames 1034-1057, tokens FR_XS5_00..23, dono 6), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2752 entradas/35046056 bytes, sha256
  `ad6321e73a66…`. Clips genéricos/vizinhos declarados:
  levantar_saida no CLIP_CAIR_Q e levantar_recuperacao no
  CLIP_ESQUIVA_Q (CLIP_LEVANTAR_Q sem slot livre), resto no
  clip semântico genérico, derrota no
  CLIP_SOMBRA_CAIR_KO_TICK_Q.
- R36S 2.262.0: 24/24 `POSE_XSO11_*` com PNG próprio em sombra
  (NPOSE 414->438, TEX_MAX 617->641 pior par Darkness438+203,
  BASE_B 343->367, pose só-Sombra ch=11), token trocado em
  clip genérico/vizinho declarado (entrada no CLIP_MAX,
  esquiva no CLIP_ASSENTA_ESQUIVA, rec aérea no CLIP_CAIR_AR;
  sem clip genérico próprio), canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas anteriores
  (subida em bloco inclui os PNG soltos). Pinos de versão
  (154) e assert de vitória do Alex por pose-base atualizados.

## Ressalvas
Braços definidos em algumas; MAX com aura roxa grande;
rolamento_meio bola de manto só com olho visível; derrota
horizontal no chão; entrada_saida e esquiva_recuperacao leem
guarda; cair/derrota achatados no canvas-base do R36S
(281x78); poses ativas em slot sem `hit=` (o quadro do golpe
em si segue o de antes — a pose nova completa meio/saída do
movimento, não o impacto). Blend restante 105/672.

## Testes host (não é aparelho)
Frente (`testar_triplo11_sombra.py`, FALHAS 0, inclui blend
105 e preload Piu/Mushi corrigido), idempotência
(remapear/atlas/empacotar reaplicados sem mudança), 3DS
check_syntax OK, R36S `make teste` headless **OK**, Mobile
captura real Robolectric (Darkness x Sombra na Usina +
seleção grade 11, capturas em
`capturas-reais/triplo11-sombra-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Rafael nova leva nos golpes registrados, no mesmo método;
depois os demais, um por vez.
