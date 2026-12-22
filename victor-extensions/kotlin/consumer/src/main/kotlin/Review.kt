import com.victorious.extensions.Content
import com.victorious.extensions.PackageSource
import com.victorious.extensions.VictorExtensions
import java.io.File

fun main() {
    val examples = File("../../examples")
    val batches = mapOf(
        "VictorRoot" to listOf("review.vflow", "night.vtheme", "health.vext"),
        "VictorFiles" to listOf("archive.vext"),
        "VictorSuite" to listOf("plugins.vflow")
    )
    for ((host, names) in batches) {
        val sources = names.map { name -> PackageSource(name) { File(examples, name).inputStream() } }
        val result = VictorExtensions.review(host, sources)
        check(result.size == names.size)
        for (manifest in result) {
            val kind = when (manifest.content) {
                is Content.Card -> "card"
                is Content.Theme -> "theme"
                is Content.Flow -> "flow"
            }
            println("$host reviewed $kind ${manifest.id} ${manifest.sha256}")
        }
    }
}
