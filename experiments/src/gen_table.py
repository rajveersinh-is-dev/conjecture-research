import sys
sys.path.insert(0, 'experiments/src')
import forests as F
from fractions import Fraction

rows = []
for a in range(1, 13):
    for b in range(a, 13):
        parts = (a, b)
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        rows.append((a, b, um / ud))

with open('paper/table_appendix.tex', 'w') as f:
    f.write('\\begin{longtable}{rrr|rrr|rrr}\n\\toprule\n$a$ & $b$ & $\\umu/\\ud$ & $a$ & $b$ & $\\umu/\\ud$ & $a$ & $b$ & $\\umu/\\ud$ \\\\\n\\midrule\n')
    # group rows into triples
    for i in range(0, len(rows), 3):
        chunk = rows[i:i + 3]
        cells = []
        for (a, b, r) in chunk:
            cells.append(f'{a} & {b} & {float(r):.4f}')
        while len(cells) < 3:
            cells.append('& &')
        f.write(' & '.join(cells) + ' \\\\\n')
    f.write('\\bottomrule\n\\end{longtable}\n')
print('\n'.join(' '.join(f'{a},{b}:{float(r):.4f}' for a, b, r in rows[i:i + 6]) for i in range(0, len(rows), 6)))
print('rows written:', len(rows))
