from pathlib import Path
import math as m,json
data=json.loads(Path('../inertia/results.json').read_text())['refined']
def clock(h,lam,b,beta,sign):
    c=1/m.sqrt(1+b*b/2)
    speed=c*beta
    def curve(k):
        K=(lam+4*m.sin(k*h/2)**2)/(h*h)
        D=m.sqrt((1+b*b/2)**2+b*b*K)
        w=m.sqrt(K+1+b*b/2+sign*D)
        v=(1+sign*b*b/(2*D))*m.sin(h*k)/(h*w)
        assert abs((K-w*w)*(K+2-w*w)-b*b*w*w)<1e-7
        return w,v
    prev=0
    for j in range(1,2049):
        hi=m.pi*j/(2048*h)
        if curve(hi)[1]>=speed:break
        prev=hi
    else:return None
    lo=prev
    for _ in range(55):
        k=(lo+hi)/2
        if curve(k)[1]>speed:hi=k
        else:lo=k
    w,v=curve(k);q=1e-5
    assert abs((curve(k+q)[0]-curve(k-q)[0])/(2*q)-v)<1e-7
    return (w-v*k)/curve(0)[0]
rows=[]
for d in data:
    for b in [0,-1,-4]:
        for beta in [.3,.6,.8]:
            for s in [-1,1]:
                r=[clock(d['h'],a['lam'],b,beta,s) for a in d['lowest']]
                ref=m.sqrt(1-beta*beta)
                if b==0 and s==-1:
                    for a,v in zip(d['lowest'],r):
                        expected=a['clocks'][[.3,.6,.8].index(beta)]
                        assert (v==None and not expected) or abs(v-expected['rate'])<1e-10
                rows.append(dict(h=d['h'],b=b,beta=beta,branch=s,rates=r,reference=ref))
                if beta==.6 and d['h'] in [1,1/32]:print(d['h'],b,s,r)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
