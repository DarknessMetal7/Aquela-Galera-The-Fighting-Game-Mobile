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

// Intros aprovadas + Piu reais + sprites wc/cr via base64 em
// tools/: quem decodifica e o build.gradle.kts da raiz, na
// configuracao, antes da avaliacao deste modulo (o workflow novo
// nao sobe pela integracao, 403).
// NAO decodificar aqui: as tentativas neste script (tarefa
// preBuild em #233-#235 e configuracao em #236, run 52954673902)
// derrubaram o CI em ~13s no passo "APK debug", antes de compilar.
