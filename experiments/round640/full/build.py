from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round600/abelian')
from bands import graph
s=Path('../../round629/boundary/run.cu').read_text()
s=s.replace('125','625').replace('idx[625*5]','idx[625*7]').replace('wt[5]','wt[7]').replace('ids[625]','ids[4375]').replace('w[5]','w[7]').replace('4,625,stdin)!=625','4,4375,stdin)!=4375').replace('8,5,stdin)!=5','8,7,stdin)!=7').replace('k<5;k++','k<7;k++').replace('idx[c*5+k]','idx[c*7+k]').replace('ids[5*c+k]','ids[7*c+k]').replace('c==124','c==624')
s=s.replace('g*.625','g*.125').replace('z<5;z++','z<125;z++').replace('j<25;j++','j<5;j++').replace('5*j+z','125*j+z').replace('/25;','/5;')
Path('run.cu').write_text(s)
q=np.arange(625).reshape(125,5).T.ravel()
idx=np.column_stack((np.arange(625),np.argsort(q)[graph(5)[1].T[q]]))
w=np.array([.75]+[-.125]*6)
assert np.array_equal(idx[:125,1:5],graph(1)[1][:4].T)
assert np.all(idx[:,5:]%125==np.arange(625)[:,None]%125)
for f in ('mixed','pure','weak'):
 a=np.fromfile('../../round629/boundary/'+f+'_1e-05.bin',offset=625*4+5*8).reshape(2,125,801)
 r=np.arange(801)
 for eps in (0,1e-5,1e-7):
  seed=np.random.default_rng(640).normal(size=(2,5,125,1));seed-=seed.mean(1,keepdims=True)
  x=a[:,None]+eps*seed*np.array([1,.4])[:,None,None,None]*r*np.exp(-r*r/288)
  with open(f+'_'+str(eps)+'.bin','wb') as fp:
   idx.astype('i').tofile(fp);w.tofile(fp);x.tofile(fp)
