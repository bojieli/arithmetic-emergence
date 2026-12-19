from pathlib import Path
from math import log2
print('N dt peak_A peak_A64 exponent_at_A64')
for n in [5,11,19,31,41,51,101]:
 for dt in [.05,.025,.0125,.00625,.003125]:
  for f in Path('results').glob(f'*/{n}_100_{dt}_1.out'):
   a=[float(r.split()[-1]) for r in f.read_text().splitlines()]
   print(n,dt,'%.6g'%a[0],'%.6g'%a[12],round(log2(a[12]/a[14]),6))
