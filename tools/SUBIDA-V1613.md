# Subida Mobile 0.161.3 (code 223) — DECISÕES DO GUIGO 2026-12-20

Preparada localmente em 2026-12-20 (subagente, sem navegador):
**Terror vira cenário do chefão Sombra + SOCD última apertada
+ plateia genérica fica**. NÃO subida ainda; o agente pai sobe
nesta ordem, **workflow por último**. Sem link de teste pro
Guigo (ainda não é a vez dele; jogo em uns 92%, faltam uns 8%).

## Arquivos alterados (subir nesta ordem)

| # | Arquivo no repo | Bytes | sha256 |
|---|---|---|---|
| 1 | `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` | 2694508 | `aad93d65e776297da36c5c59ed8b4a650651b5e54183ea89c47250bcdf4a8b65` |
| 2 | `app/build.gradle.kts` | 824 | `e20e82feb74c57281e5706d8ddcd905f92f1ab2cbfe9276d94d56d5dddb8da91` |
| 3 | `README.md` | 484955 | `1eddbe0e6bf824219762484564bfe25b48f4b166315590de54ab9c7cc7e5adee` |
| 4 | `.github/workflows/build.yml` (POR ÚLTIMO; não mudou, mesmo sha da 0.161.2) | 1986 | `77f4a798f69b84d462c571058c97275d932219cb68418100e18c27d17fd953ef` |

## O que mudou

- **Corredor do Terror (cenário 3) fora dos comuns**: Opções
  cicla Aleatório → Sala de Prática → Usina do Metal → Praça
  da Roldão; sorteio, attract e PvP (host) só entre os 3
  comuns. A luta do chefão Sombra — etapa final do Arcade
  (1v1/2v2/3v3) e onda do Sombra na Sobrevivência — é sempre
  no Terror, vencendo até a opção fixa. Penúltima (Darkness)
  no Aleatório segue na Praça da Roldão. Save antigo com
  Terror na opção abre como Aleatório, sem crash; replay/
  snapshot antigo com cenário 3 continua desenhando.
- **SOCD última apertada** (`resolverDirecoesSocd` com canal
  por fonte: local, remoto PvP, boneco): esquerda+direita e
  cima+baixo juntas, vale a última apertada no eixo; soltar
  a última volta pra outra ainda segurada. Bordas (dash,
  pulo, hop, mash) e idade da guarda pelo bruto — sem
  re-disparo e sem farm de defesa perfeita. Menus: repetição
  segue a direção vencedora. Dois lados no mesmo quadro:
  direita/baixo vencem (desempate determinístico).
- **Plateia genérica da Usina do Metal fica** (decisão do
  Guigo): desenho intocado, provado por hash das funções
  contra o backup.
- COMANDOS atualizado em pt-BR ensinando as duas regras.
- Intocados: personagens/folhas aprovadas, uma skin, dano/
  caixas/balanceamento, super canônico 70, narrador
  "Combinação de N golpes!", 3 slots + autosave + "Carregar
  jogo salvo", Sombra só após zerar.

## Testes locais (sem Kotlin local — CI e aparelho provam)

- `tools/testar_terror_socd_v1613.py` (novo): **46/46** —
  espelho SOCD/cenário/ciclo, hash da plateia, fonte, versão.
- `tools/testar_socd_v77.py` (atualizado do neutro pra última
  apertada, decisão nova explicada no cabeçalho): **52/52**.
- `tools/testar_praca_turma_v80.py` (atualizado): 61/62 —
  só falha o pino de versão antigo 0.80.0/code139 (padrão
  mobile de pinos históricos).
- `tools/testar_praca_roldao_v159.py` (asserts de cenário
  atualizados): 21/24 — falhas só de pinos antigos
  (0.159.0/code218, sprites 455).
- `tools/testar_tonto_v1612.py` (pino atualizado): **28/28**.
- `tools/testar_zeradas_v161.py`: 32/33 (só pino 0.161.0);
  `tools/testar_auditoria_v1611.py`: 11/13 (só pinos 0.161.1).

## Não subir

`renders/`, `tools/` (backups
`MainActivity-antes-v1613-terror-socd.kt.bak`,
`README-antes-v1613-terror-socd.md.bak`,
`testar_socd_v77-antes-v1613.py.bak`, script
`aplicar_v1613_terror_socd.py`, testes e esta SUBIDA),
sprites soltos. Nenhuma imagem nova gerada nesta leva.

## Falta depois da subida

CI verde da 0.161.3/code223 e teste em aparelho real
(Darkness zerar jogando e aprovar) antes de qualquer link
pro Guigo.
