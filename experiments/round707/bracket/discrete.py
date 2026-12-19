from pathlib import Path
s=Path('../../round641/native/pencil.py').read_text().split('\nif __name__')[0]
s=s.replace("data=np.load(sorted(glob.glob('../../round494/moving/rawm*.npz'))[family])","data=np.load(f'../../round677/crossover/core_{targets[family][0]}_1_500.npz')")
s=s.replace("label=['mixed','pure','weak'][family]","label=family")
s=s[:s.index(' g=np.random.default_rng(620)')]+'''
 intro=[(2,x-.00004*(dt/.05)**2) for x in targets[family][1:3]]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if False:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+1e-9').replace('x1=z0+1e-6','x1=z0+1e-8')
s=s[:s.index('  den=')]+'''
  i=np.searchsorted(r,280)
  F=np.zeros(len(jj))
  for delta,weight in [(1,4/3),(2,-1/12)]:
   F+=weight*np.sum(np.imag(xx[i-delta:i].conj()*xx[i:i+delta]),axis=(0,2))/h
  S=-dd.imag*np.sum(abs(xx[:i])**2,axis=(0,2))*h
  vec=xx[:,N+2]@orientation.conj().T
  m=np.argmax(abs(vec[0]))
  g=-(F[N]+F[N-1])/2/S.sum()
  ratio=S.sum()/(-dd[N+2].imag*np.sum(abs(vec[r<240,m])**2)*h)
  print('PRED',family,dt,m,w,z.imag,g,ratio,g*ratio,flush=True)
'''
exec(s)
targets={key:np.array(vals,float) for key,*vals in [x.split() for x in open('forecast.txt').read().splitlines()[1:]]}
orientation=np.fromfile('basis.bin',complex).reshape(10,25,5)[:3,:,0].conj()*5
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(tag,dt,1,500,0) for tag in 'abcd' for dt in [.025,.05]]))
