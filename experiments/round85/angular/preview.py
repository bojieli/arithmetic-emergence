from analysis import *
import tempfile
f=next(Path('.').glob('tmp*/stream'),Path('joint.bin'))
if Path('joint.bin').exists():f=Path('joint.bin')
n=min(f.stat().st_size//(S*32),27)
with tempfile.TemporaryDirectory() as d:
 g=Path(d)/'stream';g.write_bytes(f.read_bytes()[:n*S*32]);H,G,Z=jets(g,n)
A=axis_check(H,G,Z)
print(n,A['pooled'],A['largest_G'])
for z in A['rows']:
 if z['a']*z['b']>0:print(z['q'],z['a'],z['b'],z['rms'],z['relative'],z['relative_odd'])
V=mean_sites(H)
for q in range(n//9):
 for j in (1,2,3):
    print('q,j',q,j,*[channel(sample(V,q,a,b),j,1) for a,b in product((1,2),repeat=2)])
