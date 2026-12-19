from score import *
rows=list(csv.DictReader(open('score.csv')))
bounds=list(csv.DictReader(open('bound.csv')))
cases=[case for case in profiles if any(r['case']==case for r in rows)]
def r(case,name,k,sign='odd',j='late'):
 return float(next(a for a in rows if a['case']==case and a['receiver']==name and a['sign']==sign and a['quantity']==k and a['radius']=='36')[j])
def v(case,name,k,sign):
 return np.array([float(a[k]) for a in bounds if a['case']==case and a['sign']==sign and a['receiver']==name and a['aperture'] in ['28','36','42']])
print('''# R880 replayed comparison

All intervals include both endpoints. Signs follow the original launch direction of R850, so "+" starts with a negative field excursion. Ages and displacements below are in micro-units. Rates are ppm for age, and micro-units per lab time for motion. Omitted cases lack at least one pair of local reference or receiver files.

## R36 means at 540–720

| Input | Receiver | Odd x | Even x | Odd age | Even age | Odd age slope | Even age slope |
|---|---|---:|---:|---:|---:|---:|---:|''')
for case in cases:
 for q in ['point','W','M','M-W']:
  y='W' if q=='point' else q
  prefix='pred_' if q=='point' else ''
  d=[r(case,y,prefix+k,s,j) for j,k in [('late','x'),('late','age'),('slope540','age')] for s in ['odd','even']]
  print('|',case,'|',q,'|',' | '.join(f'{a*1e6:.3f}' for a in d),'|')
print('''
## Terminal values at 720

| Input | Receiver | Original x | Reverse x | Original age | Reverse age | Peak original abs(x) | Peak reverse abs(x) |
|---|---|---:|---:|---:|---:|---:|---:|''')
for case in cases:
 for q in ['point','W','M']:
  y='W' if q=='point' else q
  prefix='pred_' if q=='point' else ''
  d=[r(case,y,prefix+k,s,j) for j,k in [('final','x'),('final','age'),('peak','x')] for s in ['plus','minus']]
  print('|',case,'|',q,'|',' | '.join(f'{a*1e6:.3f}' for a in d),'|')
print('''
## Excess above upper bound at 540–720

Minima cover all three apertures and lab times. Means below use R36. Fixed-site checks and each aperture are separately recorded in bound.csv.

| Input | Receiver | Sign | Minimum | Mean | Fewest positive samples of 181 across apertures |
|---|---|---|---:|---:|---:|''')
for case in cases:
 for q in ['W','M']:
  for s in ['plus','minus','even']:
   print(f"| {case} | {q} | {s} | {min(v(case,q,'minimum',s)):.3f} | {v(case,q,'mean',s)[1]:.3f} | {int(min(v(case,q,'npositive',s)))} |")
