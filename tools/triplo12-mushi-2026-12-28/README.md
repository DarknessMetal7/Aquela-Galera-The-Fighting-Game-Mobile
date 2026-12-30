# Triplo12 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu12_*` do Mushi, preparação e volta dos
golpes (palma, palma baixa, chute judô, rasteira judô,
agarrão, projeção, avanço agarrão, judô longe, contra,
queda pesada, MAX, empurrão CD), 4 folhas chroma magenta
1600×800 3×2 da opção E + contato triplo11, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Camiseta vermelha lisa, cargo cinza-escuro, tênis
azul, cabelo cacheado escuro, bigode/cavanhaque pequeno,
judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.409.0/code472: canvas 520, pés na base, cada
  pose substituindo slot blend `m2_b_*` sem `hit=`, ticks/
  hitboxes/dano intactos. Blend Mushi **185→161/912**;
  Mushi **264→288 poses novas**; mushi 774→798 sprites;
  zips 86 partes/8.107; fatorPoseMu1220261228 1.1818f;
  preload só mushi; Sombra sem duplicar. Vizinhos
  declarados onde o clip do golpe não tinha blend livre
  (palma no BLOQUEAR, agarrão/projeção-volta na ENTRADA,
  avanço no CORRER, judô longe no ANDAR, contra no
  IMPACTO_GUARDA, palma-baixa-volta no AGACHAR,
  queda-volta no CAIR).
- 3DS 0.384.0: 24/24 em atlas novo `extra_mushi4`
  (rgba5551, frames 1274–1297, tokens FR_XM4_00..23,
  dono 4), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3002 entradas/37411405 bytes,
  sha256 `d6f219c37b9e…`. Clips vizinhos declarados no
  manifesto.
- R36S 2.272.0: 24/24 `POSE_XMU12_*` com PNG próprio em
  mushi (NPOSE 654→678, TEX_MAX 881→905 pior par
  678+227, BASE_B 583→607, pose só-Mushi ch=4/9), token
  trocado em clip próprio/vizinho declarado, canvas/
  âncora da pose-base. Extras fora dos zips de sprites,
  igual às levas anteriores. Corrigidos no caminho:
  pinos TEX_MAX/NPOSE/conta e quadros Mushi/dash-virar
  (conta Mushi 203→227, dash frente quadro 6).

## Ressalvas
Braços definidos em algumas; MAX com aura azul nos pés;
`palma_baixa_volta` dedo apontando; `queda_prep` braços
altos; voltas leem guarda; ativas em slot sem `hit=` (o
quadro do golpe em si segue o de antes — a pose nova
completa a preparação/volta do movimento, não o
impacto). Blend restante 161/912.

## Testes host (não é aparelho)
Frente (`testar_triplo12_mushi.py`, FALHAS 0, inclui blend
161), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS check_syntax OK, R36S `make teste`
headless **OK**. Mobile: sem Java/Gradle local, captura
Robolectric não rodada nesta leva; contato das aplicadas
em `capturas-reais/triplo12-mushi-2026-12-28/` (contato não
é captura do jogo). Host não é aparelho.

Está em 68%, faltam 32% (leva fecha frente do Mushi;
porcentagem sobe com o conjunto das frentes, recálculo da
conversa principal). Gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%). Nada subido, sem CI.

## Próximo
Sombra triplo12 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
