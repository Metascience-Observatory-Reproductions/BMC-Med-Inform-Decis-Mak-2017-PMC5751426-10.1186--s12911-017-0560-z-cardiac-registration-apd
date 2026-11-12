"""Digitise the bar heights of Fig. 6 ("The APD results using SSD_SGD_QN and CPD respectively").

Fig. 6 is a bar chart of APD (mm) for the 33 subjects, with blue bars for SSD_SGD_QN and red
bars for CPD, both with 502 control points. The paper gives no numbers for it, so this script
reads the bar heights from the figure image embedded in the article PDF and writes
`fig6_digitized.csv`, which is committed. You only need to run it to redo the digitisation.

Needs the article PDF in sources/ (from https://doi.org/10.1186/s12911-017-0560-z), PyMuPDF
(`pip install pymupdf`) and Pillow. Calibration uses the chart's own horizontal gridlines
(0 to 0.12 mm in steps of 0.02); one pixel is about 0.00034 mm. A bar's top edge is read as the
first row where every pixel across the bar has the bar's colour, so the values read about
0.0003 mm low.
"""
import csv
import io
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PDF = HERE / 'sources' / '10.1186--s12911-017-0560-z.pdf'

try:
    import fitz  # PyMuPDF
    from PIL import Image
except ImportError:
    sys.exit('needs PyMuPDF and Pillow: pip install pymupdf pillow')

doc = fitz.open(PDF)
page = doc[9]                                   # PDF page 10 holds Fig. 6
xref = page.get_images()[0][0]                  # first image on the page is Fig. 6 (894 x 412 px)
img = Image.open(io.BytesIO(doc.extract_image(xref)['image'])).convert('RGB')
im = np.asarray(img).astype(int)
assert im.shape[:2] == (412, 894), im.shape
r, g, b = im[..., 0], im[..., 1], im[..., 2]

# gridlines: rows that are mostly light grey; the lowest is 0, the highest 0.12 mm
grey = (abs(r - g) < 10) & (abs(g - b) < 10) & (r > 180) & (r < 240)
grid = [y for y in range(im.shape[0]) if grey[y].sum() > 300]
y0, ytop = max(grid), min(grid)
px_per_mm = (y0 - ytop) / 0.12

plot = slice(0, y0)                              # above the x-axis (excludes the legend)
red = ((r > 150) & (g < 110) & (b < 110))[plot]
blue = ((b > 150) & (b - r > 60))[plot]


def bars(mask):
    xs = np.where(mask.sum(0) > 3)[0]
    groups, cur = [], [xs[0]]
    for x in xs[1:]:
        if x == cur[-1] + 1:
            cur.append(x)
        else:
            groups.append(cur)
            cur = [x]
    groups.append(cur)
    out = []
    for gp in groups:
        full = np.where(mask[:, gp[1]:gp[-1]].all(1))[0]
        out.append((y0 - full.min()) / px_per_mm)
    return out


cpd, ssd = bars(red), bars(blue)
assert len(cpd) == len(ssd) == 33, (len(cpd), len(ssd))
with open(HERE / 'fig6_digitized.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Subject', 'SSD_SGD_QN (mm, digitised)', 'CPD (mm, digitised)'])
    for i, (s, c) in enumerate(zip(ssd, cpd), 1):
        w.writerow([i, f'{s:.4f}', f'{c:.4f}'])
print(f'gridlines at rows {grid}; {px_per_mm:.0f} px per mm; wrote fig6_digitized.csv (33 subjects)')
