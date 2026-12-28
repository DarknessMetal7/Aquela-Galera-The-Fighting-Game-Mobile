# Auditoria história/final por personagem — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema auditado: história/final por
personagem nas três versões (cena início/interlúdio/final dos
11, texto bate, sem corte nem troca de personagem).
**Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido

- O texto do **final do Alex e do PV no Mobile** divergia da
  tabela canônica única que 3DS (`ENDING_TXT`) e R36S
  (`FRASE_FINAL`) já compartilhavam:
  - Alex, linha 3: Mobile "Os amigos concordaram, só pra
    ver:" × canônico "Os amigos concordaram, pra ele ficar";
  - PV, linhas 1–2: Mobile "PV Pvoi lutou de joelho e
    tornado, / Muay Thai veloz do começo ao fim:" × canônico
    "PV Pvoi entrou de joelho, Muay Thai / ao fim: chute
    tornado, cotovelo rápido".
  Correção: Mobile alinhado ao texto canônico já existente
  (nenhuma fala nova inventada); 3DS/R36S sem mudança de
  texto. Versões: **Mobile 0.379.0/code442 → 0.380.0/code443**,
  **3DS 0.359.0 → 0.360.0**, **R36S 2.247.0 → 2.248.0**
  (154 pinos internos do R36S trocados; READMEs das três
  atualizados).

## Auditado limpo (sem defeito provado)

- História de início (2 linhas) dos 11 idêntica nas três,
  mapeando os índices diferentes de cada versão (Sombra 6 no
  Mobile/3DS, 11 no R36S; Jhonatan fora dos ativos).
- Final (5 linhas) dos 11 idêntico nas três após a correção.
- Balões do final: campeão fala primeiro, um amigo reage,
  quem fala e as 2 linhas iguais nas três nos 11; Sombra só
  "..." e o Darkness reage, sem escrever o que copiou.
- Corte: maior linha de história/final 48 chars (história do
  Alex, cabe no painel na captura real), maior linha de balão
  24 chars.
- Clip de história no interlúdio: líder com cena própria nos
  11 (Mobile/3DS); próximo adversário idem, exceto o
  Sombra-chefão que segue entrada/idle trevas de propósito,
  igual nas três.

## Evidência (host, não é aparelho)

- `testar_auditoria_historia_final_personagem.py` (nesta
  pasta): antes da correção FALHAS 2 (final Alex e PV);
  depois, FALHAS 0.
- Mobile captura real Robolectric `Cenas11HostTest` BUILD
  SUCCESSFUL em
  `capturas-reais/auditoria-historia-final-personagem-2026-12-27/`
  (11 lutadores, história/interlúdio/cutscene/ending
  animando; história do Alex e cena 2 do final do PV com a
  linha corrigida na legenda conferidas visualmente).
- 3DS `tools/check_syntax.sh`: OK (exit 0). R36S
  `make teste` headless: TESTE HEADLESS: OK (exit 0).
- Backups pré-correção nesta pasta (Mobile/3DS/R36S).
- Pacote Projetos atualizado, **não aplicado**.

## Próximo sistema

Créditos/fichas por personagem ou intro por personagem,
rodada própria sem pressa. Aparelho real e subida em bloco
só quando o Guigo mandar.
