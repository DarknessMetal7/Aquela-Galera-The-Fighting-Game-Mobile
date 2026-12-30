# Triplo15 Nuscas — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `n15_*` do Nuscas, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma magenta 1600×800 3×2 da
opção D + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelo cacheado
escuro, barba cheia, camiseta verde-oliva, cargo preta,
tênis preto/branco, magro, sem casaco/touca/computador.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.439.0/code502: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (todos os 24 no clip próprio, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **273→249/942**;
  Nuscas **336→360 poses novas**; nuscas 846→870 sprites;
  zips 94 partes/8.827 (nova parte nuscas10); fatorPoseN15
  1.1818f; preload só nuscas; Sombra sem duplicar.
  VERSAO_JOGO igualada ao gradle (0.439.0).
- 3DS 0.414.0: 24/24 em atlas novo `extra_nuscas7`
  (rgba5551, frames 1994–2017, tokens FR_XN7_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3752 entradas/44.781.868 bytes, sha256
  `70d2adb5d2ff…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.302.0: 24/24 `POSE_XN15_*` com PNG próprio em
  nuscas (NPOSE 1374→1398, TEX_MAX 1673→1697, BASE_B
  1303→1327, pose só-Nuscas ch=2/9, espelho Nuscas
  275→299), token trocado nos clips `_NUSCAS` de reação,
  canvas/âncora da pose-base. Corrigido no caminho: pino do
  loop de cache que enche o teto (início 1254→1278).

## Ressalvas
Braços definidos em algumas; `esquiva_prep` saiu sem
camiseta e definido; tonto mãos na cabeça/olhos em espiral;
MAX com aura verde grande nos pés; derrota_volta
horizontal; voltas leem guarda; canvas-base baixo no R36S
em cair/derrota_volta (281×78), levantar (181×171),
esquiva/rolamento (240×260) e bloquear (171×244); ativas
em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 249/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15.py`, FALHAS 0, inclui blend 249
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo15-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Alex triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
