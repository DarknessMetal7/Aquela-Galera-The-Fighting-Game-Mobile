#!/usr/bin/env python3
"""0.161.3: decisoes do Guigo (2026-12-20 17:13-17:15 -03).
1) Corredor do Terror = cenario do chefao Sombra (final do
   Arcade e onda do Sombra na Sobrevivencia), fora das opcoes/
   aleatorio/PvP/attract. ID interno 3 preservado (save/replay/
   snapshot antigos abrem sem crash; opcao salva 3 vira Aleatorio).
2) SOCD ultima apertada vence (last-input-priority) nos dois
   eixos, menus e luta; soltar a ultima volta pra outra segurada.
3) Plateia generica da Usina fica (sem mexer; so registro).
Substituicoes exatas, cada uma conferida 1x."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
KT_P = RAIZ / 'app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
GR_P = RAIZ / 'app/build.gradle.kts'
kt = KT_P.read_text()
gr = GR_P.read_text()


def troca(texto, velho, novo, nome):
    n = texto.count(velho)
    assert n == 1, f'{nome}: {n} ocorrencias'
    return texto.replace(velho, novo)


# ---------- cabecalho + versao ----------
kt = troca(kt, """/**
 *  Mobile 0.161.2 (TONTO COM 3a POSE DISTINTA):""",
"""/**
 *  Mobile 0.161.3 (DECISOES DO GUIGO 2026-12-20:
 *  TERROR DO CHEFAO + SOCD ULTIMA APERTADA +
 *  PLATEIA FICA): (1) Corredor do Terror sai dos
 *  cenarios comuns (opcoes/aleatorio/PvP/attract
 *  so giram Pratica/Usina do Metal/Praca da
 *  Roldao) e vira o cenario da luta do chefao
 *  Sombra -- etapa final do Arcade (1v1/2v2/3v3,
 *  vence ate a opcao fixa) e onda do Sombra na
 *  Sobrevivencia. ID interno 3 preservado: save
 *  antigo com Terror na opcao abre como
 *  Aleatorio sem crash, replay/snapshot antigos
 *  com cenario 3 seguem desenhando o Terror.
 *  (2) SOCD: vale a ULTIMA direcao apertada
 *  (last-input-priority) nos dois eixos, menus e
 *  luta, todas as fontes (dedo/tecla/analogico,
 *  amigo remoto, sequencia do boneco); soltar a
 *  ultima volta pra outra ainda segurada, sem
 *  re-disparar dash/pulo (bordas pelo bruto,
 *  idade da guarda pelo tras bruto, sem farm de
 *  defesa perfeita -- igual antes). Aperto dos
 *  dois lados no MESMO quadro: direita/baixo
 *  vencem (desempate deterministico). (3)
 *  Plateia generica da Usina do Metal FICA como
 *  esta (decisao dele; nada mexido nela).
 *  Dano/caixas/frame data/super 70/PvP/save 3
 *  slots+autosave/Carregar jogo salvo/Sombra
 *  apos zerar/narrador pt-BR intocados; folhas
 *  Darkness D, Batuta D, Nuscas D, Alex D, Piu C
 *  cordao reto, Mushi E, Sombra D, uma skin,
 *  proporcao do Darkness, sem raposa. Sem PNG
 *  novo. Teste tools/testar_terror_socd_v1613.py.
 *  Sem upload/link: ainda nao e a vez do Guigo
 *  testar, sem 100%/igual ao video.
 *  Mobile 0.161.2 (TONTO COM 3a POSE DISTINTA):""", 'cabecalho')
kt = troca(kt, 'VERSAO_JOGO = "0.161.2"', 'VERSAO_JOGO = "0.161.3"', 'versao kt')
gr = troca(gr, 'versionCode = 222', 'versionCode = 223', 'code')
gr = troca(gr, 'versionName = "0.161.2"', 'versionName = "0.161.3"', 'name')

# ---------- EstadoEntrada: canal SOCD ----------
kt = troca(kt, """class EstadoEntrada {
    var prevEsq = false
    var prevDir = false
    var prevCima = false
    var prevBaixo = false // 0.57.0 borda nova p/ mash
    var ultimoToqueDir = 0
    var ultimoToqueT = -1f
    var segurandoFrenteT = 0f
    fun reiniciar() {
        prevEsq = false; prevDir = false; prevCima = false
        prevBaixo = false
        ultimoToqueDir = 0; ultimoToqueT = -1f; segurandoFrenteT = 0f
    }
}""",
"""class EstadoEntrada {
    var prevEsq = false
    var prevDir = false
    var prevCima = false
    var prevBaixo = false // 0.57.0 borda nova p/ mash
    var ultimoToqueDir = 0
    var ultimoToqueT = -1f
    var segurandoFrenteT = 0f
    // 0.161.3 SOCD ultima apertada: bruto anterior do
    // canal + vencedor de cada eixo (-1 esq/cima,
    // 1 dir/baixo, 0 nenhum)
    var socdPrevBruto = emptySet<String>()
    var socdVenceH = 0
    var socdVenceV = 0
    fun reiniciar() {
        prevEsq = false; prevDir = false; prevCima = false
        prevBaixo = false
        ultimoToqueDir = 0; ultimoToqueT = -1f; segurandoFrenteT = 0f
        socdPrevBruto = emptySet(); socdVenceH = 0; socdVenceV = 0
    }
}""", 'estado entrada')

# ---------- resolver SOCD (substitui limparDirecoesSocd) ----------
velho_socd = kt[kt.index('    /** 0.77.0 LIMPEZA SOCD'):kt.index('    private fun entradaLutador')]
novo_socd = '''    /** 0.161.3 SOCD ULTIMA APERTADA (decisao do
     *  Guigo 2026-12-20, substitui o neutro da
     *  0.77.0): esquerda+direita (e cima+baixo)
     *  seguradas juntas, vale a ULTIMA direcao
     *  apertada no eixo; soltar a ultima volta
     *  pra outra se ainda segurada. O canal
     *  (EstadoEntrada) guarda o bruto anterior e
     *  o vencedor de cada eixo: borda de subida
     *  do bruto vira o vencedor; vencedor solto
     *  com o oposto segurado, o oposto reassume.
     *  Os dois lados subindo no MESMO quadro:
     *  direita/baixo vencem (desempate
     *  deterministico). Diagonal normal passa
     *  inteira. Vale pra toda fonte: local
     *  (recalcularDirecoes, canal socdLocal),
     *  amigo remoto e sequencia do boneco
     *  (canal do EstadoEntrada de cada um). */
    private fun resolverDirecoesSocd(
            dirs: Set<String>,
            canal: EstadoEntrada): Set<String> {
        val prev = canal.socdPrevBruto
        // borda de subida manda: ultima apertada vence
        if ("esq" in dirs && "esq" !in prev)
            canal.socdVenceH = -1
        if ("dir" in dirs && "dir" !in prev)
            canal.socdVenceH = 1
        if ("cima" in dirs && "cima" !in prev)
            canal.socdVenceV = -1
        if ("baixo" in dirs && "baixo" !in prev)
            canal.socdVenceV = 1
        // vencedor solto: o oposto segurado reassume
        if (canal.socdVenceH == -1 && "esq" !in dirs)
            canal.socdVenceH = if ("dir" in dirs) 1 else 0
        if (canal.socdVenceH == 1 && "dir" !in dirs)
            canal.socdVenceH = if ("esq" in dirs) -1 else 0
        if (canal.socdVenceV == -1 && "cima" !in dirs)
            canal.socdVenceV = if ("baixo" in dirs) 1 else 0
        if (canal.socdVenceV == 1 && "baixo" !in dirs)
            canal.socdVenceV = if ("cima" in dirs) -1 else 0
        // canal novo ja com direcao segurada (ex.:
        // apertados resolvido chegando na luta)
        if (canal.socdVenceH == 0)
            canal.socdVenceH = when {
                "dir" in dirs -> 1; "esq" in dirs -> -1
                else -> 0 }
        if (canal.socdVenceV == 0)
            canal.socdVenceV = when {
                "baixo" in dirs -> 1; "cima" in dirs -> -1
                else -> 0 }
        canal.socdPrevBruto = dirs.toSet()
        val limpas = mutableSetOf<String>()
        if (canal.socdVenceH == -1) limpas.add("esq")
        if (canal.socdVenceH == 1) limpas.add("dir")
        if (canal.socdVenceV == -1) limpas.add("cima")
        if (canal.socdVenceV == 1) limpas.add("baixo")
        return limpas
    }

'''
kt = kt.replace(velho_socd, novo_socd)

# entradaLutador le o resolvido do canal
kt = troca(kt, """        // 0.77.0 estado SEGURADO le o neutro SOCD;
        // as BORDAS (mash/dash/pulo/hop) leem a
        // direcao bruta: apertar o oposto nao cria
        // dash/pulo, soltar o oposto nao re-dispara
        // o que ja estava segurado e o mash conta
        // 1 por aperto novo, igual antes
        val limpas = limparDirecoesSocd(dirs)""",
"""        // 0.161.3 estado SEGURADO le o SOCD ultima
        // apertada do canal; as BORDAS (mash/dash/
        // pulo/hop) leem a direcao bruta: soltar a
        // vencedora nao re-dispara dash/pulo do que
        // ja estava segurado e o mash conta 1 por
        // aperto novo, igual antes
        val limpas = resolverDirecoesSocd(dirs, estado)""", 'entrada limpas')
kt = troca(kt, """        // 0.69.0 leitor do comando do SUPER (humano
        // local e amigo remoto no host, igual);
        // 0.77.0 le o neutro SOCD (oposto nao avanca
        // nem cancela o comando ao mesmo tempo)""",
"""        // 0.69.0 leitor do comando do SUPER (humano
        // local e amigo remoto no host, igual);
        // 0.161.3 le o SOCD ultima apertada""", 'super comentario')
kt = troca(kt, """        // Borda de subida BRUTA com a direcao ativa
        // no neutro: comecou a apertar agora (soltar
        // o oposto nao conta como toque novo)""",
"""        // Borda de subida BRUTA com a direcao ativa
        // no SOCD: comecou a apertar agora (soltar
        // a vencedora nao conta como toque novo)""", 'dash comentario')

# boneco: acao le o mesmo resolvido
kt = troca(kt, """        // 0.77.0 sequencia antiga pode ter bits
        // opostos salvos: a acao le o neutro SOCD
        val dirsLimpos = limparDirecoesSocd(dirs)""",
"""        // 0.161.3 sequencia antiga pode ter bits
        // opostos salvos: a acao le o SOCD ultima
        // apertada do canal do boneco (mesmo
        // resultado que a entradaLutador acabou de
        // resolver neste quadro)
        val dirsLimpos = resolverDirecoesSocd(dirs,
            entradaBoneco)""", 'boneco limpos')

# canal local + recalcularDirecoes
kt = troca(kt, """    // 0.77.0 SOCD: uniao BRUTA das fontes locais
    // (dedo+tecla+analogico) antes da limpeza --
    // as bordas (dash/pulo/hop/mash) leem daqui;
    // apertados guarda so o resultado limpo
    private val direcoesBrutasLocais =
        mutableSetOf<String>()""",
"""    // 0.77.0 SOCD: uniao BRUTA das fontes locais
    // (dedo+tecla+analogico) antes da resolucao --
    // as bordas (dash/pulo/hop/mash) leem daqui;
    // apertados guarda so o resultado resolvido
    // (0.161.3 ultima apertada, canal socdLocal)
    private val direcoesBrutasLocais =
        mutableSetOf<String>()
    private val socdLocal = EstadoEntrada()""", 'canal local')
kt = troca(kt, """     *  0.77.0: a uniao bruta fica em
     *  direcoesBrutasLocais (bordas dash/pulo/mash)
     *  e apertados recebe o neutro SOCD -- movimento,""",
"""     *  0.77.0: a uniao bruta fica em
     *  direcoesBrutasLocais (bordas dash/pulo/mash)
     *  e apertados recebe o SOCD resolvido
     *  (0.161.3 ultima apertada) -- movimento,""", 'recalcular doc')
kt = troca(kt, """        apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
        apertados.addAll(
            limparDirecoesSocd(direcoesBrutasLocais))""",
"""        apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
        apertados.addAll(resolverDirecoesSocd(
            direcoesBrutasLocais, socdLocal))""", 'recalcular resolve')
kt = troca(kt, """        apertados.clear()
        recalcularDirecoes()
        bufferNome = null; bufferTipo = 0; bufferT = 0f
        entradaLocal.reiniciar()""",
"""        apertados.clear()
        recalcularDirecoes()
        bufferNome = null; bufferTipo = 0; bufferT = 0f
        entradaLocal.reiniciar()
        socdLocal.reiniciar() // 0.161.3 canal SOCD""", 'sair limpa socd')

# leitor do SUPER e tipo da acao: dirs ja resolvidos
kt = troca(kt, """        // 0.77.0 neutro SOCD tambem aqui (convidado
        // le apertados, ja limpo; host manda limpas)
        val limpas = limparDirecoesSocd(dirs)""",
"""        // 0.161.3 dirs ja vem resolvido pelo SOCD
        // ultima apertada (apertados/entradaLutador)
        val limpas = dirs""", 'leitor super')
kt = troca(kt, """        // 0.75.0 dirs do quadro (boneco que grava/
        // reproduz); sem dirs, o apertado de sempre.
        // 0.77.0 neutro SOCD: cima+baixo nao solta
        // unico agachado, frente+tras vira especial
        // normal (antes cima/frente venciam sempre)
        val apert = limparDirecoesSocd(dirs ?: apertados)""",
"""        // 0.75.0 dirs do quadro (boneco que grava/
        // reproduz); sem dirs, o apertado de sempre.
        // 0.161.3 os dois ja vem resolvidos pelo
        // SOCD ultima apertada: cima+baixo vale a
        // ultima (unico ou forte), frente+tras idem
        val apert = dirs ?: apertados""", 'tipo acao')

# menu: repeticao de tecla so na direcao vencedora
kt = troca(kt, """        if (repeticoes > 0) {
            if (dir != null && !emLutaAtiva() &&
                tela != Tela.ATTRACT) navegarFoco(dir)
            return true
        }""",
"""        if (repeticoes > 0) {
            // 0.161.3 SOCD ultima apertada no menu:
            // repetir so vale pra direcao vencedora
            // (oposto segurado nao briga pelo foco)
            if (dir != null && dir in apertados &&
                !emLutaAtiva() &&
                tela != Tela.ATTRACT) navegarFoco(dir)
            return true
        }""", 'menu repeticao')

# ---------- cenario: Terror do chefao ----------
kt = troca(kt, """    private var cenarioOpcao = 0 // 0 aleatorio 1 pratica 2 usina 3 terror 4 praca da turma (0.80.0)""",
"""    // 0 aleatorio 1 pratica 2 usina 4 praca da Roldao;
    // 3 = Corredor do Terror, so do chefao (0.161.3,
    // fora das opcoes; ID preservado pro save antigo)
    private var cenarioOpcao = 0""", 'opcao comentario')
kt = troca(kt, """            cenarioOpcao = lerInt("op_cenario", 0)
                .coerceIn(0, 4) // 0.80.0 praca""",
"""            // 0.161.3 save antigo com Terror (3) na
            // opcao abre como Aleatorio, sem crash
            cenarioOpcao = lerInt("op_cenario", 0)
                .coerceIn(0, 4).let {
                    if (it == 3) 0 else it }""", 'opcao salva')
velho_esc = kt[kt.index('    /**\n     * Cenario da proxima luta'):kt.index('    private fun comecarPartida')]
novo_esc = '''    /**
     * Cenario da proxima luta (0.161.3, decisoes
     * do Guigo 2026-12-20): a luta do chefao
     * Sombra -- etapa final do Arcade e onda do
     * Sombra na Sobrevivencia (chefeAtivo) -- e
     * sempre no Corredor do Terror (3), vencendo
     * ate a opcao fixa. Nos comuns o Terror nao
     * entra: opcao fixa manda (Pratica/Usina/
     * Praca da Roldao), no Aleatorio a penultima
     * do Arcade (Darkness) e na Praca, a
     * Sobrevivencia alterna Praca/Usina por
     * vitoria e o resto sorteia entre os 3
     * comuns. So desenho/musica: o motor nao le
     * o palco.
     */
    private fun escolherCenario(): Int {
        if (modo == Modo.ARCADE && chefeAtivo) return 3
        if (cenarioOpcao in listOf(1, 2, 4))
            return cenarioOpcao
        if (sobrevivenciaAtivo && modo == Modo.ARCADE)
            return if (sobrevivenciaVitorias % 2 == 0) 4 else 2
        if (modo == Modo.ARCADE &&
            arcadeEtapa == arcadeTimesCpu.size - 1)
            return 4
        return listOf(1, 2, 4).random()
    }

'''
kt = kt.replace(velho_esc, novo_esc)
kt = troca(kt, """        pvpCenario = if (cenarioOpcao == 0) Random.nextInt(1, 5)
            else cenarioOpcao""",
"""        // 0.161.3 PvP so palco comum (Terror e do
        // chefao; opcao antiga 3 ja virou Aleatorio)
        pvpCenario = if (cenarioOpcao in listOf(1, 2, 4))
            cenarioOpcao else listOf(1, 2, 4).random()""", 'pvp cenario')
kt = troca(kt, """        // 0.52.0 cenario da demo nao repete o anterior
        cenarioOpcao = (1..4).filter {
            it != attractUltimoCenario }.random()""",
"""        // 0.52.0 cenario da demo nao repete o anterior
        // 0.161.3 demo so palco comum (sem Terror)
        cenarioOpcao = listOf(1, 2, 4).filter {
            it != attractUltimoCenario }.random()""", 'attract cenario')
kt = troca(kt, """                    4 -> when (cenarioOpcao) {
                        1 -> "Prática"; 2 -> "Usina do Metal"
                        3 -> "Terror"; 4 -> "Praça da Roldão"
                        else -> "Aleatório" }""",
"""                    4 -> when (cenarioOpcao) {
                        1 -> "Prática"; 2 -> "Usina do Metal"
                        4 -> "Praça da Roldão"
                        else -> "Aleatório" }""", 'opcoes rotulo')
kt = troca(kt, '''                    "opcao4" -> cenarioOpcao = (cenarioOpcao + 1) % 5''',
'''                    // 0.161.3 ciclo so dos comuns
                    // (Terror fora das opcoes)
                    "opcao4" -> cenarioOpcao = when (cenarioOpcao) {
                        0 -> 1; 1 -> 2; 2 -> 4; else -> 0 }''', 'opcoes ciclo')

# ---------- COMANDOS: textos novos ----------
kt = troca(kt, '''            "CENÁRIOS (OPÇÕES > Cenário): Prática · Usina do Metal · Corredor do Terror · Praça da Roldão (coreto, relógio, fonte e churrasco da turma) ou Aleatório — no Aleatório a penúltima luta do Arcade (Darkness) é na Praça e o chefão Sombra na Usina, e a Sobrevivência alterna Praça/Usina a cada vitória. O palco é só visual: não muda dano nem alcance",''',
'''            "CENÁRIOS (OPÇÕES > Cenário): Prática · Usina do Metal · Praça da Roldão (coreto, relógio, fonte e churrasco da turma) ou Aleatório — no Aleatório a penúltima luta do Arcade (Darkness) é na Praça, e a Sobrevivência alterna Praça/Usina a cada vitória. O Corredor do Terror não é cenário comum: é o palco da luta do chefão Sombra, no fim do Arcade e na onda dele na Sobrevivência. O palco é só visual: não muda dano nem alcance",''', 'comandos cenario')
kt = troca(kt, '''            "DIREÇÕES OPOSTAS (0.77.0): segurar ◀+▶ ou ▲+▼ ao mesmo tempo (teclado, controle ou dois dedos) anula o eixo — não anda nem defende até soltar um lado; soltou, o outro volta a valer na hora. Diagonal normal (▼+trás defende agachado) continua igual",''',
'''            "DIREÇÕES OPOSTAS: segurar ◀+▶ ou ▲+▼ ao mesmo tempo (teclado, controle ou dois dedos), vale a ÚLTIMA direção apertada — apertou o outro lado, ele passa a valer na hora; soltou ele, o lado que ficou segurado volta a valer. Diagonal normal (▼+trás defende agachado) continua igual",''', 'comandos socd')

# so a mencao historica do changelog da 0.77.0 fica
assert kt.count('limparDirecoesSocd') == 1, kt.count('limparDirecoesSocd')
KT_P.write_text(kt)
GR_P.write_text(gr)
print('Mobile 0.161.3 aplicado')
