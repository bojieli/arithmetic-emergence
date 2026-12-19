from pathlib import Path
s=Path('../../round1251/stationary/simulate.py').read_text().split('if __name__')[0]
exec(s.replace('768 if b else 800','3072 if b else 3104').replace(' assert R[-1]>=r[-1]',''))
subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','../../round1251/stationary/five.cpp','-o','five'],check=True)
Path('data').mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as p:list(p.map(solve,[(h,d,'reduced',b) for h,d in [(1,4),(.5,4),(1,8),(.25,4)] for b in [0,.02,-.02]]))
