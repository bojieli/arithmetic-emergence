from pathlib import Path
src=Path('../../round1254/echo')
s=(src/'run.py').read_text().split('if __name__')[0]
s=s.replace("f'data/{h}","f'data/{mode}_{h}").replace("base/'profile.txt'","mode+'_profile.txt'").replace("base/'params.txt'","mode+'_params.txt'")
exec(s)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 text=Path('../../round1251/stationary/five.cpp').read_text()
 assert text.count('.3594356706798569')==1
 Path('five.cpp').write_text(text.replace('.3594356706798569','.6724985119639574'))
 subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','five.cpp','-o','five'],check=True)
 for mode in ['norm','source']:
  with ThreadPoolExecutor(4) as pool:list(pool.map(solve,jobs()))
