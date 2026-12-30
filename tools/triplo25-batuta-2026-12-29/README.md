# Triplo25 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt25_*` do Batuta: chute_pesado_meio/saida,
chute_aereo_subida/descida e preparação/volta de entrada,
taunt, max, soco_pesado, sismico, onda, ombrada, agarrao,
empurrao_cd e rasteira, 4 folhas chroma verde 1600×800 3×2
da opção D + contato triplo24, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.548.0/code611: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  (3 slots blend restantes nos clips de chute —
  chute_pesado_meio e chute_aereo_subida/descida —; 21
  referência repetida sem `hit=` onde o blend do clip
  esgotou; chute_pesado_saida no vizinho
  CLIP_ENTRADA_BATUTA declarado, clip próprio sem repetida
  livre), ticks/hitboxes/dano intactos. Blend Batuta
  **3→0/928 derivados zerados**; total dos 11 **121→118**;
  Batuta **624→648 poses novas**; rodolpho 1131→1155 sprites;
  zips 123 partes/11.443 (nova parte rodolpho12);
  fatorPoseBt25 1.1818f; preload só rodolpho; Sombra sem
  duplicar.
- 3DS 0.523.0: 24/24 em atlas novo `extra_batuta19`
  (rgba5551, frames 4610–4633, tokens FR_XB19_00..23, dono
  1), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6477 entradas/71.228.208 bytes,
  sha256 `332bfc71d85c…`. Clips próprios; vizinhos
  declarados onde clip próprio não existe: ombrada/
  empurrao_cd na PRENSA, rasteira no CHUTE, onda no
  SUPER_SEQ (ver manifesto-3ds.json).
- R36S 2.411.0: 24/24 `POSE_XB25_*` com PNG próprio em
  rodolpho (NPOSE 3990→4014, TEX_MAX 4505→4553, BASE_B
  3919→3943, pose só-Batuta ch=1, espelho Batuta 515→539),
  token trocado nos clips próprios/vizinhos declarados
  (ombrada/empurrao_cd no CD, agarrao no PUNHO, rasteira no
  CHUTE_BAIXO, onda no SUPER_SEQ; ver manifesto-r36s.json),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
chute_pesado_meio lê ativo (perna estendida);
taunt_prep palma aberta; aura verde nos pés em
max_prep/max_volta/soco_pesado_volta; rasteira_prep de
frente; canvas-base estreito/baixo no R36S em rasteira
(170×204) e várias (199–204×440); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
Batuta 0/928; total dos 11: 118.

## Testes host (não é aparelho)
Frente (`testar_triplo25.py`, FALHAS 0, inclui blend 0 e
total 118 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-batuta-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal;
triplo24 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
