from pathlib import Path
import numpy as np
from scipy.special import jacobi
s=Path('higher.cpp').read_text()
s=s.replace('void step9','constexpr int ell=ELL;\nvoid step9').replace('9/((i+.5)*(1-pow(ratio,9))','(2*ell+3)/((i+.5)*(1-pow(ratio,2*ell+3))').replace('pow(ratio,8)','pow(ratio,2*ell+2)')
s=s[:s.index(' // Rodrigues')]+''' if(!r || (t-r>=225&&t+r<=375 && ell>5))return 0.;
 const double x[]={NODES},w[]={WEIGHTS};
 double lo=max(-1.,(225-t)/r),hi=min(1.,(375-t)/r),s=0;
 for(int k=0;k<9;k++){
  double mu=.5*(hi+lo+x[k]*(hi-lo)),q=1-mu*mu,u=(t+r*mu-225)/150;
  s+=w[k]*q*q*q*(1-6*u+6*u*u)*(JACOBI);
 }
 return -(2*ell+1.)/(16*ell*(ell-1)*(ell-2))*.5*(hi-lo)*60./(150.*150*150)*s*pow(r,3-ell);
}
''' +s[s.index('int main(int'):]
s=s.replace('pow(r,6)*p3*p3/14.','pow(r,2*ell)*p3*p3/(4*ell+2)').replace('pow(r,6)*p3*m3[j]/7.','pow(r,2*ell)*p3*m3[j]/(2*ell+1)')
s=s.replace('J.step','J.step').replace('for(int k=0;k<N;k++){\n  auto p=x.f.data()+k*L,q=x.v.data()+k*L;\n  for(int i=0;i<L-2;i++){\n   double d=hi', 'for(int k=0;k<N;k++){\n  auto p=x.f.data()+k*L,q=x.v.data()+k*L;\n  for(int i=0;i<L-2;i++){\n   double d=hi')
x,w=np.polynomial.legendre.leggauss(9)
s=s.replace('NODES',','.join(map(str,x))).replace('WEIGHTS',','.join(map(str,w)))
for ell in [5,7,9]:
 j=jacobi(ell-3,3,3).c
 p='0.'
 for k,a in enumerate(j):p=f'({p}*mu+({a}))'
 Path(f'l{ell}.cpp').write_text(s.replace('ELL',str(ell)).replace('JACOBI',p))
 src=Path('high.py').read_text().replace('./higher',f'./l{ell}').replace('high/',f'l{ell}/').replace('mode(J)*r[:nr,None]**2','mode(J)*r[:nr,None]**'+str(ell-1))
 Path(f'l{ell}.py').write_text(src.replace(f'./l{ell}',f'./wave{ell}'))
