from score import *
raw=json.loads(Path('summary.json').read_text())
out={}
for key,c in raw.items():
 d,launch,flag=key.split('/')
 if flag!='True':continue
 d=int(d);step=5*d//8;eta=.968+.008*math.log(84.79318771573914)
 stats=[]
 for tag,v in c['rows'].items():
  rec=get(tag,d,launch)
  for j,q in enumerate(v):
   peak=max(abs(x)/(eta if (i*step)%4 in (1,2) else 1) for i,x in enumerate(rec[j+5:j+5*129:5],1))
   if q is None or peak<1.e-10:continue
   stats.append((q/peak,tag,j,peak))
 ref=r['ref']
 correct=next(x for x in stats if x[1]==ref and x[2]==0)
 wrong=min(x for x in stats if x[1]!=ref or x[2])
 bad=[v for v in stats if (v[1]!=ref or v[2]) and v[0]<=threshold]
 print(key,'target',round(correct[0],7),'nearest',wrong,'errors',len(bad))
 out[key]=dict(target=correct,nearest=wrong,bad=bad,minpeak=min(v[-1] for v in stats))
Path('blind.json').write_text(json.dumps(out,indent=1))
