from generate import *
from scipy.interpolate import PchipInterpolator
import csv
source=(prev/'score.py').read_text()
exec(source[source.index('def signal'):source.index('rows=[]')])
rows=[]
for key in cases():
 h,d,k,b=key
 if not b or not file(key).exists():continue
 a=np.load(file(key))['q'];ref=np.load(file((h,0,k,0)))['q']
 t=a['t'];T=t+b*delta(t,d);end=368+d
 assert T[-1]==896+256*b
 if d==96:
    original=np.genfromtxt(Path('../../round1251/stationary/data')/f'{h}_4_{k}_{b}.csv',delimiter=',',names=True)
    print('replication',key,max(max(abs(a[n][:len(original)]-original[n])) for n in ['ar','ai','br','bi','dar','dai','dbr','dbi','inner','non']))
 for method in ['positive','raw']:
    errors=[]
    for mode in 'ab':
        age=PchipInterpolator(signal(ref,mode,method),ref['t'],extrapolate=False)(signal(a,mode,method))
        assert np.isfinite(age).all()
        errors.append(age-T)
    errors.append(errors[1]-errors[0])
    for tag,l,r in [('post',end+16,end+304),('early',end+16,end+160),('late',end+160,end+304),('same',608,768),('tail',608,896),('all',0,end+304),('orig',0,768)]:
        i,j=2*l,2*r
        pk=np.zeros(3);count=0
        for s in range(i,j,96):
            dt=T[None,s:j+1]-T[s:min(j,s+96),None]
            ok=dt>=32-1e-10
            count+=ok.sum()
            if not np.any(ok):continue
            for q,e in enumerate(errors):
                dy=e[None,s:j+1]-e[s:min(j,s+96),None]
                pk[q]=max(pk[q],np.max(abs(dy[ok]*1e6/dt[ok])))
        u=slice(i,j+1)
        out=dict(h=h,d=d,k=k,b=b,method=method,tag=tag,l=l,r=r,n=count,peak=max(pk),first=pk[0],second=pk[1],pair=pk[2],launch=min(a['inner'][u]/a['non'][0]),current=min(a['inner'][u]/a['non'][u]),restLaunch=min(ref['inner'][u]/ref['non'][0]),restCurrent=min(ref['inner'][u]/ref['non'][u]))
        for label,idx in [('age',j),('return',end*2),('start',i)]:
            for q in range(2):out[label+str(q)]=errors[q][idx]
        out['offset']=max(abs(errors[q][j]) for q in range(2));out['ret']=min(out['launch'],out['current'])
        out['ok']=int(max(pk)<=500 and out['offset']<=.05 and out['ret']>=.50)
        rows.append(out)
assert len(rows)==1008,len(rows)
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
