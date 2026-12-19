from pathlib import Path
import os
os.chdir('../../round641/native')
exec(Path('basis.py').read_text().split('\nexec(s)')[0])
s=s[:s.index(' intro=')]+'''
 intro=([(2,.02182),(2,.01208),(0,.407)] if odd else [(2,.02131),(2,.02182),(2,.01187),(2,.012045),(2,.15994),(0,.407),(1,.81374)])
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace("name=f'basis_", "name=f'../../round662/engineered/basis_").replace("1j*om+1e-5","1j*om+1e-7").replace('om>.1','om>.3')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,.05,1,360,o) for o in [0,1]]))
