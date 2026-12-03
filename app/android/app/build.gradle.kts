// Quiz Bíblico ARC-1911 - app Android de TESTE (WebView que abre a tela única app/ui).
// A pasta app/ui é copiada para os assets em cada build (tarefa copiarUi); não duplique à mão.
plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
}

val pastaUi = rootProject.file("../ui")
val assetsGerados = layout.buildDirectory.dir("quizAssets")

val copiarUi = tasks.register<Sync>("copiarUi") {
    from(pastaUi)
    into(assetsGerados.map { it.dir("ui") })
}

android {
    namespace = "com.romulocsr.quizbiblico"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.romulocsr.quizbiblico"
        minSdk = 24
        targetSdk = 34
        versionCode = 2
        versionName = "0.2-teste"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
    kotlinOptions {
        jvmTarget = "11"
    }
    sourceSets {
        getByName("main") {
            assets.srcDir(assetsGerados)
        }
    }
}

tasks.named("preBuild") { dependsOn(copiarUi) }
tasks.matching { it.name.endsWith("Assets") || it.name.startsWith("lint") }.configureEach {
    if (name != "copiarUi") dependsOn(copiarUi)
}
