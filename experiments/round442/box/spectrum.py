import json,math,cmath
from audit import fit

for line in open('snapshot.jsonl'):
    a,rows=json.loads(line)
    if rows[-1][0]!=20000: continue
    for key in ['Q','E25','F']:
        d=[r for r in rows if r[0]>=10000 and (key=='Q' or r[3]!=None)]
        if key=='E25' and any(len(r[4])!=1 for r in d): continue
        x=[r[0] for r in d]
        y=[r[1] if key=='Q' else r[3] if key=='F' else r[4][0][7] for r in d]
        z=fit(x,y)[2]
        w=[.5-.5*math.cos(math.tau*i/10000) for i in x]
        def amp(c):
            return 2*abs(sum(v*h*cmath.exp(-1j*math.tau*c*t/10000) for t,h,v in zip(x,w,z)))/sum(w)
        s=[amp(k/10) for k in range(501)]
        peaks=sorted([(v,100000/k) for k,v in enumerate(s[1:-1],1) if s[k-1]<v>=s[k+1]],reverse=True)
        print(a['out'],key,'slow max %.5g'%max(s[40:71]),'amplitude,period',[(round(v,6),round(p,1)) for v,p in peaks[:5]])
