from reference import bands
import subprocess as sp,sys
cases=[(r,w,b) for w in (12,22,32,36,13,17,23,31)for r in [1,2,3,4,6,12]for b in range(2)]
rows=sp.check_output([sys.argv[1]],input=''.join(' '.join(map(str,c))+'\n'for c in cases),text=True)
open('hold.txt','w').write(rows)
for r,w,b in cases:print(r,w,b,*bands(r,w,b))
