from data import *
from hashlib import sha256
def reference(d,h,tile):
    e=estimate('complex',h,*d[294][:2])
    if 'fail'in e:return None,dict(fail=e['fail'])
    x=e['x']
    ref=library_at(d,h,x)
    floor0=min(min(fractions(tile,h,t,x))for t in range(294,394))
    return ref,dict(x=x,v=e['v'],classified_moving=abs(e['v'])>=1e-7,valid=bool(ref),floor=floor0)
def external():
    a={}
    for d,L,name in [(4,60,'same_free'),(8,120,'fine_free'),(2,90,'coarse_free')]:
        c=setup(d,L,'rest',0.,0.)
        data=row_data(c,f'../local/d{d}L{L}restp0g0',True)
        a[name]=library_at(data,c['h'],0.)
    return a
def test_channel(h,d,cal,refweights,w,amp):
    if not cal:return dict(error='calibration')
    first=estimate('complex',h,*d[294][:2])
    if 'fail'in first:return dict(error=first['fail'])
    if abs(first['v'])<1e-7:return dict(error='stationary')
    out=diagnose([d[t]for t in range(294,394)],cal,h)
    p=out['estimate']
    if 'error'in out or abs(p['v'])<1e-7:
        out['error']=out.get('error','stationary');return out
    floor_m=min(min(fractions(w,h,t,p['x']+p['v']*(t-294)/10))for t in range(294,394))
    low=min(floor_m,refweights['floor'])
    return dict(x=p['x'],v=p['v'],age=out['start'],ratio=out['ratio'],relative=out['relative'],accepted=out['accepted'],
             floor=low,moving=floor_m,timing=out['timing'],joint=out['timing']and low>.5,usable=out['timing']and low>.5 and amp>=.1)
def phase_control(d,h,tile,ref,rs,a):
    seed=int.from_bytes(sha256(tile[294][0]).digest()[:8],'little')/2**64
    rot=exp(1j*tau*seed)
    rotated={t:({k:rot*x for k,x in u.items()},{k:rot*x for k,x in v.items()},None)for t,(u,v,_)in d.items()}
    phases=[float(e)for z in [complex(x,y)*rot for x,y in zip(tile[294][0][::2],tile[294][0][1::2])]for e in (z.real,z.imag)]
    assert selector(h,tile)[0]==selector(h,{294:(phases,None)})[0]
    b=test_channel(h,rotated,ref,rs,tile,1.)
    if 'error'in a or 'error'in b:return dict(base=a.get('error'),rotated=b.get('error'))
    return dict(error=max(abs(a[k]-b[k])for k in ('ratio','x','v','age','relative')),changes=a['accepted']!=b['accepted'])
def analyze(smoke):
    jobs0=cases(smoke)
    output=dict(records={},stationary={},checks={})
    other=external()
    for n,c in jobs0.items():
        if not Path(n+'.bin').exists():continue
        h=c['h'];tiles=decode_file(n+'.bin',h)
        output['checks'][n]=origin_weights(c,n,tiles)
        if not c['velocity']:
            refs={}
            for pose,tile in zip(poses,tiles):
                s,amp=selector(h,tile)
                details=output['stationary'][pose]=dict(selected=s,amplitude=amp,channels={})
                for j in range(8):
                    ref,quality=reference(isolate(h,tile,j,True),h,tile)
                    refs[pose,j]=(ref,quality)
                    details['channels'][j]=quality
            center,rs=refs['origin',0]
            assert center
            continue
        records=output['records'][n]={}
        for label,loc,tile in zip(poses,offsets,tiles):
            s,amplitudes=selector(h,tile)
            idx=dict(site=7,XY=0,YX=6,raw=5,blind=s,privileged=loc[1]%5)
            fields=records[label]=dict(selected=s,target=loc[1]%5,amplitude=amplitudes,idx=idx,scores={})
            scored={}
            for key,j in idx.items():
                if j not in scored:
                    data=isolate(h,tile,j,False)
                    a=scored[j]={}
                    ref,rq=refs[label,j]
                    a['center']=test_channel(h,data,center,rs,tile,amplitudes[j])
                    a['matched']=test_channel(h,data,ref,rq,tile,amplitudes[j])
                    if j==s:
                        for refname,cal in other.items():
                            a[refname]=test_channel(h,data,cal,rs,tile,amplitudes[j])
                        fields['gain']=phase_control(data,h,tile,center,rs,a['center'])
                fields['scores'][key]=scored[j]
            r0=fields['scores']['blind']['center']
            print(n,label,s,loc[1]%5,round(amplitudes[0],5),round(r0.get('ratio',-1),5),r0.get('accepted',r0.get('error')),r0.get('usable'))
        del tiles
    return output
if __name__=='__main__':
    smoke='smoke'in sys.argv
    q=analyze(smoke)
    Path('smoke.json'if smoke else 'results.json').write_text(json.dumps(q,indent=1,allow_nan=False)+'\n')
