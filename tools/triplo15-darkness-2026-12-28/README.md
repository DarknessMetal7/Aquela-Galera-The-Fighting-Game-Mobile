# Triplo15 Darkness — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `dk15_*` do Darkness, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma verde 1600×800 3×2 da
opção D + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magrinho, cabelão
cacheado roxo, bigode+cavanhaque, lápis nos olhos, mãos sempre
em garra, nunca punho nem projétil. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.437.0/code500: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip próprio
  (todos os 24 no clip próprio, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Darkness **249→225/976**;
  Darkness **384→408 poses novas**; guigo 874→898 sprites;
  zips 93 partes/8.779 (sem parte nova); fatorPoseDk15
  1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.412.0: 24/24 em atlas novo `extra_darkness9`
  (rgba5551, frames 1946–1969, tokens FR_XD9_00..23, dono 0),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3702 entradas/44.350.208 bytes, sha256
  `185f503ec2e7…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.300.0: 24/24 `POSE_XD15_*` com PNG próprio em guigo
  (NPOSE 1326→1350, TEX_MAX 1601→1625, BASE_B 1255→1279,
  pose só-Darkness ch=0), token trocado nos clips `_DARK` de
  reação; vizinhos declarados: esquiva em
  CLIP_ASSENTA_ESQUIVA_DARK (ESQUIVA_DARK esgotado) e
  rec_aerea_volta em CLIP_APANHAR_AEREO_DARK (REC_AEREA só
  tinha 1 slot livre), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; vitória com braços cruzados e
mãos escondidas; MAX com aura roxa grande; derrota_volta
horizontal; bloquear_volta com rosto coberto pelo cabelo;
voltas leem guarda/ativa; canvas-base baixo no R36S em
cair/derrota (281×78), levantar, rolamento e bloquear_prep;
ativas em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 225/976.

## Testes host (não é aparelho)
Frente (`testar_triplo15.py`, FALHAS 0, inclui blend 225
contado), idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo15-darkness-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Batuta triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
