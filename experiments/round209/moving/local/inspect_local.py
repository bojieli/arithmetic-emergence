from send import *
from run import judge
from observer import read
from math import floor
beta=((1+1/r)/2)**2
def row_data(c,name,spectral):
    h=c['h'];R=round(4.5/h);B=round(4/h)
    data={}
    for line in Path(name+('.probe'if spectral else '.txt')).read_text().splitlines():
        if not line.startswith('L '):continue
        row=line.split();k=round(int(row[1])*h*10)
        x=list(map(float,row[2:]))
        assert len(x)==4*(2*R+1)+(0 if spectral else 2*(2*B+1))
        U={j-R:complex(x[4*j],x[4*j+1])for j in range(2*R+1)}
        D={j-R:beta*complex(x[4*j+2],x[4*j+3])for j in range(2*R+1)}
        W=x[4*(2*R+1):]
        weights={j-B:W[2*j:2*j+2]for j in range(2*B+1)}if W else {}
        data[k]=(U,D,weights)
    assert sorted(data)==list(range(270,421))
    return data
def linear(series,k):
    j=floor(k);a=k-j
    return series[j]*(1-a)+a*series[j+1]
def cubic(series,k):
    j=floor(k);a=k-j
    return (-a*(a-1)*(a-2)*series[j-1]+3*(1+a)*(a-1)*(a-2)*series[j]-3*(1+a)*a*(a-2)*series[j+1]+(1+a)*a*(a-1)*series[j+2])/6
def estimate(method,h,U,D):
    if method=='fixed':return dict(x=0.,v=0.,choices=1,amp=abs(U[0]))
    limit=round(3/h)
    grid=range(-limit,limit+1)
    G={i:(U[i-2]-8*U[i-1]+8*U[i+1]-U[i+2])/(12*h)for i in range(-limit-2,limit+3)}
    if method=='peak':
        j=max(grid,key=lambda j:(abs(U[j]),-abs(j)))
        a,b,c=[abs(U[i])**2 for i in (j-1,j,j+1)]
        if a-2*b+c>=0:return dict(fail='no spatial peak')
        z=j+.5*(a-c)/(a-2*b+c)
        if abs(z)>limit:return dict(fail='peak outside search')
        u=linear(U,z);v=-c2*(linear(G,z)/u).imag/(linear(D,z)/u).imag
        return dict(x=z*h,v=v,amp=abs(u),choices=1)
    F={i:(D[i].conjugate()*G[i]).imag for i in grid}
    candidates=[]
    for i in grid:
        if F[i]==0:z=i
        elif i==limit or F[i]*F[i+1]>0 or F[i+1]==0:continue
        else:z=i+F[i]/(F[i]-F[i+1])
        u=linear(U,z);g=linear(G,z);d=linear(D,z)
        if abs(u)<.1*max(abs(q) for i,q in U.items() if abs(i*h)<=4.25)or abs(d)<1e-14:continue
        v=-c2*(g/d).real
        if abs(v)<=.6*speed:candidates.append((abs(u),-abs(z),z*h,v))
    if not candidates:return dict(fail='no derivative root')
    a,_,x,v=max(candidates)
    return dict(x=x,v=v,amp=a,choices=len(candidates))
def extract(c,data,method,interp,stationary):
    step=c['h'];pred=estimate(method,step,*data[294][:2])
    if 'fail'in pred:return pred,None
    start,finish=(270,420)if stationary else (294,393)
    rec=[None]*421
    for j in range(start,finish+1):
        U,_,w=data[j];p=pred['x']+pred['v']*(j-294)/10
        if abs(p)>4:return dict(**pred,fail='aperture exit'),None
        y=interp(U,p/step)
        q=dict(x=p,signal=y)
        if w:q.update(zip(('intensity','charge'),w[(1 if p>=0 else -1)*floor(abs(p)/step+.5)]))
        rec[j]=dict(paths={'local':q},circQ=1.)
    return pred,rec
def evaluate(jobs_to_read,free):
    rows={};all_cases={};seen={}
    for j in jobs_to_read:
        for name,c in jobs(j).items():
            if free and c['gamma']:continue
            suffix='.probe' if free else '.txt'
            if not Path(name+suffix).exists():continue
            raw=row_data(c,name,free)
            base=Path('..')/name
            actual,_=read(c,str(base),free)
            assert len(actual)==451
            ref=max(abs(x['paths']['axis']['signal']) for x in actual)
            diff=max(abs(row[0][0]-actual[n]['paths']['axis']['signal'])for n,row in raw.items())/ref
            if not free:
                f0=max(abs(row[2][0][i]-actual[n]['paths']['drift'][key]) for n,row in raw.items() for i,key in enumerate(('intensity','charge')))
                assert f0<1.e-9
            assert diff<1.e-7
            metrics=all_cases[name]=dict(config=c,check=diff,estimators={})
            for method in ('complex','peak','fixed'):
                for interp in (linear,cubic):
                    key=method+'_'+interp.__name__
                    is_rest=not c['velocity']
                    p,r0=extract(c,raw,method,interp,is_rest)
                    obs=metrics['estimators'][key]=dict(estimate=p)
                    if is_rest:
                        seen[name,key]=r0;continue
                    stationary=f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"
                    rest=seen.get((stationary,key))
                    if rest is None or r0 is None:continue
                    s=judge(c,rest,r0,'local',not free)
                    s.pop('resultant')
                    obs.update(score=s,speed_bias=p['v']-c['velocity'],origin_error=p['x']+4.95*c['velocity'],
                        max_nominal_error=max(abs(r0[j]['paths']['local']['x']-c['velocity']*(j*.1-34.35))for j in range(294,394)),
                        max_charge_error=max(abs(r0[j]['paths']['local']['x']-actual[j]['paths']['charge']['x'])for j in range(294,394)))
            print(name,*[(k.split('_')[0],round(o['estimate'].get('v',-99),5),round(o.get('score',{}).get('ratio')or -99,5),o.get('score',{}).get('accepted'),o.get('score',{}).get('floor'),o['estimate'].get('fail',''))for k,o in metrics['estimators'].items() if k.endswith('linear')and not k.startswith('fixed')])
    return all_cases
if __name__=='__main__':
    isfree='free'in sys.argv
    results=evaluate(range(5 if isfree else 4),isfree)
    Path('linear.json'if isfree else 'results.json').write_text(json.dumps(results,allow_nan=False,indent=1)+'\n')
