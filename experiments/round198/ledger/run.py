from acquire import *
from math import isfinite,fsum,log2
from statistics import median
kin=1/Z
pot=E2
def span(v):return [min(v),max(v)]
def maxabs(v):return max(map(abs,v))
def peak(y):return maxabs(x-y[0] for x in y)
def ratio(v,u):return v/u if u else None
def evaluate_case(c):
    n=c['n'];count=c['M']*c['W'];h=.2/n;ds=h*h;stride=4*n
    rows=[list(map(float,t.split())) for t in file(c).read_text().splitlines()]
    assert len(rows)==c['T']*stride+1 and all(t[0]==c['index'] and t[1]==i and len(t)==(40 if i%stride==0 else 29) and all(map(isfinite,t)) for i,t in enumerate(rows))
    sums=dict(angular_work=0.,angular_modulation=0.,neutral_work=0.,neutral_modulation=0.,outer_work=0.,outer_modulation=0.,flux=0.,uniform_work=0.)
    history=[];balances=[];act=[];intensity=[]
    for i,t in enumerate(rows):
        a=t[2:9];r=t[9:29]
        pt=r[0]/count;ps=r[1]/count;dv=r[2]/count;F=r[3]/count;out=r[19]
        cur=e[i%4];corr=pot*dv-kin*h*cur*cur*ps
        angular=ds*(a[0]+a[1])
        zero=.5*ds*kin*count*pt*pt
        neutral=ds*(.5*kin*r[4]+r[5])-zero
        outer=ds*(.5*kin*(r[10]-2*pt*r[11]+out*pt*pt)+r[12])
        residual=dict(angular=angular-sums['angular_work']-sums['angular_modulation'],zero=zero-sums['uniform_work'],
            neutral=neutral-sums['neutral_work']-sums['neutral_modulation'],outer=outer-sums['flux']-sums['outer_work']-sums['outer_modulation'])
        balances.append(residual);act.append([ds*a[4],ds*a[5]])
        if i%stride==0:
            U=ds*sum(t[31:33])
            Qr,Qz,Q1,off1,Q2,off2=t[34:40]
            assert off1==off2==0
            free=Qr+Qz+Q1+Q2
            now=dict(time=i*h,charged=Q1+Q2,first=Q1,second=Q2,nonuniform=Qr,uniform=Qz,free=free,interaction=U,
                instant=free+ds*a[6],centered=free+U,averaged=ds*(a[0]+.5*kin*r[4]+t[33])+U,
                angular_local=angular,zero_local=zero,neutral_local=neutral,outer=outer,raw=ds*a[6],sixth=ds*t[32],coupled=ds*t[31],**sums)
            history.append(now)
        fac=.5*ds*n*n
        wf=fac*kin*h*cur
        sums['angular_work']+=ds*a[2];sums['angular_modulation']+=ds*a[3]
        sums['uniform_work']+=wf*count*ps*F
        sums['neutral_work']+=wf*(r[6]-count*ps*F)
        sums['neutral_modulation']+=fac*r[7]
        sums['outer_work']+=wf*(r[15]-ps*r[13]-F*r[14]+out*ps*F)
        sums['outer_modulation']+=fac*(r[16]-corr*r[17])
        sums['flux']+=.5*fac*pot*(r[18]-dv*r[8])
    def series(k):return [x[k] for x in history]
    E0=sum(c['energy'])
    transfer=max(series('nonuniform'));loss=peak(series('charged'))
    balance={k:peak([x[k] for x in balances]) for k in balances[0]}
    accuracy=dict(calibration=max(abs(history[0][k]/v-1) for k,v in zip(['first','second'],c['energy']) if v),
        action=max(abs(x/y-1) for p in act for x,y in zip(p,c['action']) if y),peak=rows[0][29],peak_mean=rows[0][30],
        local=balance,local_relative=max(balance.values())/E0,transfer_relative=ratio(max(balance.values()),transfer),
        uniform=maxabs(x['uniform']-x['zero_local'] for x in history)/E0)
    estimates={}
    for k in ('free','instant','centered','averaged'):
        exc=peak(series(k))
        estimates[k]=dict(excursion=exc,relative=exc/E0,vs_neutral=ratio(exc,transfer),vs_angular=ratio(exc,loss),terminal=history[-1][k]-history[0][k])
    last=history[-1]
    return dict(index=c['index'],group=c['group'],q=c['q'],n=n,law=c['law'],E0=E0,accuracy=accuracy,estimates=estimates,history=history,
      transfer=transfer,loss=loss,peak_zero=max(series('uniform')),fraction=transfer/E0,peak_interaction=maxabs(series('interaction')),
      transport=dict(outer=last['outer'],net=last['flux'],max=max(series('flux')),work=last['outer_work'],modulation=last['outer_modulation'],
            transported=ratio(last['flux'],last['outer']),generated=ratio(last['outer_work'],last['outer']),outer_fraction=ratio(last['outer'],last['nonuniform'])))
def evaluate(partial=False):
    verify()
    rows=[evaluate_case(c) for c in schedule() if not partial or file(c).exists()]
    orders=[];comparison=[]
    keys=['free','instant','centered','averaged']
    for x in rows:
        if x['group'] in ('primary','finer','pair','strong','strong_pair'):
            p=next((p for p in rows if p['group']==('primary' if x['group']=='finer' else x['group']) and p['law']==x['law'] and p['q']==x['q'] and 2*p['n']==x['n']),None)
            if p:
                orders.append(dict(index=x['index'],prior=p['index'],n=x['n'],q=x['q'],law=x['law'],group=x['group'],
                 exponent={k:log2(p['estimates'][k]['vs_neutral']/x['estimates'][k]['vs_neutral']) for k in keys}))
        if x['group'] in ('box','half_amp','half_gamma'):
            p=next(p for p in rows if p['group']=='primary' and p['law']==x['law'] and p['q']==x['q'] and p['n']==4)
            comparison.append(dict(index=x['index'],group=x['group'],law=x['law'],q=x['q'],prior=p['index'],
                transfer=x['transfer']/p['transfer'],zero=x['peak_zero']/p['peak_zero'],flux=x['transport']['net']/p['transport']['net'],
                field=(x['transfer']+x['peak_zero'])/(p['transfer']+p['peak_zero']),**{k:x['estimates'][k]['excursion']/p['estimates'][k]['excursion'] for k in keys}))
    return dict(rows=rows,orders=orders,comparisons=comparison,expected=len(schedule()))
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=evaluate(partial)
    for r in d['rows']:
        print(r['index'],r['n'],r['group'],r['law'],r['q'],*[format(v,'.5g') if v is not None else '-' for v in [r['accuracy']['calibration'],r['accuracy']['local_relative'],r['fraction'],r['estimates']['free']['relative'],r['estimates']['centered']['vs_neutral'],r['transport']['transported']]])
    if not partial:Path('results.json').write_text(json.dumps(d,allow_nan=False,indent=2)+'\n')
