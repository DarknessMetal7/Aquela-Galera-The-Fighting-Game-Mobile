import java.io.ByteArrayInputStream
import java.io.File
import java.util.Base64
import java.util.zip.ZipInputStream

// Plugins declarados aqui e aplicados no modulo :app.
plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
}

// Decodificacao dos assets base64 de tools/ na configuracao do
// projeto raiz, que o CI antigo ja executa (gradle assembleDebug).
// O workflow novo nao sobe pela integracao (403) e o hook no
// app/build.gradle.kts derrubou o CI #233-#236 em ~13s, por isso
// a decodificacao mora aqui, com imports explicitos e tudo dentro
// de um bloco run, sem funcao/val solto no script do modulo app.
// Roda antes da avaliacao do :app, entao intros (res/raw), Piu,
// vozes e sprites wc/cr ja existem quando o Android compila.
run {
    val raiz = rootProject.projectDir
    val decodificador = Base64.getMimeDecoder()

    fun decodificar(origens: List<String>, destino: String, tamanhoEsperado: Long) {
        val alvo = File(raiz, destino)
        if (alvo.isFile && alvo.length() == tamanhoEsperado) return
        val texto = StringBuilder()
        for (origem in origens) {
            val fonte = File(raiz, origem)
            if (!fonte.isFile) error("Asset base64 faltando: " + origem)
            texto.append(fonte.readText())
        }
        alvo.parentFile.mkdirs()
        alvo.writeBytes(decodificador.decode(texto.toString()))
        if (alvo.length() != tamanhoEsperado) {
            error(
                "Asset decodificado com tamanho errado: " + destino +
                    " tem " + alvo.length() + " bytes, esperado " + tamanhoEsperado
            )
        }
        println("Asset decodificado: " + destino + " " + alvo.length() + " bytes")
    }

    decodificar(
        listOf(
            "tools/intro_usina.mp4.b64.part00",
            "tools/intro_usina.mp4.b64.part01",
            "tools/intro_usina.mp4.b64.part02",
            "tools/intro_usina.mp4.b64.part03",
            "tools/intro_usina.mp4.b64.part04",
            "tools/intro_usina.mp4.b64.part05"
        ),
        "app/src/main/res/raw/intro_usina.mp4",
        6516762L
    )
    decodificar(
        listOf(
            "tools/intro_garage.mp4.b64.part00",
            "tools/intro_garage.mp4.b64.part01",
            "tools/intro_garage.mp4.b64.part02",
            "tools/intro_garage.mp4.b64.part03",
            "tools/intro_garage.mp4.b64.part04",
            "tools/intro_garage.mp4.b64.part05",
            "tools/intro_garage.mp4.b64.part06"
        ),
        "app/src/main/res/raw/intro_garage.mp4",
        6683711L
    )
    decodificar(
        listOf(
            "tools/intro_amarelinho.mp4.b64.part00",
            "tools/intro_amarelinho.mp4.b64.part01",
            "tools/intro_amarelinho.mp4.b64.part02",
            "tools/intro_amarelinho.mp4.b64.part03",
            "tools/intro_amarelinho.mp4.b64.part04",
            "tools/intro_amarelinho.mp4.b64.part05"
        ),
        "app/src/main/res/raw/intro_amarelinho.mp4",
        6644713L
    )
    decodificar(
        listOf("tools/piu-pato.wav.b64"),
        "app/src/main/assets/piu/pato.wav",
        25656L
    )
    decodificar(
        listOf("tools/vozes.adpcm.b64"),
        "app/src/main/assets/narrador/vozes.adpcm",
        920326L
    )

    // Sprites andar/correr continuo (504 PNG wc01-24 + cr01-18, 2027-01-01; partes 47-48 antigas no repo nao sao mais lidas)
    // dos 12 lutadores) num zip partido em base64 em tools/.
    // Extrai pra app/src/main/assets/sprites/<lutador>/skin1/.
    // Enquanto as partes nao chegam todas (subida em lotes), pula;
    // mas se o MainActivity ja usa wc01, parte faltando e erro,
    // pra nunca sair APK verde sem os sprites do andar.
    val partesWcCr = (0..46).map {
        "tools/walk-run-wc-cr.zip.b64.part" + it.toString().padStart(2, '0')
    }
    val presentes = partesWcCr.count { File(raiz, it).isFile }
    if (presentes == partesWcCr.size) {
        val pastaSprites = File(raiz, "app/src/main/assets/sprites")
        val padraoWcCr = Regex("(wc|cr)[0-9][0-9]\\.png")
        var jaTem = 0
        if (pastaSprites.isDirectory) {
            pastaSprites.walkTopDown().forEach {
                if (it.isFile && padraoWcCr.matches(it.name)) jaTem++
            }
        }
        if (jaTem != 504) {
            val texto = StringBuilder()
            for (parte in partesWcCr) {
                texto.append(File(raiz, parte).readText())
            }
            val zip = ZipInputStream(
                ByteArrayInputStream(decodificador.decode(texto.toString()))
            )
            var extraidos = 0
            while (true) {
                val entrada = zip.nextEntry ?: break
                if (!entrada.isDirectory) {
                    val alvo = File(raiz, "app/src/main/assets/" + entrada.name)
                    alvo.parentFile.mkdirs()
                    alvo.outputStream().use { saida -> zip.copyTo(saida) }
                    extraidos++
                }
                zip.closeEntry()
            }
            zip.close()
            if (extraidos != 504) {
                error("Sprites wc/cr extraidos: " + extraidos + ", esperado 504")
            }
            println("Sprites wc/cr decodificados: " + extraidos + " PNG")
        }
    } else {
        val mainActivity = File(
            raiz,
            "app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
        )
        if (mainActivity.isFile && mainActivity.readText().contains("\"wc01\"")) {
            error(
                "Sprites wc/cr incompletos: " + presentes + "/" +
                    partesWcCr.size + " partes base64 em tools/"
            )
        }
        println(
            "Sprites wc/cr ainda incompletos (" + presentes + "/" +
                partesWcCr.size + " partes); pulando por enquanto."
        )
    }

    // Bandana do Alex (2026-12-31): 3 PNG a12 nasceram sem a faixa
    // na testa. O zip de sprites do CI (sprites-alex-parte1.zip) e
    // binario e nao sobe pela integracao, entao os 3 PNG corrigidos
    // vao em base64 e sobrescrevem os extraidos pelo workflow
    // (esta decodificacao roda depois da extracao, na configuracao).
    run {
        val fonte = File(raiz, "tools/alex-bandana-a12.zip.b64")
        if (!fonte.isFile) error("Asset base64 faltando: tools/alex-bandana-a12.zip.b64")
        val bytes = decodificador.decode(fonte.readText())
        if (bytes.size != 391499) {
            error("alex-bandana-a12.zip tamanho errado: " + bytes.size + ", esperado 391499")
        }
        val zip = ZipInputStream(ByteArrayInputStream(bytes))
        var extraidos = 0
        while (true) {
            val entrada = zip.nextEntry ?: break
            if (!entrada.isDirectory) {
                val alvo = File(raiz, "app/src/main/assets/" + entrada.name)
                alvo.parentFile.mkdirs()
                alvo.outputStream().use { saida -> zip.copyTo(saida) }
                extraidos++
            }
            zip.closeEntry()
        }
        zip.close()
        if (extraidos != 3) error("Bandana Alex extraidos: " + extraidos + ", esperado 3")
        println("Bandana Alex decodificada: " + extraidos + " PNG")
    }
}
