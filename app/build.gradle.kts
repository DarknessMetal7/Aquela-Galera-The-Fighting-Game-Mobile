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

// Intros aprovadas + Piu reais via base64 em tools/: decodifica na configuracao.
val raizProjeto = rootProject.projectDir
val pastaApp = projectDir
val decodificadorBase64 = java.util.Base64.getMimeDecoder()
fun gravarAssetBase64(origens: List<String>, destino: String) {
    val texto = StringBuilder()
    for (origem in origens) {
        texto.append(java.io.File(raizProjeto, origem).readText())
    }
    val alvo = java.io.File(pastaApp, destino)
    alvo.parentFile.mkdirs()
    alvo.writeBytes(decodificadorBase64.decode(texto.toString()))
    println("Asset decodificado: " + alvo.name + " " + alvo.length() + " bytes")
}
gravarAssetBase64(listOf("tools/intro_usina.mp4.b64.part00","tools/intro_usina.mp4.b64.part01","tools/intro_usina.mp4.b64.part02","tools/intro_usina.mp4.b64.part03","tools/intro_usina.mp4.b64.part04","tools/intro_usina.mp4.b64.part05"), "src/main/res/raw/intro_usina.mp4")
gravarAssetBase64(listOf("tools/intro_garage.mp4.b64.part00","tools/intro_garage.mp4.b64.part01","tools/intro_garage.mp4.b64.part02","tools/intro_garage.mp4.b64.part03","tools/intro_garage.mp4.b64.part04","tools/intro_garage.mp4.b64.part05","tools/intro_garage.mp4.b64.part06"), "src/main/res/raw/intro_garage.mp4")
gravarAssetBase64(listOf("tools/intro_amarelinho.mp4.b64.part00","tools/intro_amarelinho.mp4.b64.part01","tools/intro_amarelinho.mp4.b64.part02","tools/intro_amarelinho.mp4.b64.part03","tools/intro_amarelinho.mp4.b64.part04","tools/intro_amarelinho.mp4.b64.part05"), "src/main/res/raw/intro_amarelinho.mp4")
gravarAssetBase64(listOf("tools/piu-pato.wav.b64"), "src/main/assets/piu/pato.wav")
gravarAssetBase64(listOf("tools/vozes.adpcm.b64"), "src/main/assets/narrador/vozes.adpcm")
