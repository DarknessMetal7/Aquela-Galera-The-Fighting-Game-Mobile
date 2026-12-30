# Triplo14 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p14_*` do Piu, preparação e volta dos
golpes (soco, soco baixo, chute rodado, rasteira, rodado
curto, agarrão, especial, beat final, MAX, empurrão CD,
aéreo, recuo), 4 folhas chroma magenta 1600×800 3×2 da
opção C cordão reto + contato triplo13, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Boné azul-branco pra trás, camiseta/jeans azuis, cordão
dourado reto centrado nas poses em pé, magro, proporção do
Darkness, sem pato/microfone/notas. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.430.0/code493: canvas 520, pés na base, cada
  pose substituindo slot blend `p_b_*` sem `hit=` do clip
  do golpe (vizinhos declarados em trocas-clips.json:
  soco em ESFORCO/BEAT_FINAL, chute rodado em
  RODADO_FORTE, agarrão/empurrão em RODADO_ESFORCADO,
  aéreo em CHUTE_AEREO/PULAR, pois os clips próprios não
  tinham slot blend livre), ticks/hitboxes/dano intactos.
  Blend Piu **234→210/942**; Piu **312→336 poses novas**;
  piu 823→847 sprites; zips 92 partes/8.611 (nova
  sprites-piu-parte9); fatorPoseP14 1.1818f; preload só
  piu; Sombra sem duplicar.
- 3DS 0.405.0: 24/24 em atlas novo `extra_piu7`
  (rgba5551, frames 1778–1801, tokens FR_XP7_00..23,
  dono 3), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3527 entradas/42.359.638
  bytes, sha256 `5b84d911109c…`. Clips vizinhos
  declarados no manifesto-3ds.json (rasteira_volta em
  AGACHAR, rodado curto em RIMA/PANDEIRO).
- R36S 2.293.0: 24/24 `POSE_XP14_*` com PNG próprio em
  piu (NPOSE 1158→1182, TEX_MAX 1433→1457, BASE_B
  1087→1111, pose só-Piu ch=3/9), token trocado nos
  clips `_PIU` de golpe, canvas/âncora da pose-base.
  Corrigido no caminho: enum trocava o token final do
  Alex por duplicado do Nuscas.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; `empurrao_volta` lê
empurrão ativo; `agarrao_prep` lê empurrão com palmas;
voltas leem guarda; aura azul grande nos pés no MAX;
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 210/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14_piu.py`, FALHAS 0, inclui blend
210 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-piu-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Mushi triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
