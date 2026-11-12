"""Consistency checks that need no generator. Reads the transcribed tables and compare.csv
(written by replay.py) and prints numbered observations."""
import csv
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    return list(csv.DictReader(open(HERE / name, encoding='utf-8')))


def num(rows, col):
    return [float(r[col]) for r in rows]


t2 = load('table2_apd.csv')
t2_body = [r for r in t2 if r['Subject'].isdigit()]
t2_mean = next(r for r in t2 if r['Subject'] == 'Mean')
cmp_ = load('compare.csv')
CPD = ['202 CPD', '302 CPD', '402 CPD']
OTHER = ['202 GMM', '202 SSD_QN', '302 GMM', '302 SSD_QN']

print('1. Table 2 "Mean" row against the 33 rows above it')
for col in OTHER + CPD:
    pub = st.mean(num(t2_body, col))
    line = f'   {col:11s} printed {t2_mean[col]}  mean of published cells {pub:.4f}'
    if col in CPD:
        gen = st.mean(float(r[f'{col}_generated']) for r in cmp_)
        line += f'  mean of generated values {gen:.4f}'
    line += '  -> printed = mean of published' if f'{pub:.2f}' == t2_mean[col] else '  -> printed differs from mean of published'
    print(line)

print('\n2. Table 2 CPD cells the generator does not reproduce (from compare.csv)')
n_miss = n_dec = 0
for r in cmp_:
    for col in CPD:
        p, g = r[f'{col}_published'], float(r[f'{col}_generated'])
        if abs(float(p) - g) > 0.005 + 1e-12:
            n_miss += 1
            gs = f'{g:.2f}'
            same_dec = p[-3:] == gs[-3:]
            n_dec += same_dec
            print(f'   subject {r["Subject"]:>2}, {col}: published {p}, generated {gs}'
                  + ('; only the units digit differs' if same_dec else '; differs in every digit'))
print(f'   {n_miss} cells; in {n_dec} of them only the digit before the decimal point differs')

print('\n3. Which method is printed in bold ("the optimal result") in Table 2')
for cp in ('202', '302'):
    bold_cpd = [int(r['Subject']) for r in t2_body if f'{cp} CPD' in r['bold (optimal result)'].split(';')]
    print(f'   {cp} control points: CPD bold for subjects {bold_cpd} ({len(bold_cpd)} of 33)')
gen = {int(r['Subject']): r for r in cmp_}
changed_bold = []
for r in t2_body:
    s = int(r['Subject'])
    p = float(r['202 CPD'])
    g = round(float(gen[s]['202 CPD_generated']), 2)
    if p != g:
        others = min(float(r['202 GMM']), float(r['202 SSD_QN']))
        changed_bold.append((s, p, g, others, p < others, g < others))
print('   202 control points, cells not reproduced: is CPD below both GMM and SSD_QN?')
for s, p, g, o, pb, gb in changed_bold:
    print(f'     subject {s:2d}: published {p:.2f} ({"yes" if pb else "no"}), generated {g:.2f} '
          f'({"yes" if gb else "no"}); lower of GMM/SSD_QN {o:.2f}')
k_pub = sum(pb for *_, pb, gb in changed_bold)
k_gen = sum(gb for *_, pb, gb in changed_bold)
print(f'   CPD lowest in {k_pub} of {len(changed_bold)} with the published values, '
      f'{k_gen} of {len(changed_bold)} with the generated values')

print('\n4. Ranges')
for col in OTHER + CPD:
    v = num(t2_body, col)
    print(f'   Table 2 {col:11s} {min(v):.2f} to {max(v):.2f}')
t1 = [r for r in load('table1_apd.csv') if r['Cases'].isdigit()]
for col in ('SSD_QN', 'GMM', 'CPD'):
    v = num(t1, col)
    print(f'   Table 1 {col:11s} {min(v):.2f} to {max(v):.2f}')

print('\n5. Table 1 (102 control points; not reproduced by any generator, see screen/)')
t1_mean = next(r for r in load('table1_apd.csv') if r['Cases'] == 'Mean')
for col in ('SSD_QN', 'GMM', 'CPD'):
    m = st.mean(num(t1, col))
    print(f'   {col:7s} printed mean {t1_mean[col]}, mean of rows {m:.4f}'
          + ('  -> equal' if f'{m:.2f}' == t1_mean[col] else '  -> differs'))
cpd1 = [r['CPD'] for r in t1]
dups = sorted({v for v in cpd1 if cpd1.count(v) > 1})
for v in dups:
    print(f'   CPD value {v} appears in cases {[int(r["Cases"]) for r in t1 if r["CPD"] == v]}')
for col in ('SSD_QN', 'GMM', 'CPD'):
    k = sum(1 for r in t1 if float(r[col]) == min(float(r[c]) for c in ('SSD_QN', 'GMM', 'CPD')))
    print(f'   column headed {col}: smallest value in {k} of 33 cases')

print('\n6. Tables 3-5 "Mean" and "Std" rows (sample SD, n-1; population SD, n)')
for name, key in (('table3_apd.csv', 'Cases'), ('table4_apd.csv', 'Cases'), ('table5_dm.csv', 'Cases')):
    rows = load(name)
    body = [r for r in rows if r[key] not in ('Mean', 'Std')]
    mean = next(r for r in rows if r[key] == 'Mean')
    sd = next(r for r in rows if r[key] == 'Std')
    for col in ('SSD_QN', 'GMM', 'CPD'):
        v = num(body, col)
        m_ok = f'{st.mean(v):.2f}' == mean[col]
        s_ok = sd[col] in (f'{st.stdev(v):.2f}', f'{st.pstdev(v):.2f}')
        print(f'   {name:15s} {col:7s} n={len(v)} mean {st.mean(v):.4f} (printed {mean[col]}'
              f'{"" if m_ok else ", differs"}), SD {st.stdev(v):.4f} / {st.pstdev(v):.4f} '
              f'(printed {sd[col]}{"" if s_ok else ", differs"})')

print('\n7. Fig. 6 CPD bars (digitised) against the generated values (from compare.csv)')
far = []
for r in cmp_:
    d, g = float(r['Fig6 CPD_digitised']), float(r['Fig6 CPD_generated'])
    if abs(d - g) > 0.001:
        far.append((int(r['Subject']), d, g))
        print(f'   subject {r["Subject"]:>2}: bar {d:.4f} mm, generated {g:.4f} mm, difference {d - g:+.4f}')
low = [int(r['Subject']) for r in cmp_ if float(r['Fig6 CPD_generated']) < 0.01]
near = max(abs(float(r['Fig6 CPD_digitised']) - float(r['Fig6 CPD_generated'])) for r in cmp_
           if int(r['Subject']) not in [f[0] for f in far])
print(f'   largest difference among the bars within 0.001 mm: {near:.4f} mm')
print(f'   {33 - len(far)} of 33 bars within 0.001 mm; generated values below 0.01 mm: subjects {low}, '
      f'{sum(s in low for s, *_ in far)} of them among the bars that differ')
