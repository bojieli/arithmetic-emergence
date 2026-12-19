import json,math,gzip,cmath,statistics
from pathlib import Path
d=math.tau/5
t=math.pi/15
levels=[abs(cmath.exp(1j*d*q)+cmath.exp(1j*t))for q in range(5)]
k=.20890894205034952;r=1+.04*(.2*math.log(84.79318771573914)-.8)
s=.025**2/(2*r)*.032*.1**2*k/25*(1-math.cos(2*d))*(1-2*k*(1-math.cos(d))/64/(12*(1+k)))
cal,base,F=json.loads(Path('cal.json').read_text())
print('levels',levels,'orbit',s,'point',base)
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.04 else 5
def score(p,q,m,jobs,raw):
 data=[]
 for job,y in zip(jobs,raw,strict=True):
  a,b,c,e=job[:4]
  orig=(a*b-c*e)%5
  target=(q*orig)%5 if m==15 else 5
  observed=complex(*y[2:])/(s if p>=0 else base)
  mag=abs(observed);label=decide(mag)
  exact=(cmath.exp(1j*d*q*a*b)if m&3==3 else 0)+(cmath.exp(1j*(d*q*c*e+t))if m&12==12 else 0)
  data.append([target,label,mag,abs(observed-exact),abs(complex(*y[:2])),orig])
 assert len(data)==625
 print(p,q,m,'right,blank,original',sum(r[0]==r[1]for r in data),sum(r[1]==5 for r in data),sum(r[1]==r[5]for r in data),'max ΔZ,initial',max(r[3]for r in data),max(r[4]for r in data))
 return [p,q,m,data]
out=[score(*json.loads(row))for row in gzip.open('data.gz')]
assert len(out)==19
Path('results.json').write_text(json.dumps(out))
