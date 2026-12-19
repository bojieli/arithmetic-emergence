from pathlib import Path
exec(Path('score.py').read_text().split('for law,e in')[0])
def forecast(q,e,r):
 tag={'l':'weak','m':'mixed','p':'pure'}[q]
 lines=Path('../../round951/reunion/forecast.txt').read_text().splitlines()
 row,=[x for x in lines if x.startswith(f'{tag} 0.5 0.0625 {r} {e} ')]
 return np.array(row.split()[-11:-6],float)
for law,e in [('low',.004),('high',.008)]:
 p=predict(e,1)
 for j,r in [(1,36),(0,28),(2,42)]:
  for q in 'lmp':
   try:y=np.r_[measure(law,q,j),measure(law,q,3)]
   except FileNotFoundError:continue
   z=forecast(q,e,r)
   print(law,r,q,'observed x450 x960 slope age fixed',y,'residual vs R951',y-z,'fraction x450, age',y[0]/p[0],y[3]/p[-1])
