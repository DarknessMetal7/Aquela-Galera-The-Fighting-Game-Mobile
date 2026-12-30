# Triplo16 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p16_*` do Piu, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da opção C cordão reto +
contato triplo15, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Boné
azul-branco pra trás, camiseta/jeans azuis, cordão dourado
reto centrado nas poses em pé, magro, proporção do
Darkness, sem pato/microfone/notas. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.452.0/code515: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  (dash frente/freada em vizinho declarado CORRER/ANDAR_FIM,
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Piu **186→162/942**; Piu **360→384 poses novas**;
  piu 871→895 sprites; zips 99 partes/9.139 (sem parte
  nova); fatorPoseP16 1.1818f; preload só piu; Sombra sem
  duplicar.
- 3DS 0.427.0: 24/24 em atlas novo `extra_piu9`
  (rgba5551, frames 2306–2329, tokens FR_XP9_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4077 entradas/47.984.131 bytes, sha256
  `82fb234be927…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.315.0: 24/24 `POSE_XP16_*` com PNG próprio em
  piu (NPOSE 1686→1710, TEX_MAX 2009→2033, BASE_B
  1615→1639, pose só-Piu ch=3/9), token trocado nos
  clips `_PIU`, canvas/âncora da pose-base; pino do dash
  frente quadro 6 acompanhado pra POSE_XP16.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; taunt_prep palma
aberta; idle prep/volta parecidas; dash_tras_prep lê
queda para trás; virar_prep de costas; freada_prep lê
corrida; riscos de velocidade no dash; voltas leem guarda;
canvas-base baixo no R36S em agachar/guarda baixa
(170×204) e dash/freada (269×300); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 162/942.

## Testes host (não é aparelho)
Frente (`testar_triplo16_piu.py`, FALHAS 0, inclui blend
162 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo16-piu-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Mushi triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
