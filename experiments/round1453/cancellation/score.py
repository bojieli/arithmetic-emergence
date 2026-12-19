from jobs import schedule,multipliers
from pathlib import Path
import csv,math
def aggregate(rows,start,end):
 a=rows[start:end]
 initial=rows[start-1][3] if start else 0.
 final=a[-1][3]
 lo=min(x[4] for x in a);hi=max(x[5] for x in a)
 peak=max(x[0] for x in a)
 assert lo<=final<=hi and max(abs(lo),abs(hi))==peak
 G=math.fsum(x[1] for x in a);N=math.fsum(x[2] for x in a)
 H=max(abs(lo-initial),abs(hi-initial))
 assert abs(final-initial)<=H and H<=N*(1+1e-9) and N<=G*(1+1e-9)
 assert min(G,N,H)>0
 return dict(peak=peak,initial=initial,final=final,increment=final-initial,G=G,N=N,H=H,instant=N/G,temporal=H/N)
def compare(a,b):
 dif={k:math.log(b[k]/a[k]) for k in ('peak','G','N','H','instant','temporal')}
 assert abs(dif['H']-dif['G']-dif['instant']-dif['temporal'])<1e-10
 dif['passed']=dif['H']<0 and dif['instant']+dif['temporal']<min(0.,dif['G'])
 return dif
def save(name,data):
 if data:
  with open(name,'w') as f:
   w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
def main():
 expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
 files=sorted(Path('results').glob('*/*.out'))
 checks=[];seen=set();series={};copies=0
 for f in files:
  n,T,d,h,i=expected[f.name]
  assert f.name not in seen
  seen.add(f.name)
  ref,=Path('../../round1384/episodes/results').glob('*/'+f.name)
  rows=[[] for k in range(4)]
  for j,(line,old) in enumerate(zip(f.read_text().splitlines(),ref.read_text().splitlines(),strict=True)):
   x=list(map(float,line.split()))
   base=list(map(float,old.split()))
   assert x[:6]==base[:6]==[n,100*(j//4+1),d,1,i,j%4] and len(x)==12 and all(map(math.isfinite,x))
   rows[j%4].append(x[6:])
   checks.append(abs(x[6]/base[6]-1))
  for m,y in zip(multipliers[i],rows):
   assert len(y)==150
   if (d,h,m) in series:
    assert m==1 and series[d,h,m]==y
    copies+=len(y)
   series[d,h,m]=y
 assert max(checks,default=0)<1e-8
 print(len(files),'of 8 batches',len(checks),'checks',max(checks,default=0),copies,'duplicate rows')
 intervals=[];summary=[];pairs=[];lookup={}
 for (d,h,m),y in sorted(series.items()):
  for start,end in [(k,k+1) for k in range(150)]+[(0,48),(90,110),(115,135),(48,150)]:
   rec=dict(dt=d,h=h,m=m,start=100*start,end=100*end,**aggregate(y,start,end))
   if end==start+1:intervals.append(rec);continue
   summary.append(rec)
   lookup[d,h,m,start,end]=rec
   if m==1.01:
    dif=compare(lookup[d,h,1.005,start,end],rec)
    pairs.append(dict(dt=d,h=h,start=100*start,end=100*end,**dif))
    if start==90:print(d,h,dif)
 save('intervals.csv',intervals);save('windows.csv',summary);save('log_changes.csv',pairs)
 if len(files)==8:assert len(checks)==4800 and copies==600 and len(intervals)==4200 and len(pairs)==16
if __name__=='__main__':main()
