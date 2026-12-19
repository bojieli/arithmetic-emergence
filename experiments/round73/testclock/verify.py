from run import *
def main():
 verify()
 data=json.loads(Path('results.json').read_text())
 assert len(data)==4 and all(len(p['records'])==6 for p in data)
 worst=0;relative=0
 for p in data:
  n=p['n'];k=tau/n
  assert max(s['residual'] for s in p['background'])<2e-9
  for s in p['background']:
   if s['phi']:relative=max(relative,abs(s['actual']/s['phi']-1))
  for r in p['records']:
   q=(r['mode']+1)*pi/10
   l=lam(q)
   assert r['symmetry']<1e-9 and min(r[z]['min_ratio'] for z in ['plus','minus','smooth'])>.5
   assert max(r[z]['step'] for z in ['plus','minus','smooth'])<pi/2
   # Separate time-domain derivative of the two generated modes.
   g0,g1=solve(lam(k)-fp(A),lam(k)-fp(B),lam(k),lam(k))
   x,v=1,previous(l);u=w=t=z=0.
   for j in range(4096):
    m=(U+[-s for s in U])[j%8];g=[g0,g1,g1,g0][j%4]
    force=.1*g*x/m
    u,w=(2+.04*(fp(m)-C+lam(q+k)))*u-w+.04*force,u
    t,z=(2+.04*(fp(m)-C+lam(q-k)))*t-z+.04*force,t
    x,v=(2+.04*(fp(m)-l))*x-v,x
    if (j+1)%4==0:assert abs(((u+t)/x).imag)<r['bound']+1e-12
    if j+1 in endpoints:worst=max(worst,abs(((u+t)/x).imag-r['analytic'][endpoints.index(j+1)]))
 assert worst<1e-11
 assert max(q['worst'] for q in json.loads(Path('gpu.json').read_text()))<1e-8
 per=json.loads(Path('periodic.json').read_text());assert per['max_difference']<1e-8
 poles=json.loads(Path('eigen.json').read_text())
 assert all(r['residual']<1.e-10 for r in poles)
 assert max(abs(q['ratio']-1) for q in json.loads(Path('gap.json').read_text())['direct'])<1e-4
 print('analytic vs time recurrence first-order phase',worst,'max relative potential discrepancy',relative)
if __name__=='__main__':main()
