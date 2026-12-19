from run import *
import itertools
def read(rows):
    a=[0.];tau=[0.]
    for x,y in zip(rows,rows[1:]):
        a.append(a[-1]+m.remainder(x[3]-y[3],m.tau))
        tau.append(tau[-1]+.1*m.sqrt(1-(10*(y[0]-x[0])/x[-1])**2))
    return a,tau
def evaluate(x,y,t):
    i=max(1,bisect.bisect_left(x,t));return y[i-1]+(t-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])
r=[[[]for i in range(4)]for mode in range(2)]
for ln in Path('tracking.tsv').read_text().splitlines():
    mode,i,n,*x=map(float,ln.split())
    r[int(mode)][int(i)].append(x)
out=[]
lab=[.1*i for i in range(321)]
for mode,group in enumerate(r):
    signals=[read(q)for q in group]
    rest=signals[0][0]
    records=[]
    for i,(p,tau) in enumerate(signals[1:]):
        q=[]
        for n in (50,100,150,200,250,280,290,300):
            delay=lab[n]-tau[n];obs=lab[n]-evaluate(rest,lab,p[n])
            q.append(dict(t=lab[n],delay=delay,observed=obs,ratio=obs/delay))
        records.append(q)
        print(mode,(i+2)*.05,'ratios',*(round(z['ratio'],4)for z in q))
    compare=[]
    for rule in ('elapsed','proper','leading'):
        angles=[]
        for p,tau in signals:
            t=tau if rule=='proper' else lab
            if rule=='leading':
                t=[0.]
                for x,y in zip(tau,tau[1:]):t.append(t[-1]+.05*(1+(10*(y-x))**2))
            angles.append([evaluate(t,p,u)for u in lab[:281]])
        dif=[x-y for a,b in itertools.combinations(angles,2)for x,y in zip(a,b)]
        compare.append(dict(rule=rule,peak=max(map(abs,dif)),rms=m.sqrt(sum(x*x for x in dif)/len(dif))))
    print(compare)
    out.append(dict(mode=mode,records=records,compare=compare))
json.dump(out,open('checkpoints.json','w'),indent=1)
