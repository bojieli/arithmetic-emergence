from theory import *
from pathlib import Path
from collections import defaultdict
import sys
pack=lambda z:[z.real,z.imag]
def unpack(a):return complex(*a)
names=['mean','q','otherlow','lower','upper','otherhigh','potential']
def score(v,w,d,row,P,scale,ref):
    ch={name:(x-y)/scale for x,y,name in zip(v,w,names)}
    ch['high']=ch['lower']+ch['upper']+ch['otherhigh']
    ch['free']=ch['high']+ch['mean']+ch['q']+ch['otherlow']
    ch['total']=ch['free']+ch['potential']
    obs=project(complex(*v[7:9]),complex(*v[9:11]))
    exp=pred(d,row,P)
    e=energy(exp)
    z=energy([x-y for x,y in zip(exp,obs)])
    return dict(**ch,P=P,peak=v[11],pred=e/scale,err=math.sqrt(z/ref),
                obs_complex=list(map(pack,obs)),pred_complex=list(map(pack,exp)),
                fft_error=abs(energy(obs)-v[1])/ref,initial_error=abs(sum(w[:6])/scale-1))
def grouped(z):
    return {k:st.mean(a[k] for a in z) for k in z[0] if k not in ('obs_complex','pred_complex','P','row','batch')}
def evaluate():
    mat=json.load(open('plan.json'));data=defaultdict(dict)
    for k in range(10):
        file=Path(f'raw{k}.txt')
        if not file.exists() and '--partial' in sys.argv:continue
        for line in file.read_text().splitlines():
            col=line.split();assert len(col)==15
            idx,r,P=map(int,col[:3]);a=list(map(float,col[3:]))
            assert 0<=r<12 and k*4<=idx<k*4+4 and P not in data[idx,r]
            assert all(map(math.isfinite,a))
            data[idx,r][P]=a
    out=defaultdict(list)
    ref=energy(pred(mat[0],mat[0]['rows'][0],32768))
    for idx,d in enumerate(mat):
        if (idx,0) not in data and '--partial' in sys.argv:continue
        for j,row in enumerate(d['rows']):
            v=data[idx,j];scale=initial(row)
            assert set(v)==set([0]+[1<<i for i in range(16)]+[1024*i for i in range(1,33)])
            for P in sorted(v):
                point=score(v[P],v[0],d,row,P,scale,ref)
                out[d['case']].append(dict(**point,batch=d['batch'],row=j))
    summary={}
    floor=max([abs(a['q']) for a in out.get(4,[])]+[0.])
    for i,z in out.items():
        end=[a for a in z if a['P']==32768];a,b=[grouped([x for x in end if x['row']==j]) for j in (0,1)]
        random=[x for x in end if x['row']>1]
        c=grouped(random)
        contrast={k:a[k]-c[k] for k in a}
        ranges=[]
        for j in sorted({x['batch'] for x in end}):
            y=[x for x in end if x['batch']==j]
            val=next(x['q'] for x in y if x['row']==0)
            ranges.append(1+sum(x['q']>=val for x in y if x['row']>1))
        # For the sharp rank null the first launch's rank is discrete uniform on 1,...,11 per batch.
        probs={0:1.}
        for _ in ranges:
            u=defaultdict(float)
            for r,v in probs.items():
                for j in range(1,12):u[r+j]+=v/11
            probs=u
        p_rank=sum(v for r,v in probs.items() if r<=sum(ranges))
        diag=[]
        for x in (a,c,contrast):
            diag.append(dict(direct=abs(1+x['high']/x['q']),closed=abs(x['total']/x['q'])) if x['q'] else None)
        u=summary[i]=dict(a=a,b=b,c=c,contrast=contrast,budgets=diag,ranks=ranges,rank_p=p_rank,random_n=len(random),
                          resolved=a['q']>20*floor,ratio=a['q']/c['q'] if c['q'] else None,
                          max_err=max(x['err'] for x in z),max_fft_error=max(x['fft_error'] for x in z),
                          max_initial_error=max(x['initial_error'] for x in z),max_field=max(x['peak'] for x in z))
        print(i, 'aligned vs random',a['q'],c['q'],'ratio',u['ratio'],'predicted',a['pred'],c['pred'],'err',u['max_err'],'rank p',p_rank)
        print('mean high U total',*[a[k] for k in ('mean','high','potential','total')],'budgets',diag)
    if '--partial' not in sys.argv:
        assert len(data)==480
        json.dump(dict(summary=summary,floor=floor),open('results.json','w'),indent=2,allow_nan=False)
        with open('curves.jsonl','w') as file:
            for i,z in out.items():
                for x in z:print(json.dumps(dict(case=i,**x),allow_nan=False),file=file)
if __name__=='__main__':evaluate()
