from itertools import product
from pathlib import Path
plans=['']*4
for i,(d,w,a,b) in enumerate(product([4,5],[60,80,90,100],[.75,1,1.25,1.5],[1,-1])):
 plans[i%4]+=f'W{w}A{int(a*100)} {d} {b} 2 .1 1600 {w} {a*.009208151015845567:.14g}\n'
for k,x in enumerate(plans):Path(f'vary{k}').write_text(x)
