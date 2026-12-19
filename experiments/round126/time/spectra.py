from base import *
def calc(d,A,law,gamma):
 phi=A*{'normalized':1,'root':D(d).sqrt(),'fixed':d}[law]
 lam=K*band(-1)[0]/(d*d)
 rates=[omega(d,lam,r,phi,b,gamma,power=5)for r,b in [(2,0),(-1,0),(-1,1)]]
 vac=omega(d,lam,2,D(0),0,gamma)
 gap=5*H*avg(lambda g:g**6)*phi**4/(d*d)
 q,n,s=rates
 return dict(d=d,A=float(A),law=law,gamma=float(gamma),physical=float(phi/d),phi=float(phi),vac=float(vac),charge=float(q),edge=float(n),sextic=float(s),shift=float((s-n)/vac),split=float((s-q)/vac),filter_only=float((n-q)/vac),gap2=float(s*s-n*n),leading=float(gap))
if __name__=='__main__':
 rows=[calc(2**j,sign*D(a),law,gamma)for j in range(13)for a in ('.001','.01','.03','.1')for sign in (-1,1)for law in ['normalized','root','fixed'] if law!='fixed' or D(a)<=D('.01') for gamma in (D('.001'),D('0'))]
 Path('spectra.json').write_text(json.dumps(rows,indent=1))
 for r in rows:
  if r['gamma']and r['A']==.01 and r['d']in[1,128,4096]:print(r)
