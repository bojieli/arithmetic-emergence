from dual_certificate import *
def prove(q,r):
 w=[B.from_q(F(str(x))) for x in r['weights']]
 p=len(w)
 assert len(q)==p+1
 errors=[]
 for j,g in enumerate(q[-1]):
  c=g-sum(w[i]*q[i][j] for i in range(p))
  errors.append(c.upper())
 noise=F(isqrt(8*sum(x.upper()**2 for x in w)//5)+1,R*10**8)
 bias=F(max(errors)*6,1000*R)
 def ceil13(x):return 1+(x*10**13).numerator//(x*10**13).denominator
 return dict(noise=ceil13(noise),bias=ceil13(bias),combined=ceil13(noise+bias))
data=json.loads(Path('opt.json').read_text())
out={}
for d in (1,2,3):
 out[d]=prove(matrix(d),data[str(d)])
 print(d,out[d],flush=True)
Path('certificate.json').write_text(json.dumps(out,indent=1))
