import com.victorious.extensions.*
import java.io.File
import java.nio.file.Files
import java.security.KeyPairGenerator
import java.security.Signature
import java.security.spec.ECGenParameterSpec
import java.util.concurrent.Executors
import kotlin.test.*

class PublisherTest {
    private fun key() = KeyPairGenerator.getInstance("EC").apply {
        initialize(ECGenParameterSpec("secp256r1"))
    }.generateKeyPair()
    private val signer = key()
    private val pins = mutableMapOf("demo.health" to signer.public.encoded, "demo.review" to signer.public.encoded)
    private val session = PublisherSession("VictorRoot") { _, id -> pins[id] }
    private val cap = "toolbox.summary"

    private fun signed(name: String): SignedPackage {
        val raw = File("../examples", name).readBytes()
        val s = Signature.getInstance("SHA256withECDSA")
        s.initSign(signer.private)
        s.update("VictorExtensions/v1\u0000".toByteArray())
        s.update(raw)
        return SignedPackage(name, raw, s.sign())
    }

    @Test fun pythonToJvm() {
        val dir = Files.createTempDirectory("publisher").toFile()
        try {
            assertEquals(0, ProcessBuilder(System.getenv("PUBLISHER_PYTHON") ?: "python3",
                "../publisher_test.py", "--fixture", dir.path).inheritIO().start().waitFor())
            pins["demo.health"] = File(dir, "publisher.der").readBytes()
            val pkg = SignedPackage("health.vext", File(dir, "health.vext").readBytes(),
                File(dir, "health.sig").readBytes())
            val item = session.review(listOf(pkg)).single()
            assertEquals("demo.health", item.manifest.id)
            assertFalse(session.consume(item, cap))
        } finally { dir.deleteRecursively() }
    }

    @Test fun noImplicitOrReusableGrant() {
        val item = session.review(listOf(signed("health.vext"))).single()
        assertFalse(session.approveOnce(item, "modules.summary"))
        assertTrue(session.approveOnce(item, cap))
        assertFalse(session.approveOnce(item, cap))
        assertTrue(session.revoke(item, cap))
        assertFalse(session.consume(item, cap))
        assertTrue(session.approveOnce(item, cap))
        val pool = Executors.newFixedThreadPool(4)
        try {
            assertEquals(1, List(12) { pool.submit<Boolean> { session.consume(item, cap) } }.count { it.get() })
        } finally { pool.shutdownNow() }
    }

    @Test fun failedReplacementDropsOldApproval() {
        val pkg = signed("health.vext")
        val item = session.review(listOf(pkg)).single()
        assertTrue(session.approveOnce(item, cap))
        assertFails { session.review(listOf(SignedPackage(pkg.filename, pkg.bytes + 32.toByte(), pkg.signature))) }
        assertFalse(session.consume(item, cap))
        pins["demo.health"] = key().public.encoded
        assertFails { session.review(listOf(pkg)) }
        pins.clear()
        assertFails { session.review(listOf(pkg)) }
    }

    @Test fun dependencyRevocationAndSessionIsolation() {
        val batch = listOf(signed("review.vflow"), signed("health.vext"))
        val items = session.review(batch)
        val flow = items.last()
        assertTrue(session.approveOnce(flow, cap))
        assertFalse(session.consume(items.first(), cap))
        val other = PublisherSession("VictorRoot") { _, id -> pins[id] }
        other.review(batch)
        assertFalse(other.approveOnce(flow, cap))
        pins.remove("demo.health")
        assertFalse(session.consume(flow, cap))
        pins["demo.health"] = signer.public.encoded
        assertFalse(session.approveOnce(flow, cap))
        session.review(batch)
        assertFalse(session.approveOnce(flow, cap))
    }
}
