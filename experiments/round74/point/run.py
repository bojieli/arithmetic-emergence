import cmath,json,math,sys
from array import array
from pathlib import Path
from statistics import mean
def load(s):
 data=array('d')
 with open(str(s)+'.bin','rb') as f:
  data.fromfile(f,36*256*61*3)
  assert not f.read()
 if sys.byteorder!='little':data.byteswap()
 return data
P=load(1);M=load(-1)
ref=[x['y'] for x in json.loads(Path('../../round72/retarded/results.json').read_text())[1]['samples'] if x['j']==1]
assert len(ref)==61
rows=[]
for a in range(-1,5):
 for b in range(-1,5):
  j=((a+1)*6+b+1)*256*61*3
  stats=[]
  for data in [P,M]:
   correct=[];abstain=[];amplitude=[]
   for t in range(2,256):
    z=sum(complex(data[i],data[i+1])**2 for i in range(j+t*183,j+(t+1)*183,3))/61
    pred=3*round(cmath.phase(z)*5/math.tau)%5 if abs(z)>1e-24 else None
    if pred is None:abstain.append(t-1)
    correct.append(a>=0 and b>=0 and pred==a*b%5)
    amplitude.append(math.sqrt(abs(z)))
   stats.append(dict(hits=sum(correct),at20=correct[19],late=sum(correct[-40:]),abstain=abstain,peak=max(amplitude),minimum=min(amplitude)))
  ratios=[mean((P[i]-M[i])/2 for i in range(j+216*183+l*3+2,j+256*183,183))*4*math.pi*1.01*(l+30)*.2 for l in range(61)]
  rms=math.sqrt(mean((v-1)**2 for v in ratios))
  maximum=max(abs(v-1) for v in ratios)
  rows.append(dict(a=a,b=b,readings=stats,ratios=ratios,rms=rms,maximum=maximum,vsref=max(abs(x-y) for x,y in zip(ref,ratios))))
cases=[r for r in rows if min(r['a'],r['b'])>=0]
for sign in range(2):
 s=[r['readings'][sign] for r in cases];controls=[r['readings'][sign] for r in rows if r not in cases]
 print(sign,'pass20, all, late, abstain, controls above threshold',sum(x['at20'] for x in s),sum(x['hits'] for x in s),sum(x['late'] for x in s),sum(len(x['abstain']) for x in s),sum(254-len(x['abstain']) for x in controls))
print('ref',rows[0]['vsref'],'worst',max(r['rms'] for r in cases),max(r['maximum'] for r in cases),max(r['vsref'] for r in cases))
print('joint',sum(r['rms']<.01 and r['maximum']<.02 and all(x['at20'] for x in r['readings']) for r in cases))
Path('results.json').write_text(json.dumps(rows,indent=1))
