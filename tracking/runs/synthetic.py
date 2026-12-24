"""Create a deterministic boundary example, unrelated to any real forecast or score."""
from datetime import datetime, timezone
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import platform
import sys


def sample(project, commit, directory):
    directory.mkdir(mode=0o700)
    for name in ("inputs", "outputs", "checks"):
        (directory / name).mkdir()
    values = [1] * 7 + [0] * 3
    raw = "طلبتْ استبداله\tShe requested a replacement.\n"
    (directory / "inputs/pair.tsv").write_bytes(raw.encode())
    (directory / "inputs/bits.json").write_text(json.dumps(values), encoding="utf-8")
    hits, count = sum(values), len(values)
    result = Fraction(hits, count) > Fraction(7, 10)
    (directory / "outputs/result.json").write_text(json.dumps(result), encoding="utf-8")
    checks = []
    for method, ok in (
        ("integer cross product", (10 * hits > 7 * count) == result),
        ("exact decimal", (Decimal(hits) / count > Decimal("0.70")) == result),
        ("upper neighbor", Fraction(hits + 1, count) > Fraction(7, 10)),
        ("lower neighbor", Fraction(hits - 1, count) < Fraction(7, 10)),
        ("complement count", (values.count(0) * 10 < 3 * count) == result),
        ("inclusive comparison would reverse result", (hits / count >= 0.7) != result),
    ):
        name = f"checks/{len(checks) + 1}.txt"
        (directory / name).write_text(f"{method} = {ok}\n", encoding="utf-8")
        checks.append(dict(method=method, file=name, reviewer="synthetic.py",
                           status="pass" if ok else "fail"))
    claim = dict(statement="The synthetic fraction exceeds the toy cutoff.",
                 result=f"{hits}/{count} > 7/10 is {result}",
                 outcome="favorable" if result else "unfavorable", checks=checks)
    run = dict(project=project, id="synthetic-boundary",
               created_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               commit=commit, protocol="synthetic.py v1", software=platform.python_version(),
               model="none", tokenizer="none", seed="deterministic", evidence="synthetic",
               labels="constructed binary vector", languages="ar/en, text transport only",
               equation="sum(bits) / len(bits)", units="fraction", threshold="> 7/10",
               sign="larger is higher", precision="exact rational", claims=[claim])
    (directory / "run.json").write_bytes(json.dumps(run, indent=2).encode() + b"\n")


if __name__ == "__main__":
    sample(sys.argv[1], sys.argv[2], Path(sys.argv[3]))
