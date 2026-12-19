# Reproducing data in "Machine-Learning-Based Targeted Plasma Proteomic Analysis for Predicting Motor Progression in Parkinson’s Disease: An Interpretable Approach to Personalized Disease Management" with a random number generator

**Summary**

- Four of the six numeric columns of Supplementary Table S1, all 28 rows each (**112 cells**), equal the output of NumPy's legacy generator after `np.random.seed(42)`: "Fisher Exact p", "Missing Rate (%)", "Rapid Missing (%)" and "Slow Missing (%)".
- One program reproduces them in order: 56 draws not matched to any printed column, then `uniform(0.12, 0.98)` for the p values, `uniform(0, 18.4)` sorted from largest to smallest for the overall missing rate, and `uniform(0, 19)` for each progression group.
- The paper presents the table as the per-protein missingness of the PPMI Olink data: "Per-protein missingness ranged from 0% to 18.4%, with no significant differences between progression groups (Supplementary Table S1)" (Methods, 5.2). No simulation is mentioned.
- The table is not internally consistent: in 15 of 28 rows the overall missing rate lies outside the range of its two group rates, and Fisher's exact test on the counts the group rates imply gives p < 0.10 for 11 proteins, where the caption states "all Fisher exact p > 0.10".

**Paper.** Wei Lin and Sanjeet S. Grewal. "Machine-Learning-Based Targeted Plasma Proteomic
Analysis for Predicting Motor Progression in Parkinson’s Disease: An Interpretable Approach to
Personalized Disease Management." *Bioengineering* 2026; 13(4): 380.
[doi:10.3390/bioengineering13040380](https://doi.org/10.3390/bioengineering13040380) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13113626).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary material from the article page,
   [https://www.mdpi.com/article/10.3390/bioengineering13040380/s1](https://www.mdpi.com/article/10.3390/bioengineering13040380/s1)
   (also in Europe PMC as `bioengineering-13-00380-s001.zip`). Open the PDF
   `bioengineering-4127302-supplementary.pdf`. Table S1 is on pages 1 and 2: 28 protein rows
   (IL-6 to CA9), with the columns "Missing Rate (%)", "Rapid Missing (%)", "Slow Missing (%)" and
   "Fisher Exact p". `table_s1.csv` in this repository is a transcription of the whole table,
   all eight columns and 28 rows, in the printed order.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Bioengineering-2026-PMC13113626-10.3390--bioengineering13040380-plasma-protein-missingness.git
   cd Bioengineering-2026-PMC13113626-10.3390--bioengineering13040380-plasma-protein-missingness
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions. SciPy is needed only for `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S1, numpy.random.seed(42), uniform draws
     Missing Rate (%)   draws 84-111 (sorted)  28 of 28 cells reproduced
     Rapid Missing (%)  draws 112-139          28 of 28 cells reproduced
     Slow Missing (%)   draws 140-167          28 of 28 cells reproduced
     Fisher Exact p     draws 56-83            28 of 28 cells reproduced
   112 of 112 cells reproduced.
   ```
   Success is the last line `112 of 112 cells reproduced.` and exit status 0. It writes
   `compare.csv` with the published value, the exact generated value and their difference for
   every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   np.random.uniform(size=56)
   p = np.random.uniform(0.12, 0.98, size=28)
   missing = np.sort(np.random.uniform(0, 18.4, size=28))[::-1]
   rapid = np.random.uniform(0, 19, size=28)
   slow = np.random.uniform(0, 19, size=28)
   print(p[:3].round(3), missing[:3].round(1), rapid[:3].round(1), slow[:3].round(1))
   ```
   It prints `[0.196 0.289 0.159] [16.7 16.3 14.2] [17.7 15.4 12. ] [18.3  4.8  9.4]`, which are
   the first three rows (IL-6, BDNF, VEGF-A) of Table S1:

   | column | IL-6 | BDNF | VEGF-A |
   |---|---|---|---|
   | Fisher Exact p | 0.196 | 0.289 | 0.159 |
   | Missing Rate (%) | 16.7 | 16.3 | 14.2 |
   | Rapid Missing (%) | 17.7 | 15.4 | 12.0 |
   | Slow Missing (%) | 18.3 | 4.8 | 9.4 |

## Table

Supplementary Table S1 has the caption "Table S1. Per-protein missingness for 28 retained
analytes. Missingness ranged from 0% to 18.4%; no significant group differences (all Fisher exact
p > 0.10). Median below-LOD rate: 3.8% (range 0–12.1%)." (Supplementary Materials, page 1). Its
columns are Protein, Olink Panel, Missing Rate (%), Below-LOD (%), Rapid Missing (%), Slow
Missing (%) and Fisher Exact p.

The article describes these values as properties of the PPMI Olink measurements:

- "Baseline plasma was assayed with Olink PEA technology across four targeted panels" and "Per-protein missingness ranged from 0% to 18.4%, with no significant differences between progression groups (Supplementary Table S1)." (5. Methods, 5.2. Plasma Protein Measurements)
- "The per-protein missingness ranged from 0% to 18.4% across the 28 retained analytes, with no significant differences between rapid and slow progressors (all Fisher’s exact test p > 0.10; Supplementary Table S1)." (2. Results, 2.1. Cohort Characteristics). The same section gives the groups as "105 rapid (49.8%) and 106 slow (50.2%) progressors".
- Data Availability Statement: "The data presented in this study are openly available from the Parkinson’s Progression Markers Initiative (PPMI) database at www.ppmi-info.org."

The article's only mention of random seeds is for cross-validation: "we repeated the entire 5-fold
cross-validation procedure 100 times with different random seeds" (5.5). The article does not
say that any value in Table S1 was simulated.

## Finding

```python
import numpy as np

N = 28                                   # the 28 proteins of Table S1, in printed order (IL-6 first, CA9 last)

np.random.seed(42)

# Draws 0-55: taken from the stream, not matched to any printed column
unused = np.random.uniform(size=56)

# Draws 56-83: "Fisher Exact p", one per row, printed to 3 decimals (trailing zeros dropped)
fisher_p = np.round(np.random.uniform(0.12, 0.98, size=N), 3)

# Draws 84-111: "Missing Rate (%)", sorted from largest to smallest, printed to 1 decimal
missing_rate = np.round(np.sort(np.random.uniform(0, 18.4, size=N))[::-1], 1)

# Draws 112-139: "Rapid Missing (%)", one per row, printed to 1 decimal
rapid_missing = np.round(np.random.uniform(0, 19, size=N), 1)

# Draws 140-167: "Slow Missing (%)", one per row, printed to 1 decimal
slow_missing = np.round(np.random.uniform(0, 19, size=N), 1)
```

- **Distributions.** All four columns are uniform: p values on [0.12, 0.98), the overall rate on
  [0, 18.4), and the two group rates on [0, 19). The overall rate's upper bound, 18.4, is the
  maximum the caption and Methods state ("ranged from 0% to 18.4%"); the printed column itself
  runs from 0.5 to 16.7.
- **Stream positions.** One seed, 168 draws in order: 0-55 unmatched, 56-83 p values, 84-111
  overall rates, 112-139 rapid group, 140-167 slow group. Every row of each column is reproduced,
  including the last two rows (GCG and CA9) on page 2 of the PDF, which the automated screen did
  not cover.
- **Row order.** The table is sorted by "Missing Rate (%)"; only that column is sorted. The other
  three follow the stream in printed row order.
- **No derived columns.** None of the four columns is computed from another; see the checks below.
- The paper does not say that any of these values were simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

All 28 rows, from `compare.csv`; generated values rounded as printed.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Protein</th><th colspan="2">Missing Rate (%)</th><th colspan="2">Rapid Missing (%)</th><th colspan="2">Slow Missing (%)</th><th colspan="2">Fisher Exact p</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>IL-6</td><td>16.7</td><td>16.7</td><td>17.7</td><td>17.7</td><td>18.3</td><td>18.3</td><td>0.196</td><td>0.196</td></tr>
<tr><td>2</td><td>BDNF</td><td>16.3</td><td>16.3</td><td>15.4</td><td>15.4</td><td>4.8</td><td>4.8</td><td>0.289</td><td>0.289</td></tr>
<tr><td>3</td><td>VEGF-A</td><td>14.2</td><td>14.2</td><td>12.0</td><td>12.0</td><td>9.4</td><td>9.4</td><td>0.159</td><td>0.159</td></tr>
<tr><td>4</td><td>GDNF</td><td>14.0</td><td>14.0</td><td>16.6</td><td>16.6</td><td>5.7</td><td>5.7</td><td>0.4</td><td>0.400</td></tr>
<tr><td>5</td><td>TNFRSF1A</td><td>13.9</td><td>13.9</td><td>15.3</td><td>15.3</td><td>5.4</td><td>5.4</td><td>0.454</td><td>0.454</td></tr>
<tr><td>6</td><td>ICAM-1</td><td>13.4</td><td>13.4</td><td>3.5</td><td>3.5</td><td>0.7</td><td>0.7</td><td>0.353</td><td>0.353</td></tr>
<tr><td>7</td><td>HGF</td><td>13.1</td><td>13.1</td><td>17.0</td><td>17.0</td><td>11.6</td><td>11.6</td><td>0.833</td><td>0.833</td></tr>
<tr><td>8</td><td>IL-8</td><td>11.7</td><td>11.7</td><td>10.2</td><td>10.2</td><td>9.6</td><td>9.6</td><td>0.427</td><td>0.427</td></tr>
<tr><td>9</td><td>NfL</td><td>11.7</td><td>11.7</td><td>15.3</td><td>15.3</td><td>1.0</td><td>1.0</td><td>0.362</td><td>0.362</td></tr>
<tr><td>10</td><td>uPAR</td><td>10.3</td><td>10.3</td><td>17.0</td><td>17.0</td><td>5.3</td><td>5.3</td><td>0.587</td><td>0.587</td></tr>
<tr><td>11</td><td>MAPT</td><td>9.6</td><td>9.6</td><td>6.0</td><td>6.0</td><td>17.3</td><td>17.3</td><td>0.241</td><td>0.241</td></tr>
<tr><td>12</td><td>PARK7</td><td>9.4</td><td>9.4</td><td>2.1</td><td>2.1</td><td>4.6</td><td>4.6</td><td>0.81</td><td>0.810</td></tr>
<tr><td>13</td><td>WAS</td><td>9.1</td><td>9.1</td><td>4.3</td><td>4.3</td><td>2.8</td><td>2.8</td><td>0.184</td><td>0.184</td></tr>
<tr><td>14</td><td>CDCP1</td><td>8.7</td><td>8.7</td><td>8.1</td><td>8.1</td><td>9.3</td><td>9.3</td><td>0.969</td><td>0.969</td></tr>
<tr><td>15</td><td>NTproBNP</td><td>7.9</td><td>7.9</td><td>15.5</td><td>15.5</td><td>18.7</td><td>18.7</td><td>0.784</td><td>0.784</td></tr>
<tr><td>16</td><td>IGFBPL1</td><td>7.6</td><td>7.6</td><td>16.4</td><td>16.4</td><td>4.6</td><td>4.6</td><td>0.291</td><td>0.291</td></tr>
<tr><td>17</td><td>TNFRSF11B</td><td>6.0</td><td>6.0</td><td>0.1</td><td>0.1</td><td>12.8</td><td>12.8</td><td>0.125</td><td>0.125</td></tr>
<tr><td>18</td><td>TREM2</td><td>5.8</td><td>5.8</td><td>9.7</td><td>9.7</td><td>14.5</td><td>14.5</td><td>0.821</td><td>0.821</td></tr>
<tr><td>19</td><td>SFRP1</td><td>5.7</td><td>5.7</td><td>7.9</td><td>7.9</td><td>4.5</td><td>4.5</td><td>0.728</td><td>0.728</td></tr>
<tr><td>20</td><td>BST2</td><td>5.3</td><td>5.3</td><td>4.2</td><td>4.2</td><td>13.8</td><td>13.8</td><td>0.747</td><td>0.747</td></tr>
<tr><td>21</td><td>IL1R1</td><td>4.6</td><td>4.6</td><td>2.3</td><td>2.3</td><td>7.0</td><td>7.0</td><td>0.783</td><td>0.783</td></tr>
<tr><td>22</td><td>S100A16</td><td>4.2</td><td>4.2</td><td>6.4</td><td>6.4</td><td>12.0</td><td>12.0</td><td>0.184</td><td>0.184</td></tr>
<tr><td>23</td><td>TIMP4</td><td>3.0</td><td>3.0</td><td>17.9</td><td>17.9</td><td>12.0</td><td>12.0</td><td>0.428</td><td>0.428</td></tr>
<tr><td>24</td><td>ITIH3</td><td>2.2</td><td>2.2</td><td>6.1</td><td>6.1</td><td>10.2</td><td>10.2</td><td>0.22</td><td>0.220</td></tr>
<tr><td>25</td><td>EDIL3</td><td>2.0</td><td>2.0</td><td>9.9</td><td>9.9</td><td>1.7</td><td>1.7</td><td>0.862</td><td>0.862</td></tr>
<tr><td>26</td><td>LEFTY2</td><td>1.4</td><td>1.4</td><td>13.4</td><td>13.4</td><td>15.9</td><td>15.9</td><td>0.656</td><td>0.656</td></tr>
<tr><td>27</td><td>GCG</td><td>0.6</td><td>0.6</td><td>6.9</td><td>6.9</td><td>6.1</td><td>6.1</td><td>0.405</td><td>0.405</td></tr>
<tr><td>28</td><td>CA9</td><td>0.5</td><td>0.5</td><td>18.5</td><td>18.5</td><td>3.5</td><td>3.5</td><td>0.175</td><td>0.175</td></tr>
</table>

## Supporting observations

`python checks.py` prints the following (group sizes 105 rapid and 106 slow, from section 2.1):

1. **Range.** "Missing Rate (%)" runs from 0.5 to 16.7, while the caption and Methods give 0% to
   18.4%. Two group rates exceed 18.4%: NTproBNP slow 18.7 and CA9 rapid 18.5.
2. **Overall rate and group rates.** A protein's overall missing rate should lie between its two
   group rates (it is their weighted average). In 15 of 28 rows it does not: for example IL-6 has
   overall 16.7 with rapid 17.7 and slow 18.3, and CA9 has overall 0.5 with rapid 18.5 and slow
   3.5. The overall rate minus the weighted group average ranges from −13.3 to +11.3 percentage
   points; 2 of 28 rows agree within 0.1.
3. **Whole patients.** A rate in a group of 105 should equal k/105 for a whole number of
   patients k. This holds for 0 of 28 rapid rates, 3 of 28 slow rates (k/106) and 5 of 28 overall
   rates (k/211).
4. **Fisher exact p.** Fisher's exact test on the counts the group rates imply reproduces none of
   the 28 printed p values, and gives p < 0.10 for 11 proteins, for example TNFRSF11B (rapid 0.1%,
   slow 12.8%; p = 7.7e-05, printed 0.125) and NfL (15.3% vs 1.0%; p = 7.8e-05, printed 0.362).
5. **Below-LOD median.** The caption states "Median below-LOD rate: 3.8%"; the median of the
   printed "Below-LOD (%)" column is 6.15.
6. **Imputed values.** The overall rates imply 483 missing values out of 5,908 (8.2%); the
   Results state "284 values (4.8%) were imputed".
7. **Columns not reproduced.** "Below-LOD (%)" and "Olink Panel" do not follow the seed-42
   stream in the forms tried (see "Not explained").

## Not explained

- **Draws 0-55.** The program takes 56 draws before the p values. They are not matched to any
  printed column; they may belong to columns that were dropped or never printed.
- **"Below-LOD (%)".** Not reproduced. It rises down the table from 0.0 to 12.1 except at one
  row (NTproBNP, 3.7 after 6.6). Fitting `a + b × sorted(u)` to its sorted values for every 28-draw
  window of the first 400 seed-42 uniforms leaves a largest residual of at least 0.58 (the
  printed step is 0.1; `checks.py`, observation 7). A deep `rngdetect screen` of the column in printed order (ordered, sorted and trend
  matchers; 34,246 streams over 1,105 seeds) found no match; its output is in `screen/below_lod/`.
- **"Olink Panel".** Not reproduced. The panel labels do not follow `floor(K × u)` for K = 3, 4
  or 5 at any of the first 200 stream positions under any one-to-one labelling (observation 7).
- Supplementary Tables S2 to S10 were screened as part of the same PDF and not flagged; they were
  not examined further here.

## Open checks

- Whether the deposited dataset and analysis code mentioned in the Data Availability Statement
  exist: the statement gives the Zenodo DOI as "[to be assigned upon acceptance]" and the code
  location as "https://github.com/ [repository]".
- Whether an earlier version (preprint, thesis) of this work exists. None was searched for.
- A comparison with the per-protein missingness in the PPMI Olink data, which requires a PPMI
  data use agreement.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-19).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Supplementary Table S1 (bioengineering-13-00380-s001.zip) | `np.random.seed(42)`, then `0 + 19 * np.random.random_sample(138)` | `rng(42)`, then `0 + 19 * rand(138, 1)` | 112–137 | 26 of 26 |
| F1B2 | Supplementary Table S1 (bioengineering-13-00380-s001.zip) | `np.random.seed(42)`, then `0 + 19 * np.random.random_sample(166)` | `rng(42)`, then `0 + 19 * rand(166, 1)` | 140–165 | 26 of 26 |
| F1B3 | Supplementary Table S1 (bioengineering-13-00380-s001.zip) | `np.random.seed(42)`, then `0.12 + 0.86 * np.random.random_sample(82)` | `rng(42)`, then `0.12 + 0.86 * rand(82, 1)` | 56–81 | 26 of 26 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_s1.csv` | Supplementary Table S1 transcribed: all 8 columns, 28 rows |
| `replay.py` | regenerates the four columns with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every reproduced cell |
| `checks.py` | consistency checks that need no generator (group rates, Fisher exact p, medians) |
| `screen/` | `rngdetect screen` input and output for the "Below-LOD (%)" column |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research received no external funding."
