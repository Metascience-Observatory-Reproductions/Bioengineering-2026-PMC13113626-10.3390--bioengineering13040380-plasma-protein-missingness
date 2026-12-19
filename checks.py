"""Consistency checks on Supplementary Table S1 that need no random-number generator.

Reads table_s1.csv (the transcribed table). Group sizes come from the article:
105 rapid and 106 slow progressors, 211 patients ("2.1. Cohort Characteristics").
"""

import csv
from pathlib import Path
from statistics import median

import numpy as np
from scipy.stats import fisher_exact

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_s1.csv", encoding="utf-8")))
N_RAPID, N_SLOW, N_ALL = 105, 106, 211
overall = np.array([float(r["Missing Rate (%)"]) for r in rows])
lod = np.array([float(r["Below-LOD (%)"]) for r in rows])
rapid = np.array([float(r["Rapid Missing (%)"]) for r in rows])
slow = np.array([float(r["Slow Missing (%)"]) for r in rows])
p_pub = np.array([float(r["Fisher Exact p"]) for r in rows])
names = [r["Protein"] for r in rows]
n = len(rows)

print(f"Supplementary Table S1: {n} proteins\n")

# 1. Range of the overall missing rate against the text
print("1. Range of 'Missing Rate (%)'")
print(f"   column range {overall.min():.1f} to {overall.max():.1f}; the caption and Methods state 0% to 18.4%")
print(f"   largest group rate in the table: rapid {rapid.max():.1f}, slow {slow.max():.1f}")
above = [(names[i], g, v) for i in range(n) for g, v in (("rapid", rapid[i]), ("slow", slow[i])) if v > 18.4]
print(f"   group rates above the stated maximum of 18.4%: {len(above)} " + ", ".join(f"{a} {g} {v:.1f}" for a, g, v in above))

# 2. The overall rate should be the size-weighted average of the two group rates
print("\n2. Overall rate against the two group rates (105 rapid, 106 slow)")
weighted = (rapid * N_RAPID + slow * N_SLOW) / N_ALL
outside = [i for i in range(n) if not (min(rapid[i], slow[i]) - 0.05 <= overall[i] <= max(rapid[i], slow[i]) + 0.05)]
d = overall - weighted
print(f"   rows whose overall rate lies outside the range of its two group rates: {len(outside)} of {n}")
for i in outside:
    print(f"     {names[i]:<10} overall {overall[i]:.1f}, rapid {rapid[i]:.1f}, slow {slow[i]:.1f}")
print(f"   overall minus weighted group average: from {d.min():+.1f} to {d.max():+.1f} percentage points;"
      f" {int(np.sum(np.abs(d) <= 0.1))} of {n} rows within 0.1")


# 3. Group rates as whole numbers of patients
def is_count(rate, size):
    return any(round(100 * k / size, 1) == rate for k in range(size + 1))


print("\n3. Group rates that equal k/105 (rapid) or k/106 (slow) for a whole number of patients k")
cr = sum(is_count(v, N_RAPID) for v in rapid)
cs = sum(is_count(v, N_SLOW) for v in slow)
co = sum(is_count(v, N_ALL) for v in overall)
print(f"   rapid: {cr} of {n}; slow: {cs} of {n}; overall (k/211): {co} of {n}")

# 4. Fisher exact p from the patient counts the rates imply
print("\n4. Fisher exact p recomputed from the counts the group rates imply (k = rate x n / 100, rounded)")
p_re = []
for i in range(n):
    kr, ks = round(rapid[i] * N_RAPID / 100), round(slow[i] * N_SLOW / 100)
    p_re.append(fisher_exact([[kr, N_RAPID - kr], [ks, N_SLOW - ks]])[1])
p_re = np.array(p_re)
agree = int(np.sum(np.abs(p_re - p_pub) < 0.0005 + 1e-12))
print(f"   recomputed p equals the printed p (3 decimals): {agree} of {n}")
low = [i for i in range(n) if p_re[i] < 0.10]
print(f"   recomputed p below 0.10 (caption: 'all Fisher exact p > 0.10'): {len(low)} of {n}")
for i in sorted(low, key=lambda i: p_re[i]):
    print(f"     {names[i]:<10} rapid {rapid[i]:4.1f}%  slow {slow[i]:4.1f}%  recomputed p = {p_re[i]:.2g}, printed {p_pub[i]:g}")

# 5. Below-LOD median against the text
print("\n5. 'Below-LOD (%)' summary against the text")
print(f"   median of the column {median(lod):.2f}; caption and Results state 'Median below-LOD rate: 3.8%'")
print(f"   range {lod.min():.1f} to {lod.max():.1f}; text states 0-12.1%")
desc = [names[i] for i in range(1, n) if lod[i] < lod[i - 1]]
print(f"   rows where the column decreases (it otherwise rises down the table): {', '.join(desc)}")

# 6. Imputed values implied by the overall missing rates
print("\n6. Imputed values implied by 'Missing Rate (%)'")
implied = float(np.sum(overall / 100 * N_ALL))
print(f"   sum of rate x 211 over the 28 proteins = {implied:.0f} missing values"
      f" ({implied / (N_ALL * n) * 100:.1f}% of {N_ALL * n}); mean rate {overall.mean():.1f}%")
print("   the Results state 284 of 5908 values (4.8%) were imputed")

# 7. Columns not reproduced: "Below-LOD (%)" against sorted uniform windows; "Olink Panel" against floor(K*u)
print("\n7. Columns not reproduced by the seed-42 stream")
u = np.random.RandomState(42).random_sample(400)
best = min(
    (float(np.abs(np.c_[np.ones(n), np.sort(u[k:k + n])] @ np.linalg.lstsq(np.c_[np.ones(n), np.sort(u[k:k + n])], np.sort(lod), rcond=None)[0] - np.sort(lod)).max()), k)
    for k in range(400 - n))
print(f"   'Below-LOD (%)' (sorted) vs a + b x sorted(u[k:k+28]), k = 0-{399 - n}: smallest max residual {best[0]:.2f} at k = {best[1]} (printed step 0.1)")
panels = [r["Olink Panel"] for r in rows]
hits = 0
for k in range(200):
    for K in (3, 4, 5):
        f = np.floor(K * u[k:k + n]).astype(int)
        mp = {}
        if all(mp.setdefault(a, b) == b for a, b in zip(f, panels)) and len(set(mp.values())) == len(mp):
            hits += 1
print(f"   'Olink Panel' as floor(K x u), K = 3, 4, 5, start 0-199, one-to-one labels: {hits} matches")
