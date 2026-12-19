"""Use only observed scalar outputs. Compare on common ticks and unwrapped centers."""
from metrics import *
from gpu import jobs
import hashlib,sys
r110='../../round110/clockmatter/'
r113='../../round113/filtered/'
r90='../../round90/persistence/'
def archive(prefix,case,filename,cfg):
    test=json.loads(Path(prefix+case[0]).read_text())[case[1]]
    for k in ['r','q','cell','speed','previous','amp','m','n','width']:assert test[k]==cfg[k]
    v=[]
    for line in Path(prefix+filename).read_text().splitlines():
        z=list(map(float,line.split()))
        v.append(z[:2]+z[3:6]+z[16:26])
    r=v[0]
    out={}
    x=r[2]
    for z in v:
        j=int(z[1])
        x+=remainder(z[2]-x,.2*cfg['n'])
        out[j]=dict(t=.2*j,x=x,core=z[14]/r[13],total=z[13]/r[13],
             amp=hypot(z[3],z[4])/hypot(r[3],r[4]),radial=sqrt((z[7]/z[5])/(r[7]/r[5])),
             axial=sqrt((z[10]/z[5])/(r[10]/r[5])),resultant=z[11]/z[5],contrast=z[5]/r[5])
    return out
def old_control(c):
    if c['m']==540:return archive(r90,('cases.json',7),'packet7.txt',c)
    return archive('../../round96/core/',('reference.json',0),'reference0.txt',c)
def difference(a,b,j):
    va,vb=a[j],b[j]
    k=j*3//4
    speed=lambda d:(d[j]['x']-d[k]['x'])/(.2*(j-k))
    x={z:va[z]-vb[z] for z in ('core','amp','x','total')}
    x.update(widthR=va['radial']/vb['radial']-1,widthZ=va['axial']/vb['axial']-1,
             velocity=speed(a),control_velocity=speed(b),relative_velocity=speed(a)/speed(b)-1)
    x['comparable']=max(abs(x['core']),abs(x['amp']))<.10 and max(abs(x['widthR']),abs(x['widthZ']))<.15
    return x
def max_shape(a,b):
    ticks=a.keys() & b.keys()
    return dict(samples=len(ticks),maximum=max(abs(a[j][k]-b[j][k]) for j in ticks
                   for k in ('x','amp','core','radial','axial','total','contrast','resultant')))
def audit_record(a,r):
    c=r['configuration']
    r['snapshots']={j:a[j] for j in (0,1,8,16,32,64,128,400,800,1200,1600,1808,3616,5424,7232) if j in a}
    r['smallest_weighted']=min(v['weighted'] for v in a.values())
    r['largest_weighted']=max(v['weighted'] for v in a.values())
    r['impulse']=impulse(a,c)
    if c['gamma']:
        r['suppression128']=r['impulse'][128]['direct']/r['impulse'][128]['unsaturated'] if 128 in a else None
    r['first_integral']=r['firstSource']*c['m']**2*c['n']
    r['source_fraction']=r['firstSource']/r['first_M']
    return r
def evaluate(mode,phases,short=False):
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    results={};control={};data={}
    for j in phases:
        for name,c in jobs(j).items():
            if c['m']>=500 and not c['gamma']:continue
            if short and not (Path(name+'.txt').exists() or Path(name+'.part').exists()):continue
            a,r=analysis(name,18,short)
            assert c==r['configuration']
            data[name]=a
            results[name]=audit_record(a,r)
    for name,r in results.items():
        a=data[name];c=r['configuration'];m=c['m'];last=r['last_tick']
        if mode=='bond':
            site=r113+'s'+name[1:]
            v,t=analysis(site,18,short)
            assert t['configuration']==c
            r['initial_vs_site']=r['firstSource']/t['firstSource']-1
            if 1600 in a and 1600 in v:r['site1600']=difference(a,v,1600)
            if 7232 in a and 7232 in v:r['site7232']=difference(a,v,7232)
            if not c['gamma']:r['zero_reproduction']=max_shape(a,v)
        if not c['gamma']:continue
        if m>=500:
            if m not in control:
                control[m]=old_control(c)
            z=control[m]
        else:
            key=name.rsplit('_',1)[0]+'_0'
            if short and key not in data:continue
            z=data[key]
        if 1600 in a and 1600 in z:r['zero1600']=difference(a,z,1600)
        if m==500 and 7232 in a:
            t=difference(a,z,7232)
            r['zero7232']=t
            r['full_tests']=checks(r,dict(tail=dict(velocity=t['control_velocity'])))
            r['passed']=all(r['full_tests'].values())
        if m==540:
            key=name.replace('540','500')
            if key in data and 1600 in data[key] and 1600 in a:r['size1600']=difference(a,data[key],1600)
    overlaps={}
    for m,z in control.items():
        k='long_zero' if m==500 and Path(r110+'long_zero.txt').exists() else 'baseline' if m==500 else 'larger_zero'
        a,_=analysis(r110+k)
        overlaps[k]=max_shape(a,z)
    return dict(model=mode,trials=results,archived_zero_checks=overlaps)
def main(mode,phases):
    q=evaluate(mode,phases)
    print('overlaps',q['archived_zero_checks'])
    for k,r in q['trials'].items():
        print(k,r['last_tick'],*(round(r['last'][w],6) for w in ('core','amp','radial','axial','mean')),r.get('tail',{}).get('velocity'),r.get('passed'))
    Path('results.json').write_text(json.dumps(q,allow_nan=False,indent=1)+'\n')
