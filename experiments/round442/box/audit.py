import json
from statistics import mean
from math import sqrt

def fit(x,y):
    xm,ym=mean(x),mean(y)
    xx=sum((i-xm)**2 for i in x)
    b=sum((i-xm)*(j-ym) for i,j in zip(x,y))/xx
    res=[j-ym-b*(i-xm) for i,j in zip(x,y)]
    return b,sqrt(sum(v*v for v in res)/(len(x)-2)/xx),res

def peaks(x,y):
    z=fit(x,y)[2]
    norm=sum(v*v for v in z)
    ac=[sum(a*b for a,b in zip(z,z[k:]))/norm for k in range(len(z)//3+1)]
    return [(int(x[k]-x[0]),round(v,2)) for k,v in enumerate(ac[1:-1],1)
            if v>.2 and ac[k-1]<v>=ac[k+1]]

for line in open('snapshot.jsonl'):
    a,rows=json.loads(line)
    print(a['out'], 'orig L',a['N']*a['dx'],'t',rows[-1][0])
    if '439' in a['out']: ref=rows
    if 'box256' in a['out']:
        assert {k:v for k,v in a.items() if k!='out'}=={k:v for k,v in json.loads(open('snapshot.jsonl').readline())[0].items() if k!='out'}
        print('max replay differences Q,E',*[max(abs(i[k]-j[k]) for i,j in zip(rows,ref)) for k in (1,2)])
    full=[r for r in rows if r[3]!=None]
    print('single detections',sum(len(r[4])==1 for r in full),'/',len(full))
    late=[r for r in rows if r[0]>=10000]
    if len(late)<301: continue
    for key in ['Q','E','F','E25']:
        data=late if key in ('Q','E') else [r for r in late if r[3]!=None]
        if key=='E25' and any(len(r[4])!=1 for r in data): continue
        x=[r[0] for r in data]
        y=[r[4][0][7] if key=='E25' else r[['t','Q','E','F'].index(key)] for r in data]
        if key in ('Q','E25'): print(key,'ACF',peaks(x,y))
        if x[-1]<20000: continue
        def blocks(v):
            n=(len(v)-1)//10
            return [mean(v[i*n:(i+1)*n]) for i in range(10)]
        b,se,_=fit(blocks(x),blocks(y))
        print(key,'diagnostic only: mean %.7g raw slope %.5g block slope %.5g block SE %.4g'%(mean(y),fit(x,y)[0],b,se))
