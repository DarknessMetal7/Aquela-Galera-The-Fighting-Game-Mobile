# Triplo20 Rafael — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `rf20_*` do Rafael Magrão, preparação e volta
de max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo19, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.499.0/code562: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (agachar e levantar_volta no cair,
  rec_aerea no apanhar_aereo, clips próprios sem slot blend;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Rafael **114→90/942**; Rafael **456→480 poses
  novas**; rafael 754→778 sprites; zips 111 partes/10.267
  (sem parte nova); fatorPoseRf20 1.1818f; preload só
  rafael; Sombra sem duplicar.
- 3DS 0.474.0: 24/24 em atlas novo `extra_rafael12`
  (rgba5551, frames 3434–3457, tokens FR_XR12_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5252 entradas/59.588.827 bytes,
  sha256 `a8e7f2a55ad0…`. Clips próprios (bloquear agachado,
  levantar, virar corrida no correr próprio, pouso na
  esquiva própria) e vizinhos declarados onde o próprio/
  genérico esgotou (max no taunt, andar na entrada, bloquear/
  descer/subir no idle, agachar/sair no apanh_agach,
  rec_aerea no apanh_ar), no manifesto-3ds.json.
- R36S 2.362.0: 24/24 `POSE_XRF20_*` com PNG próprio em
  rafael-nazario (NPOSE 2814→2838, TEX_MAX 3233→3257,
  BASE_B 2743→2767, pose só-Rafael ch=8/9), token trocado
  nos clips próprios/vizinhos declarados (max no taunt
  próprio, andar, bloquear no assenta_block, bloquear
  agachado/sair no apanhar_baixo, agachar, levantar na
  vitória própria, rec_aerea no tonto próprio, virar/pouso
  no virar_correr, descer/subir nas guardas de entrada),
  canvas/âncora da pose-base. Corrigido no caminho: pouso
  fora do clip correr (quebrava o ciclo de corrida do teste)
  para o vizinho virar_correr declarado.

## Ressalvas
Braços definidos em algumas; max com aura roxa grande nos
pés; voltas leem guarda/cambaleio; rec_aerea_prep
cambalhota horizontal; subir_defesa_volta de frente;
levantar_prep mão no chão; canvas-base baixo no R36S em
bloquear_volta/subir_prep (171×244), bloquear agachado/
agachar/descer_prep (170×204) e virar/pouso (258×360);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante 90/942; total dos 11: 845.

## Testes host (não é aparelho)
Frente (`testar_triplo20_rafael.py`, FALHAS 0, inclui blend
90 e total 845 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigido no caminho:
pouso_corrida fora do clip correr, que derrubava o ciclo de
corrida). Mobile sem Java/Gradle local, captura Robolectric
não rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-rafael-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo20 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
