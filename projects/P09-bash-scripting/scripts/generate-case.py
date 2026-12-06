"""Produit deux appels de référence à partir d'une graine reproductible."""
from pathlib import Path
import random
import sys


def generate(seed, mode, folder):
    rng = random.Random(seed)
    threshold = rng.randint(8, 999998)
    labels = [f"relais {rng.randrange(100000)}", "pièce [B]", "-nom court", "  avec marge "]
    selected = labels[0]
    rows = [(selected, threshold), (selected, rng.choice((0, 999999))),
            (labels[1], threshold - 1), (labels[2], threshold + 1), (labels[3], 0)]
    rows.extend((rng.choice(labels), rng.randrange(1000000)) for _ in range(6))
    rng.shuffle(rows)

    def format_row(label, number):
        kind = "OVER" if mode == "challenge" and number > threshold else "OK"
        if mode != "challenge" and number < threshold:
            kind = "LOW"
        return f"{kind}\t{label}\t{number}\n"

    records = [f"{label}\t{number:06d}" for label, number in rows]
    records.insert(rng.randrange(len(records)), "")
    # La dernière ligne est volontairement dépourvue de LF.
    stock = "\n".join(records)
    expected = "".join(format_row(label, number) for label, number in rows)
    filtered = "".join(format_row(label, number) for label, number in rows if label == selected)
    for name, value in (("stock", stock), ("expected", expected), ("filtered", filtered),
                        ("invalid", stock + "\nclé\t12z"), ("threshold", f"{threshold:06d}"),
                        ("label", selected)):
        (folder / name).write_text(value, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    seed, scenario, pathname = sys.argv[1:]
    generate(int(seed), scenario, Path(pathname))
