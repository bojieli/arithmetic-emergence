from model import integrate
import sys,numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round1000/time')
from evaluate import run
from contextlib import redirect_stdout
import io
from pathlib import Path
names={969:'walk',990:'offset',985:'finewalk',1014:'location',1021:'phase'}
offset={969:-1.431930,990:-1.221367,985:.468231,1014:.295083,1021:-1.221367}
pred={(int(k[0]),k[1][0]):float(k[-1])for line in open('forecast.txt') if (k:=line.split())[0]!='test'}
for n,name in names.items():
 for q in ('p' if n in (990,1021) else 'pml'):
    folder=f'../../round{n}/{name}'
    h='.02' if n in [1014,985] else '.04'
    f=lambda z:Path(folder)/f'{z}_{q}200_{h}_720_2.npy'
    P=pred[990 if n==1021 else n,'w' if q=='l' else q]
    if not all(f(s).is_file() for s in ['plus','minus','rest']):
        print(n,q,'pending, self, lab target ppm',P,P+offset[n]);continue
    with redirect_stdout(io.StringIO()):o,e=run(folder,q,h)
    a,b,r=[np.load(f(z))[:,1].mean(1) for z in ['plus','minus','rest']]
    # direct raw observed signal and a separate control removing phase using absolute overlap
    x,y,w=[np.loadtxt(str(f(z))[:-3]+'txt').reshape(721,2,3,10)[:,0,1,6] for z in ['plus','minus','rest']]
    F=CubicSpline(w,r)
    raw=integrate((a-b)*.5)-offset[n]
    corrected=integrate((a-b-F(x)+F(y))*.5)-offset[n]
    print(n,q,'self,raw,adjusted,overlap-free,projection-free',np.round([P,raw,corrected,*list(o[4:]-offset[n])],6))
