#!/usr/bin/env python3
"""Correcao 2026-12-22 (Mobile): grade/selecao rotulava
ASSOMBRADO (id interno) em vez de SOMBRA, e o HUD mostrava
"COMBINACAO DE 2 GOLPES!" antes do 1o marco do narrador
(3/5/7+). Id interno/save/PvP/replay intactos. Teste
focado de fonte + simulacao das regras; sem declarar
pronto, sem teste em aparelho."""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def codigo(fonte):
    return '\n'.join(
        l for l in fonte.splitlines()
        if not l.strip().startswith(('//', '*', '/*')))


COD = codigo(KT)

# ---- id interno preservado (save/PvP/replay) ----
confere('id interno ASSOMBRADO mantido no def/idx',
        'LutadorDef("ASSOMBRADO"' in COD and
        'indexOfFirst { it.nome == "ASSOMBRADO" }' in COD and
        'pasta = "sombra"' in COD)
confere('nomeCompleto visivel SOMBRA, O CHEFAO',
        'nomeCompleto = "SOMBRA, O CHEFÃO"' in COD)
confere('nomeVisivel mapeia ASSOMBRADO -> SOMBRA',
        'if (def.nome == "ASSOMBRADO") "SOMBRA"' in COD)

# ---- grade/selecao e demais rotulos visiveis ----
confere('celula da grade usa nomeVisivel(def)',
        'texto(c, nomeVisivel(def), r.centerX(),' in COD)
confere('nenhum texto() desenhando def.nome direto',
        not re.search(r'texto\w*\(c,(?!\s*when \()'
                      r'[^)]*\.def\.nome[,)]', COD) and
        'texto(c, def.nome' not in COD)
confere('nomeExibido nunca devolve o id antigo',
        'if (l.assombrado) "SOMBRA" else nomeVisivel(l.def)'
        in COD)
confere('sem aviso escrito da copia (Guigo 2026-12-22)',
        'SOMBRA COPIA' not in COD and
        'avisoAssombradoTexto = ""' in COD)
# 2026-12-22 Guigo: nao aparece escrito o que copiou
confere('HUD sem escrito do estilo copiado',
        '"estilo ${nomeVisivel(j1.def)}"' not in COD and
        '"estilo ${nomeVisivel(j2.def)}"' not in COD and
        'SOMBRA COPIA' not in COD)
visiveis = [l for l in COD.splitlines()
            if re.search(r'"[^"]*(ASSOMBRADO|Assombrado)', l)
            and '== "ASSOMBRADO"' not in l
            and '!= "ASSOMBRADO"' not in l
            and 'LutadorDef("ASSOMBRADO"' not in l
            and 'indexOfFirst' not in l
            and '"ASSOMBRADO" ->' not in l
            and 'replace("ASSOMBRADO"' not in l
            and 'replace("Assombrado"' not in l
            and 'avisoAssombrado' not in l]
confere('nenhum literal visivel ASSOMBRADO/Assombrado',
        not visiveis, str(visiveis[:3]))
confere('texto antigo normalizado (recorde/replay/PvP)',
        'fun normalizarNomeSombra' in COD and
        'anuncio = normalizarNomeSombra(campos[11])' in COD and
        'normalizarNomeSombra(cab[9].take(80))' in COD)
confere('recorde novo grava nomeVisivelIdx',
        'nomeVisivelIdx(selJogador))' in COD)

# simulacao do rotulo da grade a partir do mapeamento
def nome_visivel(nome):
    return 'SOMBRA' if nome == 'ASSOMBRADO' else nome


confere('sim: celula do chefao le SOMBRA, outros iguais',
        nome_visivel('ASSOMBRADO') == 'SOMBRA' and
        nome_visivel('DARKNESS') == 'DARKNESS' and
        nome_visivel('PV') == 'PV')

# ---- HUD combo: nada de combinacao de 2 ----
m = re.search(r'if \(comboHits >= (\d+) && comboT > 0f\) '
              r'desenharComboGrande\(c\)', COD)
confere('chamada do HUD combo com limiar 3',
        m is not None and m.group(1) == '3',
        m.group(0) if m else 'sem chamada')
confere('sem chamada do HUD combo a partir de 2',
        'comboHits >= 2 && comboT > 0f' not in COD)
bloco = COD.split('private fun desenharComboGrande')[1][:1600]  # 19:04 janela maior: comentario da emocao do narrador empurrou o texto pra alem de 900
confere('guarda interna comboHits < 3 no desenho',
        'if (comboHits < 3) return' in bloco and
        '"COMBINAÇÃO DE"' in bloco and
        '"$comboHits GOLPES!"' in bloco)
confere('marcos do narrador 3/5/7+ intactos',
        'comboHits >= 7 -> 7 + (comboHits - 7) / 3 * 3'
        in COD and 'comboHits >= 5 -> 5' in COD and
        'comboHits >= 3 -> 3' in COD and
        'if (marco == 0 || marco <= marcoNarradorAnunciado)'
        in COD)

limiar = int(m.group(1)) if m else -1
mostra = [h for h in range(0, 13) if h >= limiar]
confere('sim: HUD combo aparece so de 3 em diante',
        mostra == list(range(3, 13)), str(mostra))


def marco(hits):
    if hits >= 7:
        return 7 + (hits - 7) // 3 * 3
    if hits >= 5:
        return 5
    if hits >= 3:
        return 3
    return 0


anunciados, ultimo = [], 0
for hits in range(1, 13):
    mk = marco(hits)
    if mk and mk > ultimo:
        anunciados.append(mk)
        ultimo = mk
confere('sim: narrador fala 3, 5, 7, 10 (nunca 2)',
        anunciados == [3, 5, 7, 10], str(anunciados))

# ---- contagem/dano/protocolo intactos ----
confere('contagem do combo intacta (sobe desde o 1o)',
        'if (continuaCombo) comboHits++ else {' in COD and
        'comboHits = 1; comboLado = ladoAtacante' in COD)
confere('snapshot PvP do combo intacto',
        '"$comboHits|$comboT|$comboTextoT|$vencedorIdx|'
        '$anuncio|"' in COD)

print(f'\n{total - len(falhas)}/{total} OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
