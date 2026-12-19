from pathlib import Path
import cmath,math,json
def decode(z):return round(5*cmath.phase(z)/(2*math.pi))*3%5
phase=[cmath.exp(4j*math.pi*j/5) for j in range(5)]
q={}
for n,l in enumerate(Path('../../round60/instant/samples.txt').read_text().splitlines()):
 v=l.split();_,blank,a,b,t=map(int,v[:5])
 z=sum(complex(float(v[j+1]),float(v[j+2]))**2 for j in range(17,len(v),3))
 assert abs(z)>1e-24
 q[n//450,blank,t,a,b]=z
assert len(q)==900
scores=[]
for i in range(2):
 for k in range(2):
  nominal=known=unknown=ref=wrong=independent=0
  for key,z in q.items():
   v,h,t,a,b=key
   if (v,h)!=(i,k):continue
   target=a*b%5
   cal=q[v,h,t,0,0]
   nominal+=1;known+=decode(z)==target
   for j,w in enumerate(phase):
    unknown+=decode(z*w)==target
    ref+=decode((z*w)/(cal*w))==target
    wrong+=decode((z*w)/(cal*phase[(j+1)%5]))==target
    independent+=sum(decode((z*w)/(cal*e))==target for e in phase)
  assert nominal==225 and unknown==nominal and independent==5*nominal
  scores.append(dict(v=[.35,.27][i],blank=k,nominal=nominal,known=known,uncalibrated=unknown,reference=ref,wrong=wrong,independent=independent))
print(scores)
Path('validation.json').write_text(json.dumps(scores,indent=1))
