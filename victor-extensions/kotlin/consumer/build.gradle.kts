plugins {
    kotlin("jvm") version "2.2.21"
    application
}
repositories { mavenCentral() }
dependencies {
    implementation(files("../build/libs/victor-extensions-0.1.0-preview.jar"))
    implementation("com.google.code.gson:gson:2.13.2")
}
application { mainClass.set("ReviewKt") }
