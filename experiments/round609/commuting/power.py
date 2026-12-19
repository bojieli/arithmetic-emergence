from pathlib import Path
s=Path('launch4.py').read_text()
s=s.replace("exec(compile(Path('polelaunch.py').read_text()[pos:],'launch4','exec'))","")
exec(s)
t=Path('polelaunch.py').read_text()[pos:]
t=t[:t.index("  print(label")]+"""
  i=np.argmin(abs(r-100))
  grad=(8*(x[i+1]-x[i-1])-(x[i+2]-x[i-2]))/(12*h)
  power=8*np.pi*np.sum(np.imag(x[i].conj()*grad)*(-D.imag))
  lossref=18.046*2*z.real/power
  print(label,p,dt,e,'power100',power,'amp1pct',np.sqrt(.01*lossref)/abs(A[1][0]),'t1pct',np.log1p(.01*lossref/c**2)/2/z.real,'t10pct',np.log1p(.1*lossref/c**2)/2/z.real)
  yields[p,dt,e]=(power*c*c,z.real)
"""+t[t.index("''')"):]
yields={}
exec(t.replace("['mixed','weak']","['mixed']"))
from scipy.optimize import brentq
for dt in [.1,.05]:
 for e in [0,1e-7,1e-5]:
  def loss(t):return sum(v*np.expm1(2*z*t)/(2*z) for (p,d,a),(v,z) in yields.items() if d==dt and a==e)/18.046
  print('joint',dt,e,*[brentq(lambda x:loss(x)-u,0,10e6) for u in [.0001,.001,.01,.1]])
