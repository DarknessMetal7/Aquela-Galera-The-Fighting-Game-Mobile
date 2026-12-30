# Triplo30 Sombra — 2026-12-29 (local, sem subir)

Frente: Sombra sétimo da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada (olhos vermelhos) + contato do triplo29,
conferidas uma a uma, nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/sombra-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `so30_<tema>_prep` e
`so30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Sombra: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-sombra-2026-12-29/contato-sombra-so30-aplicadas.png`.

Visual conferido: capuz/manto roxo rasgado, rosto vazio preto, olhos
vermelhos, garras abertas, nada escrito do que copiou.
Ressalvas declaradas: braços definidos/pele visível em algumas poses, voltas
lendo guarda, rolamento sem bola engatinhando, cair diagonal, ativas em
slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.600.0/code663**: 4 nos últimos slots `s2_*` dos clips próprios
  (SAIR_GUARDA_AGACHADO/SUBIR_DEFESA/SUBIR/VIRAR_CORRIDA) e 20 no vizinho
  declarado `CLIP_TONTO_JHONATAN` (clips Sombra esgotaram referência
  repetida/s2 livre; Jhonatan fora do jogável, armazenamento restrito;
  ver `trocas-clips.json`). Preload só sombra, cópia de estilos sem duplicar
  (lê a pasta do copiado). Sem parte nova; total 136 partes / 12.691
  sprites, Sombra 1.174 PNGs; workflow atualizado.
- **3DS 0.575.0**: atlas novo `extra_sombra23`, frames 5858–5881, tokens
  `FR_XS23_00..23`, dono 6, só par solo/seleção com fallback equivalente.
  Vizinho declarado: as 24 no `CLIP_NUSCAS_CAIR_KO_TICK_Q` (clips Jhonatan
  esgotaram quadros livres; armazenamento restrito dono 6).
  `gfx.zip`: 7.777 entradas / 83.608.106 bytes, sha256 começando
  `71c5760289eb`.
- **R36S 2.463.0**: `POSE_XSO30_*` com PNG próprio em sombra, NPOSE
  5238→5262, TEX_MAX 5897→5921, BASE_B 5167→5191, só-Sombra `ch=11`.
  Vizinhos declarados: `CLIP_IDLE_NUSCAS` 12 + `CLIP_IDLE_ALEX` 12
  (armazenamento restrito só-Sombra, fallback BASE_B equivalente pros
  demais). Canvas-base ~199–201×440.

## Gate host

- `testar_triplo30_sombra.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`
  balanceado, 24 trocas de referência repetida, versão/preload/fatorPose,
  workflow/zips 136/12.691/Sombra 1.174, 3DS 0.575.0/`extra_sombra23`/
  dono 6/cadeias dono/atlas/índice, R36S 2.463.0/NPOSE 5262/TEX_MAX 5921/
  `POSE_XSO30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.691/1.174).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs/comentário).
- R36S `make teste` headless: TESTE HEADLESS OK, log em `r36s-teste.log`
  nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30_sombra.py`, `remapear_clips_sombra.py`,
`empacotar_zips_sombra.py`, `gerar_atlas_extra_sombra23.py`,
`testar_triplo30_sombra.py`, `manifesto-assets.json`, `trocas-clips.json`,
`manifesto-3ds.json`, `manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (7 de 11 no triplo30). Próximo: Rafael, um por vez.
Jhonatan fora.
