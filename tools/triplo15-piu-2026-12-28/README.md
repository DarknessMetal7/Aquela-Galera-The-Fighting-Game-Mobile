# Triplo15 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p15_*` do Piu, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma magenta 1600×800 3×2 da
opção C cordão reto + contato triplo14, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Boné azul-branco pra trás, camiseta/jeans azuis, cordão
dourado reto centrado nas poses em pé, magro, proporção do
Darkness, sem pato/microfone/notas. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.441.0/code504: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  (todos os 24 no clip próprio, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Piu **210→186/942**;
  Piu **336→360 poses novas**; piu 847→871 sprites;
  zips 94 partes/8.875 (sem parte nova); fatorPoseP15
  1.1818f; preload só piu; Sombra sem duplicar.
- 3DS 0.416.0: 24/24 em atlas novo `extra_piu8`
  (rgba5551, frames 2042–2065, tokens FR_XP8_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3802 entradas/45.229.887 bytes, sha256
  `ac6bce39b830…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.304.0: 24/24 `POSE_XP15_*` com PNG próprio em
  piu (NPOSE 1422→1446, TEX_MAX 1721→1745, BASE_B
  1351→1375, pose só-Piu ch=3/9), token trocado nos
  clips `_PIU` de reação, canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; esquiva_prep lê agachar;
MAX com aura azul nos pés; derrota_prep horizontal;
bloquear_prep com punhos no rosto; voltas leem guarda;
canvas-base baixo no R36S em cair/derrota_volta (281×78),
levantar (181×171), esquiva/rolamento (240×260) e bloquear
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 186/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15_piu.py`, FALHAS 0, inclui blend
186 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo15-piu-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Mushi triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
