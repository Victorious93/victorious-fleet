plugins {
    kotlin("jvm") version "2.2.21"
}
group = "com.victorious"
version = "0.2.0-preview"
repositories { mavenCentral() }
kotlin {
    jvmToolchain(17)
    compilerOptions { jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_1_8) }
}
java {
    sourceCompatibility = JavaVersion.VERSION_1_8
    targetCompatibility = JavaVersion.VERSION_1_8
}
dependencies {
    implementation("com.google.code.gson:gson:2.13.2")
    testImplementation(kotlin("test-junit"))
}
tasks.test {
    inputs.dir("../examples")
    inputs.file("../victor_extensions.py")
    inputs.files("../publisher.py", "../publisher_test.py")
    testLogging { events("passed", "failed") }
}
