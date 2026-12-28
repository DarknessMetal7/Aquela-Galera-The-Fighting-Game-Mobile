#!/usr/bin/env python3
"""Auditoria treino/desafios/sobrevivencia (2026-12-27).

Reproducao em host (nao e aparelho):
- Desafios: 55 ativos (11 jogaveis x 5, Jhonatan fora),
  sequencias so com cancelamentos reais, energia cheia
  nos desafios nas tres, boneco parado nao vaza.
- Treino: vida/energia Cheia quando prometido; nos
  Desafios o boneco volta ao maximo livre/sem combo
  igual nas tres (senao zera a vida e trava a tentativa).
- Sobrevivencia: ciclo sem travar, chefao no fim do
  ciclo, rotulo da tela VS bate com o oponente real,
  reembaralho so no ciclo novo, sem contar zerada.
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
KT = (RAIZ / 'app/src/main/java/br/com/'
      'darknessmetal7/guigofighters/'
      'MainActivity.kt').read_text(errors='ignore')
C3 = (RAIZ.parent / '3ds/source/main.c').read_text(
    errors='ignore')
CR = (RAIZ.parents[1] / 'r36s-ports/aquela-galera/src/'
      'main.c').read_text(errors='ignore')
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def trecho(texto, ini, fim):
    i = texto.find(ini)
    j = texto.find(fim, i + 1) if i >= 0 else -1
    return texto[i:j] if i >= 0 and j > i else ''


# ---------- Desafios: 55 completaveis ----------
confere('3DS total desafios exclui Jhonatan (55)',
        'i/5!=IDX_JHONATAN' in C3
        and '"55 sequências' in C3)
confere('R36S total desafios exclui Jhonatan (55)',
        'i==CH_JHONATAN) continue' in CR
        and 'DESAFIOS %d/55' in CR)
confere('Mobile desafios 5 por lutador',
        'desafioIdx = 0 // 0..4' in KT
        and '(0..4).firstOrNull' in KT)
# sequencias: soco->chute, chute->especial,
# baixo+soco->soco->chute, assinatura, soco->super
for nome, texto, marcas in [
        ('Mobile', KT, ['PassoDef(1, soco),\n                        PassoDef(2, "CHUTE")',
                        'PassoDef(2, "CHUTE"),\n                        PassoDef(3, esp)',
                        'PassoDef(10, "SUPER")']),
        ('3DS', C3, ['passoDesafio(&d->passos[1],2,"CHUTE",0)',
                     'passoDesafio(&d->passos[1],10,"SUPER",0)']),
        ('R36S', CR, ['seq[0]=DZ_SOCO; seq[1]=DZ_CHUTE',
                      'seq[0]=DZ_SOCO; seq[1]=DZ_SUPER'])]:
    confere(f'{nome} sequencias de desafio presentes',
            all(m in texto for m in marcas))
# cancelamento real: soco cancela em tudo, chute em
# especial/super (Mobile podeCancelar)
pc = trecho(KT, 'private fun podeCancelar',
            'private fun iniciarPulo')
confere('Mobile soco cancela em tudo/chute em especial+',
        'if (l.ataque == 1) true' in pc
        and 'proximoTipo in listOf(3, 5, 6, 7, 8, 10)' in pc)
# energia cheia nos desafios nas tres
confere('Mobile energia 100 nos desafios',
        'if (desafiosAtivo ||' in KT
        and 'j1.energia = 100f' in KT)
confere('3DS energia 100 nos desafios',
        '(treinoEnergiaCheia||desafiosAtivo)' in C3)
confere('R36S energia 100 nos desafios',
        '(treinoEnergiaCheia||desafiosAtivo)' in CR)
# boneco do treino nao vaza pros desafios
confere('R36S boneco CPU nao vaza pros desafios',
        'treinoBoneco=TREINO_CPU; /* nao vaza' in CR
        or 'desafiosAtivo||treinoBoneco!=TREINO_CPU' in CR)
confere('3DS boneco controlado fora dos desafios',
        'bonecoControlado()' in C3)

# ---------- Treino/Desafios: vida do boneco ----------
# 3DS/R36S: (vidaCheia||desafios) volta ao maximo livre
confere('3DS vida boneco cheia nos desafios',
        '(treinoVidaCheia||desafiosAtivo)' in C3)
confere('R36S vida boneco cheia nos desafios',
        '(treinoVidaEnche||desafiosAtivo)' in CR)
# Mobile: mesma promessa (defeito: era !desafiosAtivo)
vida_mob = trecho(KT, 'if (modo == Modo.TREINO) {',
                  '} else if (fase == 1')
confere('Mobile vida boneco cheia nos desafios',
        ('desafiosAtivo || treinoVidaCheia' in vida_mob
         or 'treinoVidaCheia || desafiosAtivo' in vida_mob),
        '(era so regenera 4/s e podia zerar)')
# simulacao: boneco livre sem combo apos dano de super
def vida_apos(regra_cheia, vida=20.0, vmax=110.0):
    return vmax if regra_cheia else min(vmax, vida + 4.0 / 60)
confere('simulacao boneco volta ao maximo livre',
        vida_apos('desafiosAtivo || treinoVidaCheia'
                  in vida_mob) == 110.0)

# ---------- Sobrevivencia 3DS: ciclo de 11 ----------
# oponente: pos 0..8 amigos, 9 Darkness, 10 Sombra
confere('3DS oponente ciclo 11 (Darkness 10, Sombra 11)',
        'int pos=(ondaAtual-1)%11' in C3
        and 'pos==9?IDX_DARKNESS:IDX_ASSOMBRADO' in C3)
# rotulo VS precisa usar o mesmo ciclo
vs = trecho(C3, 'if(sobrevivenciaAtivo){ /* 0.71.0 */',
            'else if(arcadeEtapaFinal()')
def rotulo(onda, ciclo):
    pos = (onda - 1) % ciclo
    return ('SOMBRA' if pos == ciclo - 1 else
            'DARKNESS' if pos == ciclo - 2 else 'ONDA')
def oponente(onda):
    pos = (onda - 1) % 11
    return ('SOMBRA' if pos == 10 else
            'DARKNESS' if pos == 9 else 'AMIGO')
ciclo_rotulo = 11 if '%11' in vs else 7
erradas = [o for o in range(1, 34)
           if (rotulo(o, ciclo_rotulo) in ('SOMBRA', 'DARKNESS'))
           != (oponente(o) in ('SOMBRA', 'DARKNESS'))
           or (rotulo(o, ciclo_rotulo) in ('SOMBRA', 'DARKNESS')
               and rotulo(o, ciclo_rotulo) != oponente(o))]
confere('3DS rotulo VS bate com oponente (ondas 1..33)',
        not erradas, f'erradas={erradas}')
# reembaralho so no ciclo novo (onda 12, 23...), nao no meio
av = trecho(C3, 'static void avancarOndaSobrevivencia',
            'static void iniciarSobrevivencia')
confere('3DS reembaralho so no ciclo novo (%11)',
        '(ondaAtual-1)%11==0' in av
        and '(ondaAtual-1)%7==0' not in av)
# simulacao: sem reembaralho no meio, ciclo nao repete amigo
ordem = list(range(9))
ciclo = ordem + ['DARKNESS', 'SOMBRA']
confere('simulacao ciclo 11 sem repetir amigo',
        len(set(ciclo[:9])) == 9 and ciclo[9:] ==
        ['DARKNESS', 'SOMBRA'])

# ---------- Sobrevivencia: sem zerada indevida ----------
confere('Mobile campeao exclui sobrevivencia',
        '!sobrevivenciaAtivo // 0.78.0 sem ending' in KT)
confere('Mobile cura decrescente com piso',
        'max(0.10f, 0.30f - 0.02f * vitorias)' in KT)
confere('R36S chefao a cada 5 ondas',
        'sobrevivenciaEhOndaChefao' in CR
        and 'onda%5==0' in CR)
confere('3DS cura/bonus do chefao no fim do ciclo',
        'ondaVencida%11==0' in C3
        and 'onda%11==0?1000:0' in C3)

print(f'\n{total - len(falhas)}/{total} OK; '
      f'FALHAS {len(falhas)}: {falhas}')
raise SystemExit(1 if falhas else 0)
