"""Generate a test oracle using the sibling Python implementation."""
from pathlib import Path
import sys
import json
import tempfile

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from victor_extensions import review

examples = {p.name: p.read_bytes() for p in (ROOT / "examples").glob("*.v*")}
card = examples["health.vext"]
flow = examples["review.vflow"]
theme = examples["night.vtheme"]


def change(raw=card, **fields):
    return json.dumps(json.loads(raw) | fields).encode()


def case(files, host="VictorRoot"):
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for name, data in files.items():
            path = Path(folder, name)
            path.write_bytes(data)
            paths.append(path)
        try:
            result = review(paths, host)
            order = [p["manifest"]["id"] + ":" + p["sha256"] for p in result["packages"]]
        except ValueError:
            order = ["REJECT"]
        print("\t".join([host, ",".join(order)] +
                        [p.name + ":" + p.read_bytes().hex() for p in paths]))


for name, data in examples.items():
    if name != "review.vflow":
        case({name: data}, json.loads(data)["host"])
case({"a.vflow": flow, "b.vext": card, "c.vtheme": theme})
case({"a.vflow": flow})
case({"a.vext": card, "b.vext": card})
case({"a.vext": card}, "VictorFiles")
case({"a.vflow": flow, "b.vext": change(version="1.1.0")})
case({"a.vflow": flow, "b.vext": change(requires={"demo.review": "1.0.0"})})
case({"a.vtheme": card})
case({"a.vtheme": change(theme, requests=["modules.summary"])})
case({"a.vflow": change(flow, content={"steps": ["modules.summary"]}), "b.vext": card})
for raw in [
    b"\xff", b"\xef\xbb\xbf" + card, card + b"{}", card.ljust(65536), card.ljust(65537),
    card.replace(b"{", b'{"id":"demo.health",', 1),
    card.replace(b'"source":', b'"source":"toolbox.summary","source":'),
    change(schema=True), change(schema=1.0), change(name="A\u202eB"),
    change(name="Café 🐺"), change(name="Cafe\u0301"), change(name=" "),
    change(name="a"*81), change(id="../bad"), change(version="1.01.1"),
    change(requests=["toolbox.summary"] * 2), change(requests=["root"]),
    change(content={"source":"toolbox.summary","title":"x","exec":"unused"}),
    change(requires={"demo.health":"1.0.0"}), change(command="unused"),
]:
    case({"review.vext": raw})
