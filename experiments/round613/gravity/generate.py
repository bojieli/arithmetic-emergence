from pathlib import Path
import numpy as np
r=Path('../../round496/freefall')
s=(r/'evolve.cu').read_text()
d=np.loadtxt('D.txt')[0]
s=s[:s.index(' int a=k/5')]+''' auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=.5*(1+v)*('''+'+'.join(f'({d[j]:.17g})*fld((k+{j})%5)' for j in range(5))+''');
'''+s[s.index(' const double *q=x+c;'):]
s=s.replace('25L','5L').replace('*25*','*5*').replace(',25,',',5,').replace('/256,25','/256,5')
Path('evolve.cu').write_text(s)
s=(r/'score.py').read_text()
Path('observe.py').write_text('import numpy as np\nfrom scipy.interpolate import CubicSpline\nfrom scipy.signal import savgol_filter\nfrom scipy.integrate import cumulative_trapezoid\n'+s[s.index('def observe'):s.index('@lru_cache(None)')].replace('def observe(job,side,width):\n z,W=read(job)','def observe(job,side,width,z,W):'))
