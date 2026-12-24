# Publisher review · SDK 0.2.0 preview

The host controls the mapping from an exact host and package ID to one approved public key. Enroll the key through a separate trusted channel. Never enroll a key from the package itself. Signature verification confirms use of that key, without establishing real-world identity or safety.

## Signing offline

Use Python 3.10+ with cryptography installed. Keep the encrypted P-256 PEM private key outside the repository and use the corresponding X.509 SubjectPublicKeyInfo DER public key for verification. From victor-extensions, with your own keys in the paths below, run

```sh
python3 publisher.py sign examples/health.vext health.sig "$HOME/keys/publisher.pem"
python3 publisher.py verify examples/health.vext health.sig "$HOME/keys/publisher.der" --host VictorRoot --id demo.health
```

The password prompt is interactive. Sign creates a new binary sidecar and refuses overwrite. Sign every dependency independently. The message is the ASCII string VictorExtensions/v1, one zero byte, then the exact package bytes. ECDSA P-256 with SHA-256 produces a DER signature. Editing whitespace requires signing again. The Python command verifies one file. It does not resolve the dependency graph.

## Host integration

Construct PublisherSession with a fixed host and a trusted lookup returning DER bytes or null. Read files with size bounds before creating SignedPackage instances. Review accepts 1–128 packages with at most 65,536 bytes and 72 signature bytes each. Review on a worker thread. Treat any exception as failure. Provide a fast local lookup with no UI or reentrant calls.

```kotlin
val session = PublisherSession("VictorRoot") { host, id -> pins[host to id] }
val reviewed = session.review(signedPackages)
```

Display the returned manifest and publisher key digest. Only call approveOnce(item, capability) from an explicit host confirmation. Call consume on the very same item immediately before use. A false result denies access. Approvals cannot stack or transfer between packages. Use revoke to withdraw one pending permission. Clear the session when leaving review, changing accounts or modifying trust settings. Replacing the batch clears all approvals, including on failure. A missing or changed key at approval or consumption invalidates the batch.

The session checks in-memory decisions only. It cannot authorize Android root, issue OS permissions or execute a flow. Consumers must bind use to the reviewed in-memory manifest, avoid reopening mutable files and enforce local policy separately. Version rollback protection, persistent trust storage, certificate distribution and device integration remain future host work.

Run python3 publisher_test.py and the Kotlin build to test temporary keys, cross-language verification and one-use grants. The tests generate ephemeral keys without storing private material.
