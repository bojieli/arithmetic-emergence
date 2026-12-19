from pathlib import Path
import sys
exec(Path('../../round965/audit/prepare.py').read_text().split('for tag,count')[0])
from collections import Counter
rows=Path(sys.argv[1]).read_text().splitlines()
assert len(rows)==750
for k,row in enumerate(rows):
 n,j,*q=map(int,row.split())
 assert n==len(q)==500*(1+k%3) and j==k//3%125
 assert Counter(q)=={v:n//5 for v in [81,169,324,484,841]}
 print(n,j,*coeff(q),*q)
