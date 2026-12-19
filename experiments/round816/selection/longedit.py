from experiment import *
from collections import Counter
from scipy.optimize import brentq
print(Counter(c.word))
w=c.word
seen=set()
def visit(path,at,remaining,visited):
 if not remaining:
  if at!=(0,0) or c.seq(path)[1][-1]==0:return
  seen.add(min(path[i:]+path[:i] for i in range(25)))
  return
 if at in visited:return
 for letter in remaining:
  i,j,_=c.steps[letter]
  visit(path+letter,((at[0]+i)%5,(at[1]+j)%5),remaining-Counter(letter),visited|{at})
visit('',(0,0),Counter(w),set())
print('same letter Hamiltonian cycles',len(seen))
refs={h:solve(b,h)[0] for h in (.02,.04,.08)}
with open('tours.tsv','w') as f:
 print('word h Kdiff',file=f)
 for p in sorted(seen):
  a,n=table(p*5)
  for h in refs:print(p,h,solve(a,h)[0]-refs[h],file=f)
v=np.genfromtxt('tours.tsv',names=True,dtype=None,encoding=None)
for h in refs:
 z=v[v['h']==h]
 print(h,min(z['Kdiff']),max(z['Kdiff']),sum(z['Kdiff']<-1e-10),z[np.argmin(z['Kdiff'])])
w=next(s for i,p,q,s in edits(5) if i==21 and q=='xYYXy')
a,_=table(w)
print('crossover',brentq(lambda h:solve(a,h)[0]-solve(b,h)[0],.04,.08))
