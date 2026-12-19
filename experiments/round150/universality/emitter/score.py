from launch import *
from statistics import fmean,correlation
from math import sqrt
def compare(key):
 n,d,g,T,a,b=params(key)
 lines=Path('../motion/'+key+'.log').read_text().splitlines()
 v=[float(l.split()[2]) for l in lines if l.startswith('strength ')]
 assert len(v)==5*d*T
 scale=.008/d/(sum(w*w for w in e)*strength(d,a,g))
 observations=[scale*sum(q*w for q,w in zip(v[i:i+4],e)) for i in range(0,len(v),4)]
 pred=json.loads(Path('targets.json').read_text())[str(d)]
 rows={}
 for model,values in pred.items():
  u=values[:len(observations)]
  rows[model]=dict(measured=fmean(observations),predicted=fmean(u),error=fmean(u)/fmean(observations)-1,rms=sqrt(fmean((x-y)**2 for x,y in zip(observations,u))),correlation=correlation(observations,u),change=max(abs(q-r) for q,r in zip(pred['taper'],u)))
 print(key,rows['taper'])
 return dict(rows=rows,observed=observations)
if __name__=='__main__':
 out={key:compare(key) for key in sys.argv[1:] or ('main','weak','fine','fineweak')}
 Path('summary.json').write_text(json.dumps(out,indent=1))
