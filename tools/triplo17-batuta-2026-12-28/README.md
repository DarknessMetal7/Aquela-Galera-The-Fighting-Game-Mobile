# Triplo17 Batuta — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `bt17_*` do Batuta, preparação e volta de
ombrada, agarrão, sísmico, especial, onda, MAX, recuo, aéreo,
vitória, andar, tonto e esquiva, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo16, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda cargo
pretas, pulseiras de cravo. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.460.0/code523: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio ou
  vizinho declarado (ombrada/agarrão/sísmico/especial/onda/recuo
  sem blend livre no clip próprio; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Batuta **180→156/928**;
  Batuta **432→456 poses novas**; rodolpho 939→963 sprites;
  zips 100 partes/9.331 (sem parte nova); fatorPoseBt17
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.435.0: 24/24 em atlas novo `extra_batuta11`
  (rgba5551, frames 2498–2521, tokens FR_XB11_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4277 entradas/50.016.982 bytes, sha256
  `26de22d2aab6…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.323.0: 24/24 `POSE_XB17_*` com PNG próprio em
  rodolpho (NPOSE 1878→1902, TEX_MAX 2201→2249, BASE_B
  1807→1831, pose só-Batuta ch=1/9, espelho Batuta
  323→347), token trocado nos clips `_BATUTA` próprios/
  vizinhos declarados (andar no IDLE, aéreo no CAIR_AR),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; agarrão_prep
palmas abertas; especial_prep aura leve; vitória_prep punho
alto; tonto_prep cabeça baixa; esquiva_prep agachado;
canvas-base baixo no R36S em recuo_volta/aéreo (320×300) e
esquiva (240×260); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Batuta
156/928; total dos 11: 1.654.

## Testes host (não é aparelho)
Frente (`testar_triplo17.py`, FALHAS 0, inclui blend 156 e
total 1.654 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo17-batuta-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
