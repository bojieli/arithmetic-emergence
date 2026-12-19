from score import *
import score
def shift(line,a,count):
    n=len(line);j=floor(a);t=a-j
    nodes=list(range(1-count//2,1+count//2))
    if t==0.:return [line[(i+j)%n]for i in range(n)]
    coeff=[prod((t-k)/(b-k)for k in nodes if k!=b)for b in nodes]
    return [sum(w*line[(i+j+b)%n]for b,w in zip(nodes,coeff))for i in range(n)]
def trajectory(b,rows,t,m,h,count=10):
    start=2*m*t;z=[complex(b[i],b[i+1]) for i in range(start,start+2*m,2)]
    return shift(z,rows[t][10]/h,count)
def bias(n,d,L,f):
    rows,b=read(n,d,L);ref,b0=read(f,d,L)
    h=.2/d;m=5*d*L
    phase_table=calibrate([complex(*z[18:20]) for z in ref[80:201]])
    def evaluate(line,t):
        z=t*m;return [complex(line[2*i],line[2*i+1])for i in range(z,z+m)]
    def factor(line,a):
        j=floor(a);x=a-j
        return [y*.5*x*(1-x)for y in shift([line[(p-1)%m]-2*line[p]+line[(p+1)%m]for p in range(m)],a,2)]
    err=[]
    for t in (150,185):
        w=rows[t][10]/h;s=ref[t][10]/h
        a=evaluate(b,t);r=evaluate(b0,t)
        u,q=shift(a,w,10),shift(r,s,10)
        du,dq=factor(a,w),factor(r,s)
        dot=lambda x,y:sum(e.conjugate()*f for e,f in zip(x,y))
        err.append(((du[0]/u[0]).imag,((dot(dq,u)+dot(q,du))/dot(q,u)+dq[0]/q[0]).imag))
    return [b-a for a,b in zip(*err)],phase_table
def analysis():
    z=json.loads(Path('results.json').read_text());out={}
    for n,r in z.items():
        if 'error'in r or 'g0a'in n or 'a0p'in n:continue
        d,L,g,A,direction,shape=re.fullmatch(r'd(\d+)L(\d+)g(\d+)a(\d+)(p|n)(1|2)',n).groups()
        f=f'd{d}L{L}g{g}a0p1';d=int(d);L=int(L)
        row=out[n]={2:r}
        with_control=all(r[k]for k in ('prepared','isolated','steady','resolved'))
        for count in (6,10):
            score.track=lambda *args:trajectory(*args,count=count)
            row[count]=score.measure(n,d,L,f)
        delta,phase_table=bias(n,d,L,f)
        row['eligible']=with_control
        row['bias']={}
        for j,key in enumerate(('primary','projection')):
            final=row[10][key]['final']
            index=105-10*final
            k=floor(index)
            val=phase_table[k]+(phase_table[k+1]-phase_table[k])*(index-k)-delta[j]
            i=bisect_left(phase_table,val)
            diff=.1*(index-i+1-(val-phase_table[i-1])/(phase_table[i]-phase_table[i-1]))
            row['bias'][key]=dict(prediction=diff,observed=r[key]['final']-final,high_order=row[6][key]['final']-final)
    saved={}
    for n,x in out.items():
        if n[-2]!='p':continue
        name=n[:-2]+'n'+n[-1]
        if name not in out:continue
        y=out[name]
        q=saved[n]=dict(eligible=x['eligible']and y['eligible'],pairs={},shots={})
        for sign,u in zip(('p','n'),(x,y)):
            w=q['shots'][sign]=dict(bias=u['bias'],eligible=u['eligible'],versions={})
            for count in (2,6,10):
                w['versions'][count]={k:u[count][k]for k in ('primary','projection','overlap','expected','passed')}
        for count in (2,6,10):
            pair=combine(x[count],y[count]);pair.pop('trace')
            q['pairs'][count]=pair
        if q['eligible']:
            print(n,[(k,round(a['primary']['ratio'],6),round(a['projection']['ratio'],6))for k,a in q['pairs'].items()])
    Path('interpolation.json').write_text(json.dumps(saved,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':analysis()
