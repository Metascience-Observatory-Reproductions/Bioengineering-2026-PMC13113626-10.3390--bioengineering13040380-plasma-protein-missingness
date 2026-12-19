"""Regenerate four columns of Supplementary Table S1 with NumPy and compare every cell.

One program, seeded once with np.random.seed(42), drawing 168 uniform numbers in order:

  draws   0-55   not matched to any printed column
  draws  56-83   "Fisher Exact p"     = uniform(0.12, 0.98), row order
  draws  84-111  "Missing Rate (%)"   = uniform(0, 18.4), sorted from largest to smallest
  draws 112-139  "Rapid Missing (%)"  = uniform(0, 19), row order
  draws 140-167  "Slow Missing (%)"   = uniform(0, 19), row order

A cell is reproduced when the generated value, rounded as the table prints it (one decimal
for the rates, three for the p values with trailing zeros dropped), equals the printed value.
Writes compare.csv and exits non-zero on any mismatch. Needs only NumPy.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 28

rows = list(csv.DictReader(open(HERE / "table_s1.csv", encoding="utf-8")))
assert len(rows) == N

np.random.seed(42)
unused = np.random.uniform(size=56)                      # draws 0-55
fisher_p = np.random.uniform(0.12, 0.98, size=N)         # draws 56-83
missing_rate = np.sort(np.random.uniform(0, 18.4, size=N))[::-1]   # draws 84-111, sorted descending
rapid = np.random.uniform(0, 19, size=N)                 # draws 112-139
slow = np.random.uniform(0, 19, size=N)                  # draws 140-167

COLUMNS = [  # (column, generated values, printed decimals, stream positions)
    ("Missing Rate (%)", missing_rate, 1, "84-111 (sorted)"),
    ("Rapid Missing (%)", rapid, 1, "112-139"),
    ("Slow Missing (%)", slow, 1, "140-167"),
    ("Fisher Exact p", fisher_p, 3, "56-83"),
]


def diff(pub, gen):
    d = pub - gen
    return "0" if d == 0 else f"{d:.2e}"


out = []
tally = {c: 0 for c, *_ in COLUMNS}
for i, r in enumerate(rows):
    rec = {"Row": r["Row"], "Protein": r["Protein"]}
    for col, gen, dec, _ in COLUMNS:
        pub = float(r[col])
        g = float(gen[i])
        rec[f"{col}_published"] = r[col]
        rec[f"{col}_generated"] = repr(g)
        rec[f"{col}_diff"] = diff(pub, g)
        if round(g, dec) == pub:
            tally[col] += 1
        else:
            print(f"MISMATCH row {r['Row']} {r['Protein']} {col}: published {r[col]}, generated {g!r}")
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Supplementary Table S1, numpy.random.seed(42), uniform draws")
for col, _, dec, pos in COLUMNS:
    print(f"  {col:<18} draws {pos:<16} {tally[col]:>2} of {N} cells reproduced")
ok = sum(tally.values())
total = N * len(COLUMNS)
print(f"{ok} of {total} cells reproduced.")
sys.exit(0 if ok == total else 1)
