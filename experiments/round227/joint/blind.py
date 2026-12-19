import json,random
from formula import terms,ell
from pathlib import Path
bank=json.load(open('bank.json'))
def infer(x):
 a,b=x[:2]
 odd=(a-b)/2-4*ell
 err,m=min((abs(odd-terms(12,m,4)[0]),m)for m in range(1,13))
 gamma=(a+b)/2/terms(12,m,4)[1]
 u=[(y-z)/.08 for y,z in zip(x[2:122],x[122:])]
 d=sorted((max(abs(u[i]-v[i])for i in range(2,80)),case,v)for case,v in bank if m%case[0]==0)
 best,(r,w,f),v=d[0];gap=d[1][0]-best
 gate=err<1e-11 and -1e-8<=gamma<=.08000001 and best<1e-6 and gap>1e-6
 held=max(abs(v[i]-u[i]) for i in range(80,120))
 return [m,r,w,f,gamma,gate,err,best,gap,held]
if __name__=='__main__':
 records=[json.loads(l)for l in open('blind.jsonl')]
 rng=random.Random(31502)
 out=[(sig,[infer([v+sig*rng.gauss(0,1) for v in x])for x in records])for sig in [0,1e-13,1e-11,1e-9]]
 Path('pred.json').write_text(json.dumps(out))
