# Triplo12 Piu — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `p12_*` do Piu, preparação e volta dos
golpes (soco, soco baixo, chute rodado, rasteira,
agarrão, esforço, rodado curto, rodado forte, MAX,
empurrão CD, aéreo, recuo tropeçando), 4 folhas chroma
magenta 1600×800 3×2 da opção C + contato triplo11,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Azul detalhado, boné
azul-branco pra trás, camiseta/jeans azuis, cordão
dourado reto centrado nas poses em pé, magro, proporção
do Darkness, sem pato/microfone/notas. Folhas geradas
da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**.

## Aplicação
- Mobile 0.408.0/code471: canvas 520, pés na base, cada
  pose substituindo slot blend `p_b_*` sem `hit=`, ticks/
  hitboxes/dano intactos. Blend Piu **282→258/942**;
  Piu **264→288 poses novas**; piu 775→799 sprites;
  zips 86 partes/8.083; fatorPoseP1220261228 1.1818f;
  preload só piu; Sombra sem duplicar. Agarrão em clip
  vizinho declarado (EMPURRAO_CD, sem clip de agarrão).
- 3DS 0.383.0: 24/24 em atlas novo `extra_piu5`
  (rgba5551, frames 1250–1273, tokens FR_XP5_00..23,
  dono 3), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 2977 entradas/37168009 bytes,
  sha256 `2021f9623d5e…`. Clips vizinhos declarados no
  manifesto (agarrão/empurrão no NOTA, esforço no
  PANDEIRO, por falta de quadro elegível no clip próprio).
- R36S 2.271.0: 24/24 `POSE_XP12_*` com PNG próprio em
  piu (NPOSE 630→654, TEX_MAX 857→881 pior par
  654+227, BASE_B 559→583, pose só-Piu ch=3/9), token
  trocado em clip próprio/vizinho declarado, canvas/
  âncora da pose-base. Extras fora dos zips de sprites,
  igual às levas anteriores. Corrigidos no caminho:
  enum que duplicava POSE_XN12_RECUO_VOLTA e perdia
  POSE_XA12_RECUO_VOLTA, e pino do cache 582→606.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; `agarrao_prep` lê
empurrão de palmas abertas; `rodado_prep` lê joelhada
de costas; MAX com aura azul grande nos pés;
`aereo_volta`/`recuo_prep` leem queda; voltas leem
guarda; ativas em slot sem `hit=` (o quadro do golpe
em si segue o de antes — a pose nova completa a
preparação/volta do movimento, não o impacto). Blend
restante 258/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_piu.py`, FALHAS 0, inclui blend
258), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS check_syntax OK, R36S `make teste`
headless **OK**. Mobile: sem Java/Gradle local, captura
Robolectric não rodada nesta leva; contato das aplicadas
em `capturas-reais/triplo12-piu-2026-12-28/` (contato não
é captura do jogo). Host não é aparelho.

Está em 68%, faltam 32% (leva fecha frente do Piu;
porcentagem sobe com o conjunto das frentes, recálculo da
conversa principal). Gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%). Nada subido, sem CI.

## Próximo
Mushi triplo12 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
