# Triplo25 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j25_*` do Jão Sequela, meio/saída de
corrida_inicio, pouso_agachado, freda, max,
impacto_guarda_agachado, subir, subir_defesa, andar_fim,
entrar_guarda_agachado, sair_guarda_agachado, unico
(inicio/meio/giro/saida/recupera/fim), correr,
virar_defesa, descer, andar_inicio, frente e
virar_corrida, 4 folhas chroma magenta 1600×800 3×2 da
direção aprovada 2026-12-24 + contato triplo24, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Rosto magro/alongado, barba curta rala +
cavanhaque, brinco, gorro xadrez preto/branco, camiseta
branca geek, jeans azul, magro braços finos, proporção
igual aos demais. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.556.0/code619: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio (11
  slots blend `j2_b_*` + 13 referência repetida onde o
  blend do clip esgotou; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Jão **11→0/942
  derivados zerados**; Jão **576→600 poses novas**;
  joao 874→898 sprites; zips 125 partes/11.635 (sem
  parte nova); fatorPoseJ25 1.1818f; preload só joao;
  Sombra sem duplicar.
- 3DS 0.531.0: 24/24 em atlas novo `extra_jao18`
  (rgba5551, frames 4802–4825, tokens FR_XJ18_00..23,
  dono 7), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6677 entradas/73.090.907
  bytes, sha256 `f675b013703c…`. Vizinhos declarados
  CLIP_JAO_CAIR_CHAO_TICK_Q (10),
  CLIP_JAO_APANHAR_TICK_Q (12) e
  CLIP_JAO_LEVANTAR_TICK_Q (2; cair_chao/apanhar/cair_ko
  esgotaram quadros livres), no manifesto-3ds.json.
- R36S 2.419.0: 24/24 `POSE_XJ25_*` com PNG próprio em
  joao-sequela (NPOSE 4182→4206, TEX_MAX 4721→4745,
  BASE_B 4111→4135, pose só-Jão ch=6), token trocado nos
  vizinhos declarados CLIP_VITORIA_JAO (3),
  CLIP_TONTO_JAO (2), CLIP_VITORIA genérica (9) e
  CLIP_TAUNT genérico (10; próprios/taunt Jão esgotados),
  canvas/âncora da pose-base (199–304×440). Corrigido no
  caminho: enum R36S tinha POSE_XRF25_FRENTE_RECUPERA
  duplicado no lugar de POSE_XGL25_VIRAR_CORRIDA_MEIO
  (token do Gil restaurado, contagem intacta) e token
  J25 gerado sem a primeira letra (renomeado + script
  corrigido).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; max com
aura azul grande; unico_giro chute alto lê ativo;
canvas-base estreito no R36S em várias (199–204×440);
ativas em slot sem `hit=` (completam meio/saída, não o
impacto). Blend restante 0/942; total dos 11: 19.

## Testes host (não é aparelho)
Frente (`testar_triplo25_jao.py`, FALHAS 0, inclui blend
0 e total 19 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo25-jao-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa
principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo25 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
