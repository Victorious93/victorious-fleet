"""Use temporary test keys only. No private key is serialized."""
from pathlib import Path
import sys
import tempfile
import unittest

from cryptography.hazmat.primitives import serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.exceptions import InvalidSignature
from publisher import sign, verify

ROOT = Path(__file__).resolve().parent


def fixture(folder):
    key = ec.generate_private_key(ec.SECP256R1())
    pin = folder / "publisher.der"
    pin.write_bytes(key.public_key().public_bytes(ser.Encoding.DER, ser.PublicFormat.SubjectPublicKeyInfo))
    package = folder / "health.vext"
    package.write_bytes((ROOT / "examples" / package.name).read_bytes())
    signature = folder / "health.sig"
    sign(package, key, signature)
    return package, signature, pin


class PublisherTest(unittest.TestCase):
    def test_authority_and_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            package, signature, pin = fixture(Path(temp))
            self.assertEqual(64, len(verify(package, signature, pin, "VictorRoot", "demo.health")))
            with self.assertRaises(ValueError):
                verify(package, signature, pin, "VictorFiles", "demo.health")
            with self.assertRaises(ValueError):
                verify(package, signature, pin, "VictorRoot", "other.id")
            with self.assertRaises(FileExistsError):
                sign(package, ec.generate_private_key(ec.SECP256R1()), signature)
            package.write_bytes(package.read_bytes() + b" ")
            with self.assertRaises(InvalidSignature):
                verify(package, signature, pin, "VictorRoot", "demo.health")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--fixture":
        fixture(Path(sys.argv[2]))
    else:
        unittest.main()
