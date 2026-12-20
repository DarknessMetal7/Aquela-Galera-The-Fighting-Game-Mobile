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
        versionCode = 222
        versionName = "0.161.2"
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
