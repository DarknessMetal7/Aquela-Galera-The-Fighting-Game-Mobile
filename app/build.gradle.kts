plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "br.com.darknessmetal7.guigofighters"
    compileSdk = 35

    defaultConfig {
        applicationId = "br.com.darknessmetal7.guigofighters"
        minSdk = 26
        targetSdk = 35
        versionCode = 680
        versionName = "0.617.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

kotlin {
    compilerOptions {
        jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17)
    }
}

// Sem dependencias externas: jogo leve, tudo desenhado por codigo.
// INTERNET/Wi-Fi Direct/Bluetooth so pro PvP 2 jogadores.

// Intros aprovadas + Piu reais via base64 em tools/ (binario nao sobe
// pela integracao): decodifica antes de compilar, sempre por cima.
val raizProjeto = rootProject.projectDir
val pastaApp = projectDir
tasks.register("decodificarAssetsBase64") {
    doLast {
        val raiz = raizProjeto
        fun decodificar(partes: List<java.io.File>, destino: java.io.File) {
            destino.parentFile.mkdirs()
            val texto = partes.sortedBy { it.name }.joinToString("") { it.readText() }
            destino.writeBytes(java.util.Base64.getMimeDecoder().decode(texto))
            println("Asset decodificado: ${destino.name} ${destino.length()} bytes")
        }
        for (nome in listOf("usina", "garage", "amarelinho")) {
            val partes = java.io.File(raiz, "tools").listFiles { f -> f.name.startsWith("intro_$nome.mp4.b64.part") }!!.toList()
            decodificar(partes, java.io.File(pastaApp, "src/main/res/raw/intro_$nome.mp4"))
        }
        decodificar(listOf(java.io.File(raiz, "tools/piu-pato.wav.b64")), java.io.File(pastaApp, "src/main/assets/piu/pato.wav"))
        decodificar(listOf(java.io.File(raiz, "tools/vozes.adpcm.b64")), java.io.File(pastaApp, "src/main/assets/narrador/vozes.adpcm"))
    }
}
tasks.named("preBuild") { dependsOn("decodificarAssetsBase64") }
