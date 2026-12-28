# Triplo10 do Batuta — 2026-12-27 (local, sem subir, não pronto)

**Está em 65%, faltam 35%.** Gate fechado, Jhonatan fora.
Nada subido, sem CI. Última rodada de poses antes da
mudança do Guigo em 2026-12-27 10:37 (voltar a consertar
problemas/erros/bugs).

- 24 poses novas `bt10_*` das famílias fracas de saída
  (esquiva, tonto, cair, rolamento, andar-trás, taunt, MAX,
  vitória, rasteira, chute aéreo, empurrão CD, ombrada,
  sísmico, soco baixo, agarrão, levantar, rec. aérea,
  derrota, soco aéreo, impacto guarda, bloquear, agachar,
  especial, recuo), 4 folhas chroma verde 1600×800 3×2 da
  folha D + contato triplo9, conferidas uma a uma, nenhuma
  descartada: barba cheia, fade, alargador, braço tatuado,
  regata/bermuda cargo pretas, pulseiras de cravo, proporção
  do Darkness. Folha gerada, não desenho à mão literal, sem
  aprovação do Guigo ainda. Ressalvas: braços definidos;
  taunt queixo alto e mais alto que os demais; tonto mão na
  testa; cair sentado apoiado; rolamento mão no chão; MAX
  aura roxa nos pés; rasteira lê chute correndo; empurrão lê
  agachar; agarrão braços abertos; derrota horizontal no
  chão; soco aéreo lê soco no chão; especial brilho roxo;
  poses ativas em slot sem `hit=`.
- Mobile **0.348.0/code411**: cada `bt10_*` substitui slot
  blend `v_b_*` sem `hit=` do clip semântico, ticks/
  hitboxes/save intactos, blend **349→325/904**, Batuta
  264→**288 poses novas distintas**, rodolpho 771→795
  sprites, zips 81 partes/7.699,
  fatorPoseBt10Batuta20261227 1.1818f, preload só rodolpho
  (Sombra sem duplicar).
- 3DS **0.337.0**: 24/24 em atlas novo `extra_batuta4`
  (rgba5551, frames 866–889, tokens FR_XB4_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; clips vizinhos declarados (andar-trás no andar,
  rasteira no chute, chute/soco aéreo no pular,
  empurrão/ombrada na prensa, sísmico/soco baixo no
  punho/soco, especial no super, impacto/recuo no
  bloquear); gfx.zip 2.577 entradas/33.002.085 bytes,
  sha256 `0e07574052d5…`, EXTRA_EQ 560→584, clamps 865→889.
- R36S **2.228.0**: 24/24 em slot variante livre (rodolpho
  segue 187 PNG, ch=1), fit no canvas do slot, pés na base,
  sem LARG novo, 154 pinos, zips rodolpho parte1/2
  remontados (114+73). Ressalva: poses largas/menores no
  slot (levantar/cair/soco baixo em slot pequeno).

## Testes host (não é aparelho)
Frente `testar_triplo10_batuta.py` FALHAS 0; idempotência
(remapear/atlas/paridade/empacotar reaplicados sem mudança
nos main); 3DS check_syntax OK + remontar_gfx ok (2.577
entradas); R36S `make teste` headless **OK**; Mobile captura
real Robolectric em `capturas-reais/triplo10-batuta-2026-12-27/`
(contato não é captura).

## Auditoria de bugs (mudança do Guigo, 2026-12-27 10:37)
Sem defeito novo provado nesta auditoria: 779 clips do
Mobile, 3.108 poses referenciadas, nenhuma sem PNG na pasta
do lutador (11/11 conferidos); repetições consecutivas e
pingue-pongue ABA restantes são holds/blend derivados já
declarados, sem prova de travamento. Falta auditoria
profunda de save/Sombra, combo/hitbox e paridade com
reprodução em host/aparelho.

## Falta
Blend derivado ainda 325/904 só no Batuta; desenho à mão
aprovado igual ao vídeo/comparação; voz gravada; foto boa
do Jhonatan; veredito lado a lado; decisão do tamanho do
lutador no Mobile; aparelho real; subida em bloco só quando
ele mandar. Pacote Projetos atualizado sem aplicar.
