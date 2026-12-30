# Triplo29 Sombra — 2026-12-29 (local, sem subir)

Frente: Sombra sétimo da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada (olhos vermelhos) + contato do triplo28,
conferidas uma a uma, nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/sombra-triplo29-2026-12-29/folhas/`
(folha1-garrafrente-garrabaixa-garracruzada, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

garra_frente, garra_baixa, garra_cruzada, especial, super, empurrão, taunt,
vitória, derrota, bloquear, tonto e MAX — `so29_<tema>_prep` e
`so29_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Sombra: 648→672 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-sombra-2026-12-29/contato-sombra-so29-aplicadas.png`.

Visual conferido: capuz/manto roxo rasgado, rosto vazio preto, olhos
vermelhos, garras abertas, nada escrito do que copiou.
Ressalvas declaradas: braços definidos/pele visível em algumas poses, voltas
lendo guarda, empurrão_prep com garra estendida lendo ativo, especial/super/
MAX com aura roxa grande, derrota curvado, tonto com estrelas, ativas em
slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.589.0/code652**: as 24 nos vizinhos declarados (clips próprios
  sem referência repetida/s2 livre; ver `trocas-clips.json`), base `s2_*`
  repetida entre clips. Preload só sombra, cópia de estilos sem duplicar
  (lê a pasta do copiado). Nova parte `sprites-sombra-parte17.zip`; total
  135 partes / 12.427 sprites, Sombra 1.150 PNGs; workflow atualizado.
- **3DS 0.564.0**: atlas novo `extra_sombra22`, frames 5594–5617, tokens
  `FR_XS22_00..23`, dono 6, só par solo/seleção com fallback equivalente.
  Vizinho declarado: as 24 no `CLIP_JHONATAN_CAIR_CHAO_TICK_Q` (super_seq/
  cena/treva esgotaram quadros livres; Jhonatan fora do jogável).
  `gfx.zip`: 7.502 entradas / 80.892.926 bytes, sha256 começando
  `bf392274f5b1`.
- **R36S 2.452.0**: `POSE_XSO29_*` com PNG próprio em sombra, NPOSE
  4974→4998, TEX_MAX 5609→5633, BASE_B 4903→4927, só-Sombra `ch=11`.
  Vizinho declarado: as 24 no `CLIP_IDLE_NUSCAS` (vitoria/taunt/tonto do
  Jhonatan esgotaram; armazenamento restrito só-Sombra, fallback BASE_B
  equivalente pros demais). Canvas-base ~199–201×440.

## Gate host

- `testar_triplo29_sombra.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`
  balanceado, 24 trocas de referência repetida, versão/preload/fatorPose,
  workflow/zips 135/12.427/Sombra 1.150, 3DS 0.564.0/`extra_sombra22`/
  dono 6/cadeias dono/atlas/índice, R36S 2.452.0/NPOSE 4998/TEX_MAX 5633/
  `POSE_XSO29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 135/12.427/1.150).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK, log em `r36s-teste.log`
  nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29_sombra.py`, `remapear_clips_sombra.py`,
`empacotar_zips_sombra.py`, `gerar_atlas_extra_sombra22.py`,
`testar_triplo29_sombra.py`, `manifesto-assets.json`, `trocas-clips.json`,
`manifesto-3ds.json`, `manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (7 de 11 no triplo29). Próximo: Rafael, um por vez.
Jhonatan fora.
