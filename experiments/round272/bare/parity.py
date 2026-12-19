from pathlib import Path
from decimal import Decimal
def check(path='raw.txt'):
    u={}
    for z in Path(path).read_text().splitlines():
        v=z.split()
        if len(v)!=7:continue
        key=tuple(map(int,v[:5]))
        u[key]=tuple(map(Decimal,v[5:]))
    err=[]
    for (i,a,b,c,t),pair in u.items():
        if i%8==4:
            ref=u[i-3,-a,-b,-c,t]
            err.append(max(abs(x-y)/ref[0] for x,y in zip(pair,ref)))
    print('reversal comparison count',len(err),'maximum discrepancy',max(err))
    if path=='raw.txt':assert len(err)==1140
if __name__=='__main__':check()
