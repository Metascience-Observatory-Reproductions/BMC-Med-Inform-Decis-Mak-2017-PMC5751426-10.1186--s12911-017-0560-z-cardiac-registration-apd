# Reproducing data in "Surface structure feature matching algorithm for cardiac motion estimation" with a random number generator

## Summary

- **86 of the 99 CPD cells of Table 2** (APD for 33 subjects at 202, 302 and 402 control
  points) equal, at the two printed decimals, the first 99 draws of MATLAB's default random
  stream multiplied by 10. The 302-control-point column reproduces in full (33 of 33).
- **Recipe:** `rng('default'); A = 10*rand(33,4)`, one column per CPD setting. The fourth column
  matches 25 of the 33 digitised CPD bars of **Fig. 6** (502 control points) within 0.001 mm.
- Of the 13 Table 2 cells that do not reproduce, **12 differ from the generated value only in
  the digit before the decimal point**. Four of them are printed in bold as "the optimal result".
- The paper presents these values as registration errors of the CPD method on cardiac MR images
  from 33 subjects. It does not say that any values were simulated.

## Paper

Zhengrui Zhang, Xuan Yang, Cong Tan, Wei Guo, Guoliang Chen. "Surface structure feature matching
algorithm for cardiac motion estimation." *BMC Medical Informatics and Decision Making* 2017,
17(Suppl 3):172 (selected articles from IEEE BIBM 2016).
[doi:10.1186/s12911-017-0560-z](https://doi.org/10.1186/s12911-017-0560-z) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC5751426).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table and figure

The paper's registration method (SSD_QN, or SSD_SGD_QN) is compared with two published methods,
GMM and CPD (coherent point drift), by the "Average Perpendicular Distance (APD) between the
mapped model point set and the scene point set".

- **Data.** "Initially, we use a cardiac dataset [26] to evaluate the registration accuracy of
  our method. In this dataset, 33 cardiac MR image sequences are provided." (Results).
- **Table 2**, "The APD (∗10−2 mm) results of 33 subjects using three methods with different
  number of control points", with the footnote "(The bold one is the optimal result, and ‘-’
  denotes divergence)".
  At 402 control points only CPD has values.
- **The text on Table 2:** "We increase the number of control points from 202 to 402. The APD
  results are listed in Table 2, and we show that the results obtained by applying the SSD_QN
  and GMM methods diverge when too many control points used, while CPD is shown to be robust in
  convergence."
- **Fig. 6**, "The APD results using SSD_SGD_QN and CPD respectively": "In Fig. 6, APD results
  obtained for 33 subjects using CPD and SSD_SGD_QN with 502 control points are presented." It
  is a bar chart in mm without printed numbers.
- **Data availability.** "Availability of data and materials": "Not applicable."

## Finding

```matlab
rng('default')          % MATLAB start-up state: Mersenne Twister, seed 5489
A = 10*rand(33, 4);     % 33 subjects x 4 settings, uniform on [0, 10)
% A(:,1)  Table 2, 202 control points, CPD   (x10^-2 mm)
% A(:,2)  Table 2, 302 control points, CPD
% A(:,3)  Table 2, 402 control points, CPD
% A(:,4)  Fig. 6, CPD with 502 control points (in the same units; bar height in mm = A(:,4)/100)
```

- **Distribution.** Every CPD value is a uniform draw on [0, 10) in the table's units
  (×10⁻² mm), printed to two decimals. The CPD columns span 0.12 to 9.65; the GMM and SSD_QN
  columns of the same table span 0.67 to 2.85.
- **One stream, in order.** The three Table 2 columns are stream positions 0–32, 33–65 and
  66–98 (0-based), and the Fig. 6 bars are positions 99–131. That is the order in which `rand(33,4)` fills
  a 33 × 4 matrix, column by column.
- **Cells reproduced.** 202 control points: 24 of 33. 302: 33 of 33. 402: 29 of 33. The 13 that
  differ are listed under *Not explained*.
- **Fig. 6.** As read from the figure image (`digitize_fig6.py`, about 0.0003 mm per pixel),
  25 of the 33 CPD bars lie within 0.001 mm of `A(:,4)/100`. The largest gap among them is
  0.0007 mm.
- The paper does not say that any values in Table 2 or Fig. 6 were simulated.

`python replay.py` (NumPy) compares every CPD cell and digitised bar and writes `compare.csv`.
It ends with:

    86 of 86 claimed Table 2 cells reproduced at the printed precision.

`octave --no-gui --quiet replay.m` (or MATLAB) prints
`86 of 86 claimed Table 2 cells reproduced in MATLAB/Octave.`

## Published vs generated values

Built from `compare.csv`; "generated" is rounded as printed. **Bold** here (not the paper's bold)
marks pairs that do not match: more than 0.005 apart in Table 2, more than 0.001 mm in Fig. 6.

<table>
<thead>
<tr><th rowspan="2">Subject</th><th colspan="2">202 control point, CPD</th><th colspan="2">302 control point, CPD</th><th colspan="2">402 control point, CPD</th><th colspan="2">Fig. 6, CPD (mm)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>digitised</th><th>generated</th></tr>
</thead>
<tbody>
<tr><td>1</td><td>8.15</td><td>8.15</td><td>0.46</td><td>0.46</td><td>5.47</td><td>5.47</td><td>0.0334</td><td>0.0337</td></tr>
<tr><td>2</td><td><b>3.06</b></td><td><b>9.06</b></td><td>0.97</td><td>0.97</td><td><b>6.39</b></td><td><b>1.39</b></td><td><b>0.0459</b></td><td><b>0.0162</b></td></tr>
<tr><td>3</td><td><b>4.27</b></td><td><b>1.27</b></td><td>8.23</td><td>8.23</td><td><b>9.49</b></td><td><b>1.49</b></td><td>0.0790</td><td>0.0794</td></tr>
<tr><td>4</td><td><b>5.13</b></td><td><b>9.13</b></td><td>6.95</td><td>6.95</td><td>2.58</td><td>2.58</td><td>0.0307</td><td>0.0311</td></tr>
<tr><td>5</td><td>6.32</td><td>6.32</td><td>3.17</td><td>3.17</td><td>8.41</td><td>8.41</td><td>0.0528</td><td>0.0529</td></tr>
<tr><td>6</td><td><b>1.98</b></td><td><b>0.98</b></td><td>9.50</td><td>9.50</td><td><b>7.54</b></td><td><b>2.54</b></td><td>0.0162</td><td>0.0166</td></tr>
<tr><td>7</td><td>2.78</td><td>2.78</td><td>0.34</td><td>0.34</td><td>8.14</td><td>8.14</td><td>0.0600</td><td>0.0602</td></tr>
<tr><td>8</td><td>5.47</td><td>5.47</td><td>4.39</td><td>4.39</td><td>2.44</td><td>2.44</td><td>0.0259</td><td>0.0263</td></tr>
<tr><td>9</td><td><b>0.58</b></td><td><b>9.58</b></td><td>3.82</td><td>3.82</td><td>9.29</td><td>9.29</td><td>0.0648</td><td>0.0654</td></tr>
<tr><td>10</td><td>9.65</td><td>9.65</td><td>7.66</td><td>7.66</td><td>3.50</td><td>3.50</td><td>0.0686</td><td>0.0689</td></tr>
<tr><td>11</td><td>1.58</td><td>1.58</td><td>7.95</td><td>7.95</td><td>1.97</td><td>1.97</td><td>0.0745</td><td>0.0748</td></tr>
<tr><td>12</td><td><b>1.71</b></td><td><b>9.71</b></td><td>1.87</td><td>1.87</td><td><b>9.51</b></td><td><b>2.51</b></td><td>0.0448</td><td>0.0451</td></tr>
<tr><td>13</td><td>9.57</td><td>9.57</td><td>4.90</td><td>4.90</td><td>6.16</td><td>6.16</td><td><b>0.0183</b></td><td><b>0.0084</b></td></tr>
<tr><td>14</td><td>4.85</td><td>4.85</td><td>4.46</td><td>4.46</td><td>4.73</td><td>4.73</td><td>0.0228</td><td>0.0229</td></tr>
<tr><td>15</td><td><b>2.25</b></td><td><b>8.00</b></td><td>6.46</td><td>6.46</td><td>3.52</td><td>3.52</td><td>0.0910</td><td>0.0913</td></tr>
<tr><td>16</td><td>1.42</td><td>1.42</td><td>7.09</td><td>7.09</td><td>8.31</td><td>8.31</td><td>0.0152</td><td>0.0152</td></tr>
<tr><td>17</td><td>4.22</td><td>4.22</td><td>7.55</td><td>7.55</td><td>5.85</td><td>5.85</td><td>0.0821</td><td>0.0826</td></tr>
<tr><td>18</td><td>9.16</td><td>9.16</td><td>2.76</td><td>2.76</td><td>5.50</td><td>5.50</td><td>0.0531</td><td>0.0538</td></tr>
<tr><td>19</td><td>7.92</td><td>7.92</td><td>6.80</td><td>6.80</td><td>9.17</td><td>9.17</td><td>0.0990</td><td>0.0996</td></tr>
<tr><td>20</td><td>9.59</td><td>9.59</td><td>6.55</td><td>6.55</td><td>2.86</td><td>2.86</td><td><b>0.0255</b></td><td><b>0.0078</b></td></tr>
<tr><td>21</td><td>6.56</td><td>6.56</td><td>1.63</td><td>1.63</td><td>7.57</td><td>7.57</td><td>0.0441</td><td>0.0443</td></tr>
<tr><td>22</td><td>0.36</td><td>0.36</td><td>1.19</td><td>1.19</td><td>7.54</td><td>7.54</td><td>0.0103</td><td>0.0107</td></tr>
<tr><td>23</td><td>8.49</td><td>8.49</td><td>4.98</td><td>4.98</td><td>3.80</td><td>3.80</td><td>0.0959</td><td>0.0962</td></tr>
<tr><td>24</td><td>9.34</td><td>9.34</td><td>9.60</td><td>9.60</td><td>5.68</td><td>5.68</td><td><b>0.0621</b></td><td><b>0.0005</b></td></tr>
<tr><td>25</td><td>6.79</td><td>6.79</td><td>3.40</td><td>3.40</td><td>0.76</td><td>0.76</td><td>0.0769</td><td>0.0775</td></tr>
<tr><td>26</td><td>7.58</td><td>7.58</td><td>5.85</td><td>5.85</td><td>0.54</td><td>0.54</td><td>0.0814</td><td>0.0817</td></tr>
<tr><td>27</td><td>7.43</td><td>7.43</td><td>2.24</td><td>2.24</td><td>5.31</td><td>5.31</td><td>0.0866</td><td>0.0869</td></tr>
<tr><td>28</td><td>3.92</td><td>3.92</td><td>7.51</td><td>7.51</td><td>7.79</td><td>7.79</td><td><b>0.0155</b></td><td><b>0.0084</b></td></tr>
<tr><td>29</td><td>6.55</td><td>6.55</td><td>2.55</td><td>2.55</td><td>9.34</td><td>9.34</td><td><b>0.0410</b></td><td><b>0.0400</b></td></tr>
<tr><td>30</td><td>1.71</td><td>1.71</td><td>5.06</td><td>5.06</td><td>1.30</td><td>1.30</td><td><b>0.0562</b></td><td><b>0.0260</b></td></tr>
<tr><td>31</td><td><b>1.06</b></td><td><b>7.06</b></td><td>6.99</td><td>6.99</td><td>5.69</td><td>5.69</td><td><b>0.0821</b></td><td><b>0.0800</b></td></tr>
<tr><td>32</td><td><b>1.32</b></td><td><b>0.32</b></td><td>8.91</td><td>8.91</td><td>4.69</td><td>4.69</td><td>0.0428</td><td>0.0431</td></tr>
<tr><td>33</td><td>2.77</td><td>2.77</td><td>9.59</td><td>9.59</td><td>0.12</td><td>0.12</td><td>0.0907</td><td>0.0911</td></tr>
</tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The Mean row.** For the four GMM and SSD_QN columns and for 202-point CPD, the printed mean
   equals the mean of the 33 printed cells (CPD: 4.96 printed, 4.9558 computed; the generated
   values average 5.9783). For 302-point CPD the printed mean is **5.79**, while both the
   printed cells and the generated values average **5.193** (5.1933 and 5.1935). For 402-point
   CPD it is **5.46**, against 5.4836 for the printed cells and 4.7258 for the generated values.
2. **The non-reproduced cells keep their decimals.** In 12 of the 13 Table 2 cells that do not
   match, the two decimals equal the generated value's and only the units digit differs (for
   example subject 9, 202 points: 0.58 printed, 9.58 generated). The exception is subject 15,
   202 points: 2.25 printed, 8.00 generated.
3. **Bold cells.** At 202 control points CPD is printed in bold for subjects 9, 12, 16, 22, 31
   and 32. Four of these (9, 12, 31, 32) are non-reproduced cells. Among the 9 non-reproduced
   cells at 202 points, the printed CPD value is below both GMM and SSD_QN in 4. The generated
   value would be lowest in 2 (subjects 6 and 32).
4. **Table 1 (102 control points)** is not reproduced by any generator. Its CPD column spans
   1.07 to 9.74, and two values each appear twice in mirrored positions: 6.72 (cases 21 and 26)
   and 9.37 (cases 22 and 25). The text says "the APD results of SSD_QN are smaller than that of
   GMM and CPD for most subjects". In the table, the column headed SSD_QN is never the smallest
   of the three, and the column headed GMM is smallest in 25 of 33 cases.
5. **Tables 3–5** (other datasets): every printed Mean and Std agrees with the rows (Std as the
   sample SD), except Table 3's SSD_QN mean (1.39 printed, 1.3954 computed).
6. **Fig. 6 bars that differ.** All four generated values below 0.01 mm (subjects 13, 20, 24,
   28) are among the eight bars that differ. Each of the eight bars is drawn higher than the
   generated value.

## Not explained

- **13 Table 2 cells:** 202 control points, subjects 2, 3, 4, 6, 9, 12, 15, 31 and 32; 402
  control points, subjects 2, 3, 6 and 12. Twelve differ only in the units digit. These may be
  later edits to generated values, or values from another source that happen to share the
  decimals. Subject 15 (2.25) shares no digit with the generated 8.00.
- **The 302 and 402 CPD means** (5.79 and 5.46). They equal neither the printed cells nor the
  generated values.
- **Eight Fig. 6 CPD bars** (subjects 2, 13, 20, 24, 28, 29, 30, 31). Six of them differ from
  the generated values by 0.007 to 0.062 mm. Subjects 29 and 31 differ by 0.0010 and
  0.0021 mm (3 and 6 pixels), which may be digitisation error or a real difference.
- **All other columns.** Table 1, the GMM and SSD_QN columns of Table 2, and Tables 3–5 are not
  reproduced by any indexed generator or seed (`rngdetect` deep screen, 1,104 seeds × 24
  generator streams; output in `screen/out/`). The SSD_SGD_QN bars of Fig. 6 were digitised
  (`fig6_digitized.csv`) but are too coarse to screen.

## Open checks

- Figs. 9 and 12 (the other two datasets) were inspected but not digitised; their CPD bars track
  the other methods' bars and do not look like uniform draws.
- A higher-resolution Fig. 6 from the publisher would settle subjects 29 and 31.
- No open-access copy of an IEEE BIBM 2016 conference version was found to compare.

## Technical notes

- MATLAB's `rand` doubles are bit-identical to NumPy's
  `np.random.RandomState(5489).random_sample()`. `replay.py` therefore draws 132 values and
  reshapes them to (4, 33), which is MATLAB's column-major `rand(33,4)`. Octave reaches the same
  stream by loading `mt19937_seed5489_state.txt` (624 MT19937 words, then `1`).
- A Table 2 cell counts as reproduced when it is within half a printed unit (0.005) of the
  generated value. `replay.py` fails if any cell outside the 13 listed misses, or if one of the
  13 matches.
- The `rngdetect` screen reported three blocks (74 cells; *Generator details* below): 302
  points, all 33 (positions 33–65); 402 points, subjects 7–33 without subject 12 (72–98); 202
  points, subjects 16–30 (15–29). The single `rand(33,4)` call
  adds the remaining reproduced cells (9 at 202 points, 3 at 402 points) and the Fig. 6 bars.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'CPD' | `np.random.seed(5489)`, then `0 + 10 * np.random.random_sample(66)` | `rng('default')`, then `0 + 10 * rand(66, 1)` | 33–65 | 33 of 33 |
| F1B2 | Table 2, column 'CPD' | `np.random.seed(5489)`, then `0 + 10 * np.random.random_sample(99)` | `rng('default')`, then `0 + 10 * rand(99, 1)` | 72–98 | 26 of 26 |
| F1B3 | Table 2, column 'CPD' | `np.random.seed(5489)`, then `0 + 10 * np.random.random_sample(30)` | `rng('default')`, then `0 + 10 * rand(30, 1)` | 15–29 | 15 of 15 |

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
| `table2_apd.csv` | Table 2 as published, with its bold cells |
| `table1_apd.csv`, `table3_apd.csv`, `table4_apd.csv`, `table5_dm.csv` | the other tables |
| `fig6_digitized.csv`, `digitize_fig6.py` | Fig. 6 bar heights and the script that reads them from the PDF |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any unexpected mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated (exact) and diff per subject and column |
| `screen/` | `rngdetect` screen of the columns that do not reproduce |
| `sources/` | the article PDF; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "Publication costs were funded by National Natural Science Foundation of China (U1301251) and Shenzhen Fundamental Research Program."
