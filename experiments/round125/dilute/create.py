from pathlib import Path
s=Path('../dimension/solve.py').read_text()
s='from math import pi,erf\n'+s[s.index('from math'):s.index('if __name__')]
s=s[:s.index('def solve')]+'''def solve(N,p,h,lo=-10,hi=9):
 M=1.;R=6*sqrt(pi/2);mu=-4.5/R**2
 beta=N**(2*p-4)
'''+s[s.index(' n=round'):]
s=s.replace('v**4*h','v**3*h').replace('r[i]*r[i-1]/h','sqrt(r[i]*r[i-1])/h').replace('sqrt(2*M)*','2/pi**.25*sqrt(R)*').replace('8*(1-exp(-(v/R)**2))/v**2','erf(v/R)/v')
s=s.replace('2*r[i]**2 if','r[i] if').replace('3*v*y*y','p*beta*v*y**(p-1)').replace('v*(y**3-x*x)','v*(beta*y**p-x*x)').replace('ell*(ell+2)','ell*(ell+1)').replace('+r[-1]**2*b[-1]**2','+.5*r[-1]*b[-1]**2')
s=s.replace('V=.25*dot([y*y for y in b],[y*y for y in b])','V=beta/(p+1)*dot(b,[y**p for y in b])').replace('f=f,h=h','N=N,p=p,h=h').replace('flux=2*r[-1]**2*b[-1],balance=M-dot(b,[y*y for y in b])','flux=r[-1]*b[-1],sink=beta*sum(v*y**p for v,y in zip(w,b))').replace('K-H-2*V','2*K-H-3*V')
s=s.replace("max(map(abs,db))/max(b)","max(abs(x/y) for x,y in zip(db,b))")
Path('radial.py').write_text(s)
