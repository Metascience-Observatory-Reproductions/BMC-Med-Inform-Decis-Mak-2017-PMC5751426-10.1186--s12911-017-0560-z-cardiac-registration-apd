"""Regenerate the CPD columns of Table 2 (and the CPD bars of Fig. 6) from MATLAB's default
random stream, with NumPy only, and compare them with the paper.

MATLAB recipe (fresh session, or rng('default'): Mersenne Twister, seed 5489):

    A = rand(33, 4) * 10;     % column 1 -> Table 2 "202 control point" CPD
                              % column 2 -> Table 2 "302 control point" CPD
                              % column 3 -> Table 2 "402 control point" CPD
                              % column 4 / 100 -> Fig. 6 CPD bars (mm)

MATLAB's rand fills a matrix column by column, and its doubles are bit-identical to
np.random.RandomState(5489).random_sample(), so the 132 draws are taken in order and reshaped
to (4, 33). Writes compare.csv and exits non-zero if any Table 2 cell other than the 13 listed
in NOT_REPRODUCED differs from the generated value at the printed precision (two decimals), or
if one of those 13 turns out to reproduce.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rs = np.random.RandomState(5489)                      # MATLAB: rng('default')
A = 10 * rs.random_sample(132).reshape(4, 33)          # MATLAB: A = rand(33,4)*10
COLS = {'202 CPD': A[0], '302 CPD': A[1], '402 CPD': A[2]}   # stream positions 0-32, 33-65, 66-98
FIG6 = A[3] / 100                                       # stream positions 99-131, in mm

# Published Table 2 cells that the stream does not reproduce (Subject numbers)
NOT_REPRODUCED = {'202 CPD': [2, 3, 4, 6, 9, 12, 15, 31, 32], '302 CPD': [], '402 CPD': [2, 3, 6, 12]}

rows = [r for r in csv.DictReader(open(HERE / 'table2_apd.csv', encoding='utf-8')) if r['Subject'].isdigit()]
fig6 = list(csv.DictReader(open(HERE / 'fig6_digitized.csv', encoding='utf-8')))
assert len(rows) == 33 and len(fig6) == 33


def diff(p, g):
    d = p - g
    return '0' if d == 0 else f'{d:.2e}'


out, ok, n, failures, misses = [], 0, 0, [], []
for i, r in enumerate(rows):
    s = int(r['Subject'])
    rec = {'Subject': s}
    for col, gen in COLS.items():
        pub, g = float(r[col]), float(gen[i])
        rec[f'{col}_published'] = r[col]
        rec[f'{col}_generated'] = repr(g)
        rec[f'{col}_diff'] = diff(pub, g)
        same = abs(pub - g) <= 0.005 + 1e-12          # printed value = round(generated, 2)
        expected_miss = s in NOT_REPRODUCED[col]
        if expected_miss:
            misses.append((col, s, r[col], g))
            if same:
                failures.append(f'{col} subject {s}: listed as not reproduced but matches')
        else:
            n += 1
            ok += same
            if not same:
                failures.append(f'{col} subject {s}: published {r[col]}, generated {g:.4f}')
    d = float(fig6[i]['CPD (mm, digitised)'])
    rec['Fig6 CPD_digitised'] = fig6[i]['CPD (mm, digitised)']
    rec['Fig6 CPD_generated'] = repr(float(FIG6[i]))
    rec['Fig6 CPD_diff'] = diff(d, float(FIG6[i]))
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in COLS:
    k = sum(1 for c, *_ in misses if c == col)
    print(f'Table 2 {col}: {33 - k} of 33 published cells reproduced')
print('\nPublished cells not reproduced (published vs generated, rounded to 2 decimals):')
for col, s, pub, g in sorted(misses):
    same_dec = pub[-2:] == f'{g:.2f}'[-2:]
    print(f'  {col}, subject {s:2d}: {pub} vs {g:.2f}' + ('   (same two decimals)' if same_dec else ''))

close = [i + 1 for i in range(33) if abs(float(fig6[i]['CPD (mm, digitised)']) - FIG6[i]) <= 0.001]
far = [i + 1 for i in range(33) if i + 1 not in close]
print(f'\nFig. 6 CPD bars (digitised, mm) within 0.001 mm of stream positions 99-131 / 100: '
      f'{len(close)} of 33; subjects not within: {far}')

for m in failures:
    print('MISMATCH', m)
print(f'\n{ok} of {n} claimed Table 2 cells reproduced at the printed precision.')
sys.exit(0 if ok == n and not failures else 1)
