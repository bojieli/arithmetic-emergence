from pathlib import Path
import math,json,gzip,statistics as st
from collections import defaultdict
def audit(pr,key,inp):
 delay,j,peak=key
 lab,t,s,res,pows,mag,y=pr
 a,b,c,d,m=j[2:7]
 want=(a*b-c*d)%5 if m==15 and j[9]else 5
 z=inp[265:]
 rel=math.dist(z,y)/max(math.hypot(*z),1e-20)
 return [lab==want,lab==5,delay==t,abs(s-j[15]),rel,max(abs(x-l*l)for x,l in zip(pows,j[-4:])),want,lab,delay,t,j[15],s]
if __name__=='__main__':
 out=defaultdict(list)
 for pred,key,inp in zip(json.loads(Path('predictions.json').read_text()),map(json.loads,gzip.open('key.gz')),map(json.loads,gzip.open('inputs.gz')),strict=True):
  out[key[1][6]if key[1][9]else 0].append(audit(pred,key,inp))
 for m,X in sorted(out.items()):
  print(m,len(X),'right,blank,clock,distance,forecast,all',*[sum(x[j]for x in X) for j in range(3)],sum(x[3]<.005 for x in X),sum(x[4]<.01 for x in X),sum(x[0]and x[2]and x[3]<.005 and x[4]<.01 for x in X))
  print('median,max for distance, wave error, power',*[(st.median(x[j]for x in X),max(x[j]for x in X))for j in (3,4,5)])
 Path('results.json').write_text(json.dumps(out))
