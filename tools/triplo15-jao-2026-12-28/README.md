# Triplo15 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j15_*` do Jão Sequela, preparação e volta
de reação/movimentação (tonto, esquiva, cair, vitória,
rolamento, levantar, MAX, andar, apanhar aéreo, recuperação
aérea, derrota, bloquear), 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo14,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Rosto magro/alongado, barba curta rala +
cavanhaque, brinco, gorro xadrez preto/branco, camiseta
branca geek, jeans azul, magro braços finos, proporção
igual aos demais sem desproporção. Folhas geradas da
direção aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.446.0/code509: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip
  próprio, ticks/hitboxes/dano intactos. Blend Jão
  **202→178/942**; Jão **336→360 poses novas**; joao
  634→658 sprites; zips 97 partes/8.995 (sem parte nova);
  fatorPoseJ1520261228 1.1818f na cadeia após Gl15;
  preload só joao; Sombra sem duplicar.
- 3DS 0.421.0: 24/24 em atlas novo `extra_jao8` (rgba5551,
  frames 2162–2185, tokens FR_XJ8_00..23, dono 7), só no
  par solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3927 entradas/46.509.614 bytes, sha256
  `a39ce7d333a3…`. Clips próprios/vizinhos declarados no
  manifesto-3ds.json (tonto no apanhar do Jão, vitória/MAX
  na cena de história do Jão, rec aérea no apanhar aéreo
  do Jão). Defeito irmão corrigido: a cadeia de offset de
  frames tinha perdido o trecho do Rafael
  (`frame<2138?frame-2114`), restaurado e conferido.
- R36S 2.309.0: 24/24 `POSE_XJ15_*` com PNG próprio em
  joao-sequela (NPOSE 1542→1566, TEX_MAX 1841→1865 pior par
  1566+299, BASE_B 1471→1495, pose só-Jão ch=6), token
  trocado em clip próprio/genérico/vizinho declarado
  (tonto/vitória próprios do Jão; esquiva no CLIP_ROLAMENTO
  genérico e rolamento no CLIP_CAIR_CHAO porque
  ROLAMENTO_DARK/ROLAMENTO esgotaram; MAX e andar no
  CLIP_DERROTA_DARK porque MAX_DARK esgotou e o quadro
  POSE_ANDAR2 do ANDAR_DARK quebrava o ciclo de andar no
  teste), canvas/âncora da pose-base. Pinos acompanhados:
  ultima 1541→1565; tBloq mantido em 16 (base repetida).

## Ressalvas
Braços definidos em algumas; MAX com aura azul grande nos
pés; apanhar_aereo prep/volta parecidas; cair/derrota
horizontais; bloquear_prep punhos no rosto; voltas leem
guarda; canvas-base baixo no R36S em esquiva_prep
(181×171), levantar_prep (170×204), MAX/andar/derrota
(281×78) e bloquear (171×244); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 178/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15_jao.py`, FALHAS 0, inclui blend
178 contado e a correção da cadeia de offset),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigido no caminho: andar_volta fora do
ANDAR_DARK pelo ciclo de andar, no vizinho DERROTA_DARK
declarado). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo15-jao-2026-12-28/`. Host não é
aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
PV triplo15 no mesmo método (fecha a rodada nos 11);
vereditos dele, voz gravada, foto do Jhonatan, aparelho real
e zerar conferindo; subida em bloco só quando ele mandar.
