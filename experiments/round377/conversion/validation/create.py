from pathlib import Path
s=Path('evolve.py').read_text()
s=s.replace('z1,exact])','z1,exact,q.mean()])').replace('np.array(data)[80:,1:].T','np.array(data)[80:,1:4].T')
s=s[:s.index(' cases=')]+''' cases=[(f,l,205,j,.00075,.05) for f in ['02134','03214'] for l in range(1,5) for j in [4,5,7]]
 with ProcessPoolExecutor(10) as pool:
  for row in pool.map(simulate,cases):print(*row,flush=True)
'''
Path('fresh.py').write_text(s)
s=Path('mean.py').read_text().replace(' if abs(g)<.001:continue','')
s=s[:s.index(' print(path.stem')]+''' rec=np.load(path)
 err=max(abs(rec[:,4]-B*(rec[:,0]/160)**2))/abs(B)
 factor=rms(truth-base)/rms(truth-out)
 print(path.stem,abs(g),rms(truth-base),rms(truth-out),factor,err,abs(g)>.001,err<.02 and (abs(g)<=.001 or factor>20))
'''
Path('predict.py').write_text(s)
