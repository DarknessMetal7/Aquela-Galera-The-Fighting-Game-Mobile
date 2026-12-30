# Triplo21 Piu — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `p21_*` do Piu, preparação e volta de
taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da opção C cordão reto + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Boné azul-branco pra trás, azul
detalhado, cordão dourado reto centrado, magro, sem
pato/microfone/notas. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida
em bloco só depois de fechar tudo (autorizado 2026-12-28
20:13).

## Aplicação
- Mobile 0.507.0/code570: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (taunt no VIRAR_DEFESA, vitória no
  SAIR_GUARDA_PASSO, esquiva-volta no VIRAR_CORRIDA, clips
  próprios sem slot blend; ver trocas-clips.json),
  ticks/hitboxes/dano intactos.
  Blend Piu **66→42/942**; Piu **480→504 poses
  novas**; piu 991→1015 sprites; zips 112 partes/10.459
  (sem parte nova); fatorPoseP21 1.1818f; preload só
  piu; Sombra sem duplicar.
- 3DS 0.482.0: 24/24 em atlas novo `extra_piu14`
  (rgba5551, frames 3626–3649, tokens FR_XP14_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5452 entradas/61.422.479 bytes, sha256
  `b85cf166db8c…`. Vizinho declarado: andar_tras no ANDAR
  (DASH_TRAS só tinha quadros extra). Corrigido no caminho:
  declaração duplicada extraAlex14→extraPiu14 e
  extra_alex14_*.png sobrescritos na 1ª tentativa,
  restaurados das poses a21 e gfx.zip remontado.
- R36S 2.370.0: 24/24 `POSE_XP21_*` com PNG próprio em
  piu (NPOSE 3006→3030, TEX_MAX 3449→3473, BASE_B
  2935→2959, pose só-Piu ch=3/9), token trocado nos clips
  próprios/vizinhos declarados (andar_tras no ANDAR,
  impacto guarda na GUARDA_SEG_PE, impacto agachado na
  GUARDA_SEG_BAIXA, sair guarda na GUARDA_SAIDA; ver
  manifesto-r36s.json), canvas/âncora da pose-base.
  Corrigido no caminho: loop de cache 2742→2766.

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; taunt apontando dedo; vitória sorriso largo; tonto
espirais na cabeça; cair diagonal; rolamento sem bola;
voltas leem guarda; derrota ajoelhado sem cair deitado;
canvas-base baixo no R36S em impacto_guarda_prep/
sair_guarda_prep (171×244), impacto agachado (170×204),
cair_volta (181×171), derrota (281×78) e cair_prep
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Piu
42/942; total dos 11: 653.

## Testes host (não é aparelho)
Frente (`testar_triplo21.py`, FALHAS 0, inclui blend 42 e
total 653 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-piu-2026-12-29/`.
Host não é aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal;
triplo20 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Mushi triplo21 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
