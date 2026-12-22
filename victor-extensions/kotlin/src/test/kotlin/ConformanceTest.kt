import com.victorious.extensions.*
import java.io.File
import kotlin.test.*

class ConformanceTest {
    @Test fun pythonAgreement() {
        val process = ProcessBuilder("python3", "vectors.py")
            .redirectError(ProcessBuilder.Redirect.INHERIT).start()
        var count = 0
        process.inputStream.bufferedReader().useLines { lines ->
            lines.forEach { line ->
                count++
                val parts = line.split('\t')
                val sources = parts.drop(2).map { item ->
                    val bytes = item.substringAfter(':').chunked(2).map { it.toInt(16).toByte() }.toByteArray()
                    PackageSource(item.substringBefore(':')) { bytes.inputStream() }
                }
                val actual = try {
                    VictorExtensions.review(parts[0], sources).joinToString(",") { it.id + ":" + it.sha256 }
                } catch (_: IllegalArgumentException) {
                    "REJECT"
                }
                assertEquals(parts[1], actual, "Python vector $count")
            }
        }
        assertEquals(0, process.waitFor())
        assertTrue(count >= 30)
    }

    @Test fun exposesTypedContent() {
        val files = listOf("review.vflow", "night.vtheme", "health.vext").map { name ->
            PackageSource(name) { File("../examples", name).inputStream() }
        }
        val result = VictorExtensions.review("VictorRoot", files)
        assertEquals("toolbox.summary", (result.first().content as Content.Card).source)
        assertEquals("#68DFBD", (result[1].content as Content.Theme).accent)
        assertEquals(listOf("toolbox.summary", "modules.summary"), (result.last().content as Content.Flow).steps)
    }

    @Test fun closesAndBoundsInput() {
        var closed = false
        val stream = object : java.io.ByteArrayInputStream(ByteArray(70000)) {
            override fun close() { closed = true }
        }
        val source = PackageSource("bad.vext") { stream }
        assertFailsWith<IllegalArgumentException> { VictorExtensions.review("VictorRoot", listOf(source)) }
        assertTrue(closed)
        assertEquals(70000 - 65537, stream.available())
        assertFailsWith<IllegalArgumentException> { VictorExtensions.review("VictorRoot", List(129) { source }) }
    }
}
