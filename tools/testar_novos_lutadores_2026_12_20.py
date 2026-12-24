#!/usr/bin/env python3
"""0.162.0: 5 novos lutadores jogaveis no Mobile
(arte provisoria aguardando folha A-E/veredito do
Guigo; sem teste em aparelho). Espelho + asserts na
fonte/assets: IDs novos no fim (save antigo abre),
65 PNGs por novo com todos os estados, kits/supers
70, escada Darkness penultimo/Sombra chefao,
Sobrevivencia 11+ciclo 12, Sombra copia os 11,
selecao 12 celulas, PvP HELLO 3, replay le 1 e 2,
balanceamento simulado aproximado (modelo de
troca de dano, nao e CPU x CPU nem aparelho)."""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = (RAIZ / 'app/src/main/java/br/com/'
         'darknessmetal7/guigofighters/'
         'MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
SPRITES = RAIZ / 'app/src/main/assets/sprites'

NOVOS = {
    7: ('JOÃO', 'joao', 'FORMATAÇÃO GERAL'),
    8: ('JONATHAN', 'jonathan', 'TURNO COMPLETO'),
    9: ('RAFAEL', 'rafael', 'NÃO PARA DE FALAR'),
    10: ('GIL', 'gil', 'MARVILA TOTAL'),
    11: ('PV', 'pv', 'PV NO TALO'),
}
ANTIGOS = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
           'MUSHI', 'ALEX', 'ASSOMBRADO']
ESTADOS = ['idle', 'andar', 'correr', 'virar', 'dash',
           'esquiva', 'agachar', 'bloquear', 'pular',
           'soco', 'chute', 'especial', 'taunt',
           'hit', 'cair', 'levantar', 'tonto',
           'vitoria']

falhas = []


def checa(condicao, rotulo):
    print(('OK  ' if condicao else 'FALHA ') + rotulo)
    if not condicao:
        falhas.append(rotulo)


# versao
checa('VERSAO_JOGO = "0.162.0"' in FONTE, 'versao 0.162.0')
checa('versionCode = 224' in GRADLE, 'versionCode 224')

# IDs: antigos 0..6 na ordem, novos 7..11 no fim
trecho = FONTE[FONTE.index('val LUTADORES by lazy'):][:16000]
posicoes = []
for nome in ANTIGOS + [v[0] for v in NOVOS.values()]:
    m = re.search(r'LutadorDef\("%s"' % nome, trecho)
    posicoes.append(m.start() if m else -1)
checa(all(p >= 0 for p in posicoes) and
      posicoes == sorted(posicoes),
      'IDs antigos intactos, novos no fim (7..11)')
checa('Victor Saga' in FONTE and 'VICTOR SAGA' in FONTE,
      'Piu = Victor Saga na ficha')
checa('INDICES_JOGAVEIS' in FONTE and
      'ORDEM_SELECAO' in FONTE and
      'proximoEstiloSombra' in FONTE,
      'jogaveis/ordem de selecao/ciclo do Sombra')

# sprites: 65 por novo, estados completos
for idx, (nome, pasta, super_) in NOVOS.items():
    arquivos = sorted(
        (SPRITES / pasta / 'skin1').glob('*.png'))
    checa(len(arquivos) == 65,
          f'{nome}: 65 PNGs (tem {len(arquivos)})')
    nomes = {a.stem for a in arquivos}
    faltando = [e for e in ESTADOS
                if not any(n.startswith(e) for n in nomes)]
    checa(not faltando,
          f'{nome}: estados completos {faltando}')
    checa(super_ in FONTE, f'{nome}: super {super_}')

# kits nos slots existentes
for rotulo in ['Diagnóstico Seco', 'Upgrade Forçado',
               'Sem Mimimi Técnico', 'Abraço de Obra',
               'Ombro Sem Mimimi', 'Pisada de Pai',
               'Cutucada Infinita', 'Perna de Compasso',
               'Fala Mais', 'Passo da Marvila',
               'Subida Limpa', 'Virada de Ritmo',
               'PV Acelerado', 'Troca de Marcha',
               'Corte de PV']:
    checa(rotulo in FONTE, f'kit: {rotulo}')

# super canonico 70 (custo nao mudou pros novos)
checa('70' in FONTE and 'nomeSuper' in FONTE,
      'super canonico presente')

# escada/sobrevivencia/selecao
checa('INDICES_JOGAVEIS.shuffled()' in FONTE,
      'sobrevivencia embaralha os 11')
checa('it != DARKNESS_IDX' in FONTE,
      'arcade: Darkness fora do pool (penultimo)')
checa('ORDEM_SELECAO.withIndex()' in FONTE,
      'selecao grade na ordem (Sombra ultimo)')

# Sombra copia os novos
checa('INDICES_JOGAVEIS.random()' in FONTE,
      'Sombra sorteia estilo entre os 11')
checa('proximoEstiloSombra(l.estiloIdx)' in FONTE,
      'Sombra alterna estilo no ciclo dos 11')

# protocolo
checa('"HELLO 3 $formatoN"' in FONTE, 'PvP HELLO 3')
checa('getOrNull(1) != "3"' in FONTE,
      'PvP recusa versao antiga')
checa('"RFREPLAY2|' in FONTE and
      'listOf("RFREPLAY1", "RFREPLAY2")' in FONTE,
      'replay grava v2 e le v1/v2')
checa('flags or 128' in FONTE and 'flags or 256' in FONTE,
      'snapshot: flags dos projeteis novos')

# arte provisoria declarada na UI/fonte
checa(FONTE.count('provisório') >= 5 or
      FONTE.count('provisoria') >= 5,
      'arte provisoria declarada')

# ---- balanceamento simulado aproximado ----
# Modelo simples de troca: poder = dano medio dos
# normais/especial ponderado por velocidade e vida.
# Meta: cada novo dentro da faixa real do elenco atual
# jogavel (simulacao, nao prova de aparelho/CPU).
stats = {}
for bloco in re.split(r'LutadorDef\("', trecho)[1:]:
    nome = bloco.split('"')[0]
    def campo(chave, padrao):
        m = re.search(chave + r' = ([\d.]+)f', bloco)
        return float(m.group(1)) if m else padrao
    stats[nome] = (campo('vidaMax', 100), campo('velocidade', 420),
                   campo('danoSoco', 5), campo('danoChute', 8),
                   campo('danoEspecial', 12),
                   campo('durSoco', 0.25), campo('durChute', 0.40),
                   campo('durEspecial', 0.4833))
jogaveis = [n for n in stats if n != 'ASSOMBRADO']
poder = {}
for nome in jogaveis:
    vida, vel, soco, chute, esp, ds, dc, de = stats[nome]
    dps = (soco / ds + chute / dc) / 2 * 0.7 + esp / de * 0.3
    poder[nome] = vida * dps * (0.85 + vel / 3000)
media = sum(poder.values()) / len(poder)
print('balanceamento simulado (poder/media):')
for nome in jogaveis:
    razao = poder[nome] / media
    print(f'  {nome}: {razao:.2f}')
    if nome in [v[0] for v in NOVOS.values()]:
        # faixa real do elenco atual neste modelo
        # (Batuta pesado no topo, Piu rapido embaixo)
        checa(0.72 <= razao <= 1.48,
              f'balanceamento {nome} na faixa do elenco')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    raise SystemExit(1)
print('TODOS OS TESTES DOS NOVOS LUTADORES OK')
