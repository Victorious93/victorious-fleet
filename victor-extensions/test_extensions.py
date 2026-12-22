import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from victor_extensions import review, validate

EX = Path(__file__).parent / "examples"
CARD = EX / "health.vext"
FLOW = EX / "review.vflow"


class Packages(unittest.TestCase):
    def test_all_hosts(self):
        for file, host in [("plugins.vflow", "VictorSuite"), ("archive.vext", "VictorFiles"),
                           ("night.vtheme", "VictorRoot")]:
            report = review([EX / file], host)
            self.assertEqual(report["host"], host)
            self.assertFalse(report["publisherVerified"])
            self.assertEqual(report["grants"], [])

    def test_dependency_order(self):
        result = review([FLOW, CARD])
        self.assertEqual(result, review([CARD, FLOW]))
        self.assertEqual([p["manifest"]["id"] for p in result["packages"]],
                         ["demo.health", "demo.review"])

    def test_wrong_host(self):
        with self.assertRaisesRegex(ValueError, "host mismatch"):
            review([CARD], "VictorSuite")
        with self.assertRaisesRegex(ValueError, "host mismatch"):
            review([CARD, EX / "plugins.vflow"])

    def test_duplicate_package(self):
        with self.assertRaisesRegex(ValueError, "duplicate package"):
            review([CARD, CARD])

    def test_missing(self):
        with self.assertRaisesRegex(ValueError, "missing dependency"):
            review([FLOW])

    def test_cycle_and_pin(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / CARD.name
            for changes, reason in [({"requires": {"demo.review": "1.0.0"}}, "cycle"),
                                    ({"version": "1.1.0"}, "version mismatch")]:
                path.write_text(json.dumps(json.loads(CARD.read_text()) | changes))
                with self.assertRaisesRegex(ValueError, reason):
                    review([path, FLOW])

    def test_reject_invalid_fields(self):
        for change in [{"schema": True}, {"version": "1.01.1"}, {"command": "unused"},
                       {"id": "../demo"}, {"name": "A\u202eB"}, {"requests": ["root"]},
                       {"requests": []}, {"requests": ["selection.summary"]},
                       {"requires": {"demo.health": "1.0.0"}}, {"host": []},
                       {"content": {"title": "X", "source": "toolbox.summary", "exec": ""}}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(json.dumps(json.loads(CARD.read_text()) | change).encode(), ".vext")

    def test_malformed(self):
        for raw in [b'{"id":"x","id":"y"}', b'\xff', b" " * 65537, b""]:
            with self.assertRaises(ValueError):
                validate(raw, ".vext")
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            validate(CARD.read_bytes().replace(b'{', b'{"id":"duplicate",', 1), ".vext")
        with self.assertRaisesRegex(ValueError, "type mismatch"):
            validate(CARD.read_bytes(), ".vflow")

    def test_theme_and_flow(self):
        for path, change in [(EX / "night.vtheme", {"requests": ["modules.summary"]}),
                             (FLOW, {"content": {"steps": ["modules.summary"]}}),
                             (FLOW, {"content": {"steps": ["modules.summary"] * 2}})]:
            with self.assertRaises(ValueError):
                validate(json.dumps(json.loads(path.read_text()) | change).encode(), path.suffix)
