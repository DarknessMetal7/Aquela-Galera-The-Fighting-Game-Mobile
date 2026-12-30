# Triplo27 Mushi — 2026-12-29 (local, sem subir, sem CI)

24 poses novas `mu27_*` (prep/volta de palma_judo, chute_judo, vitoria,
derrota, bloquear, agachar, apanhar, esquiva, palma_baixa, tonto,
rolamento, cair), 4 folhas chroma magenta 1600x800 3x2 geradas da
referencia E aprovada + contato triplo25, conferidas uma a uma, nenhuma
descartada. Folhas em `opcoes/mushi-triplo27-2026-12-29/folhas/`; contato
das aplicadas (nao e captura do jogo) em
`capturas-reais/triplo27-mushi-2026-12-29/`. Folha gerada da referencia
nao e desenho a mao literal nem igual ao video, sem aprovacao do Guigo
das poses novas. Camiseta vermelha, cargo cinza-escuro, tenis azul, sem
avental/raio azul.

Ressalvas: bracos definidos em algumas; voltas leem guarda; derrota
ajoelhado; tonto mao na cabeca; rolamento sem bola (engatinhando); cair
diagonal/horizontal; apanhar_prep veio com camiseta aberta e foi
repintada vermelha localmente. Ativas em slot sem hit=.

- Mobile 0.566.0/code629: 24 trocas substituindo referencia repetida sem
  hit= (derivados zerados), ticks/hitbox/dano intactos; chute_judo no
  vizinho CLIP_VITORIA_MUSHI declarado (clip proprio sem repetida livre),
  demais em clip proprio; fatorPoseMu27 1.1818f na cadeia apos P27;
  preload triplo27 so no ramo Mushi; Sombra sem duplicar; zips 127
  partes/11875 sprites, Mushi 1134 PNGs, nova parte sprites-mushi-parte12.
- 3DS 0.541.0: atlas novo extra_mushi18, frames 5042-5065, FR_XMU18,
  dono 4, so par solo/selecao com fallback equivalente, sem apagar nada;
  gfx.zip 6927 entradas/75231576 bytes sha256 085b1367bf8b. Vizinhos
  declarados: palma_judo/palma_baixa/agachar no IDLE e bloquear no
  APANHAR (SOCO/BLOQUEAR/AGACHAR esgotaram quadros livres); demais em
  clip proprio.
- R36S 2.429.0: 24/24 POSE_XMU27_* com PNG proprio em mushi, NPOSE 4446,
  TEX_MAX 5033, BASE_B 4375, so-Mushi ch=4/9, espelho Mushi 539->563;
  clips proprios; agachar_prep em AGACHAR_DESCER q0 (POSE_AGACH).

Mushi 624->648 poses novas, blend 0/912 (derivados zerados), total dos
11 = 0. Gate host: testar_triplo27_mushi.py FALHAS 0; idempotencia
remapear/empacotar/atlas OK; 3DS check_syntax.sh OK; R36S make teste
TESTE HEADLESS OK (r36s-teste.log). Host nao e aparelho; Mobile sem
Java/Gradle local. Jhonatan fora. Proximo: Sombra triplo27, um por vez.
Subir so depois de fechar tudo, em bloco. Manter 83%, faltam 17%.
