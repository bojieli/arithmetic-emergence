"""Reproduce round 49 diagnostics from recorded trajectories, without network access."""
from freeze import *
import cpu,statistics
def fit(x,y):
    m=sum(x)/len(x)
    c=sum(y)/len(y)
    b=sum((u-m)*(v-c) for u,v in zip(x,y))/sum((u-m)**2 for u in x)
    return c-b*m,b
def slope(z):return fit(range(len(z)),z)[1]
def amp(q):
    y=[math.log(z[10]/q[0][10])/2 for z in q]
    def pred(log):
        x=[math.log(k) if k and log else k for k in range(len(y))]
        a,b=fit(x[360:721],y[360:721])
        return dict(intercept=a,slope=b,log_RMSE=math.sqrt(sum((a+b*x[i]-y[i])**2 for i in range(721,1201))/480))
    return dict(rate_480_960=slope(y[480:961]),rate_720_1200=slope(y[720:1201]),
                local=[slope(y[j:j+121]) for j in range(0,1200,120)],exponential=pred(False),power=pred(True))
def clock_pair(q,r,T):
    def phase(x,j):
        angles=[0.]
        for a,b in zip(x[:T],x[1:T+1]):angles.append(angles[-1]+math.remainder(b[j]-a[j],math.tau))
        return slope(angles)
    speed=[x[0]-y[0] for y,x in zip(q[:T],q[1:T+1])]
    assert max(map(abs,speed))<1
    P=sum(math.sqrt(1-v*v) for v in speed)/T
    U,D=[phase(q,i)/phase(r,i) for i in (4,6)]
    return dict(T=T,P=P,carrier=U,tag=D,differential=D/U-1,carrier_error=U/P-1,tag_error=D/P-1,
                min_pair_core=min(x[3] for rows in (q,r) for x in rows[:T+1]),min_tag=min(x[7] for rows in (q,r) for x in rows[:T+1]))
def summarize(rows):
    out=[]
    for cfg,q in rows.items():
        r=dict(cfg=cfg,horizons=horizons(q),minimum_sphere=min(z[3] for z in q),minimum_slab=min(z[9] for z in q),growth=amp(q),
               gain=[z[10]/q[0][10] for z in q[::120]],second_fraction=[z[11]/(z[10]+z[11]) for z in q[::120]])
        if len(q[0])==14:r['max_drift']=max(abs(z[-1]/q[0][-1]-1) for z in q)
        if cfg[4]:
            rest=rows[(*cfg[:4],0.,*cfg[5:])]
            r['clocks']=[clock_pair(q,rest,t) for t in [120,240,480,720,960,1200]]
        out.append(r)
    return out
def verified(name):
    for line in (root/name).read_text().splitlines():
        h,f=line.split()
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
def main():
    for file in ['preregistration.sha256','prediction.sha256','intervention.sha256','supplement.sha256']:verified(file)
    out={}
    out['cpu']=cpu.check()
    tangent=read('tangent_history.txt')
    control=read('calibration_history.txt')
    hold=read('holdout_history.txt')
    locked=json.loads((root/'predictions.json').read_text())
    scores=[]
    for p in locked:
        cfg=tuple(p['cfg'])
        q=hold[cfg]
        obs=horizons(q)
        assert p['thresholds']==horizons(tangent[(*cfg[:5],1.,*cfg[6:])])
        scores.append(dict(cfg=cfg,pred=p['thresholds'],actual=obs,rel=obs['half']/p['thresholds']['half']-1,
                           gain_error=[q[t][10]/q[0][10]/y-1 for t,y in zip([240,480,720,960,1200],p['weights'])]))
    out['scores']=scores
    print('Holdout exact and within 10%',sum(s['rel']==0 for s in scores),sum(abs(s['rel'])<=.1 for s in scores))
    print('max abs gain errors',[max(abs(q['gain_error'][i]) for q in scores) for i in range(5)])
    for name,rows in [('tangent',tangent),('control',control),('holdout',hold)]:
        group=out[name]=summarize(rows)
        print(name,len(group),sum(q['growth']['exponential']['log_RMSE']<q['growth']['power']['log_RMSE'] for q in group))
    secant=[x for x in out['control'] if x['cfg'][7]]
    assert len(secant)==10 and max(x['max_drift'] for x in secant)<1e-10
    for name in ['intervention','ext20','ext40']:
        out[name]=summarize(read(name+'_history.txt'))
    assert [len(out[k]) for k in ('intervention','ext20','ext40')]==[32,12,12]
    out['hashes']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.glob('*history.txt'))}
    (root/'results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
