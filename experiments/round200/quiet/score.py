from pathlib import Path
from statistics import median
from collections import defaultdict
from array import array
import cmath,math,json,gzip,hashlib
for l in Path('commit.sha256').read_text().splitlines():
 h,f=l.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
keys=list(map(json.loads,gzip.open('key.gz')))
inputs=list(map(json.loads,gzip.open('inputs.gz')))
archive=json.load(open('predictions.json'))
levels=[abs(cmath.exp(1j*i*math.tau/5)+cmath.exp(.181j))for i in range(5)]
def label(x):
 k=min(range(5),key=lambda j:abs(x-levels[j]))
 return k if abs(x-levels[k])<.09 else 5
def rms(v):return math.hypot(*v)/math.sqrt(len(v))
def num(v):return sum(v)
def ratio(a,b):return math.hypot(*a)/math.hypot(*b)
def cosine(a,b):return sum(x*y for x,y in zip(a,b))/(math.hypot(*a)*math.hypot(*b))
def quant(x):
 y=sorted(x);return [y[int((len(y)-1)*p)]for p in [.1,.5,.9]]
def fmt(x):return ' '.join('%.6g'%v for v in x)
def group(j):return j[6] if j[9] else 0
info=[(group(j),t,j[15],(j[2]*j[3]-j[4]*j[5])%5)for t,j,p in keys]
active=[i for i,(m,*_) in enumerate(info)if m==15]
raw=array('d',Path('output.bin').read_bytes());fore=array('d',Path('forecast.bin').read_bytes())
rr=defaultdict(dict);fcasts=defaultdict(dict);p=0
for k in range(0,len(raw),14):
 row=list(raw[k:k+14]);m,i,c=map(int,row[:3])
 rr[m,c][i]=row
 if c==0:
  fcasts[m][i]=list(fore[p:p+40]);p+=40
assert len(rr)==56 and len(fore)==p and all(len(v)==1150 for v in rr.values())
print('full scalar RMS',fmt(quant([rms(inputs[i][:265])for i in active])))
print('reproduction |Δs|,|Δradius|,label disagreements,delay disagreements',max(abs(rr[31,0][i][4]-archive[i][2])for i in active),max(abs(rr[31,0][i][5]-archive[i][5])for i in active),sum(label(rr[31,0][i][5])!=archive[i][0]for i in range(1150)),sum(rr[31,0][i][3]!=archive[i][1]for i in active))
out={}
for (mask,c),rows in rr.items():
 v=[rows[i]for i in active]
 starts=[];ranges=[];correct=[];wrong=[];joint=[];error=[];mager=[];forecast=[];fullforecast=[]
 for a in v:
  i=int(a[1]);_,t,s,k=info[i];y=label(a[5])
  starts.append(a[3]==t);ranges.append(abs(a[4]-s)<.005);correct.append(y==k);wrong.append(y!=5 and y!=k)
  joint.append(starts[-1] and ranges[-1] and correct[-1]);error.append(abs(a[4]-s));mager.append(abs(a[5]-levels[k]))
  if c==0:
   observed=inputs[i][265:];fc=fcasts[mask][i]
   def f(mask):
    selected=[j for j in range(40)if mask>>(j%5)&1]
    return math.hypot(*(fc[j]-observed[j]for j in selected))/math.hypot(*(observed[j]for j in selected))
   forecast.append(f(mask));fullforecast.append(f(31))
 ctrl=[sum(label(rows[i][5])!=5 for i,(m,*_) in enumerate(info)if m==cat)for cat in [14,13,11,7,0]]
 counts=[sum(x)for x in [starts,ranges,correct,wrong,joint]]+[sum(ctrl[:-1]),ctrl[-1]]
 h=dict(counts=counts,ctrl=ctrl,smed=median(error),rmed=median(mager))
 if c==0:
  d=rr[mask,1]
  g=[a for a in v if a[5]>0]
  sObs=[(d[a[1]][4]-a[4])/1e-11 for a in g];sPred=[a[8]for a in g]
  mObs=[(d[a[1]][5]-a[5])/1e-11 for a in g];mPred=[a[9]for a in g]
  h.update(forecasts=[sum(x<.01 for x in values)for values in [forecast,fullforecast]],med_fc=[median(forecast),median(fullforecast)],maxerr=[max(error),max(mager)],sScale=quant([.005/a[6] for a in g]),rScale=quant([.09/a[7] for a in g if a[7]]),contrast=median([a[7]/a[10]for a in g if a[10]]),jr=[ratio(sObs,sPred),cosine(sObs,sPred),ratio(mObs,mPred),cosine(mObs,mPred)],qrc=quant([a[11]for a in v]))
  print('Jac',mask,'scales',fmt(h['sScale']),fmt(h['rScale']),'contrast',h['contrast'],'check',fmt(h['jr']),'QR',fmt(h['qrc']),'forecasts',*h['forecasts'],'max errors',fmt(h['maxerr']))
 print(mask,c,*counts,fmt([median(error),median(mager)]))
 out[str(mask)+'-'+str(c)]=h
Path('results.json').write_text(json.dumps(out,separators=(',',':')))
