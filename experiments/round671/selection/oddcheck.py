from pathlib import Path
exec(Path('../../round666/window/poles.py').read_text().split('\nexec(s)')[0])
s=s.replace("f'core_","f'../../round666/window/core_").replace('odd=0;family','odd=1;family')
s=s.replace('1j*om+2e-7','1j*om+1e-10')
s=s[:s.index('  np.savez_compressed')]+'''
  print('odd',w,ratio,'zero flux',F[N],'rate',-F.sum()/(2*S.sum()),'m1',-F[N-1]/(2*S.sum()),flush=True)
'''
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(.4154,1,1200,4,r) for r in [2.74219356,2.73222011]]+[(.415,1,1000,4,r) for r in [2.76036932,2.7328167]]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
