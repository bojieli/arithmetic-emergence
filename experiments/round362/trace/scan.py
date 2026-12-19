from pathlib import Path
s=Path('finite.py').read_text().split("if __name__")[0]
s=s.replace('len(times),2,5','len(times),5,5').replace('[(4,1),(24,6)]','[(4,1),(24,6),(1,1),(-1,1),(2,1)]')
exec(s)
from concurrent.futures import ProcessPoolExecutor
times=np.array([1.,2.,3.,4.])
def evaluate(f):
 out=get([0,*f],240,1)
 return out
if __name__=='__main__':
 fs=list(product(range(5),repeat=4))
 with ProcessPoolExecutor(10) as pool:
  data=np.array(list(pool.map(evaluate,fs,chunksize=4)))
 np.save('scan.npy',data)
