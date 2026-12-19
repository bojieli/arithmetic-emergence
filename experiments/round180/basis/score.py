import math,cmath,json,gzip,statistics as st
from pathlib import Path
def load(p):return [json.loads(l)for l in gzip.open(p+'/data.gz')]
x=load('.');y=load('../../round179/analog')
assert len(x)==len(y)==25
out=[]
for b,a in zip(x,y):
 assert b[:-1]==a[:-1] and b[-1][-1]==a[-1][-1]
 def obs(r):return [complex(*r[i:i+2])for i in [18,20,22,24]]
 basis=[obs(r[39])for v,r in b[-1][:5]]
 for ch in range(2):
  def h(x):return x[ch]*x[2]*x[3].conjugate()/abs(x[2]*x[3])
  rows=[]
  for v,r in a[-1][:4]+b[-1][5:7]:
   weights=[(1+2*math.cos(v-j*math.tau/5)+2*math.cos(2*v-2*j*math.tau/5))/5 for j in range(5)]
   pred=[sum(w*t for w,t in zip(weights,z))for z in zip(*basis)]
   actual=obs(r[39])
   rows.append([v,cmath.phase(h(actual)/h(pred)),abs(pred[ch]/actual[ch]-1),abs(h(actual)),abs(h(pred))])
  out.append([a[0],a[1],ch,rows,math.remainder(rows[2][1]-rows[3][1],math.tau),[abs(h(t))for t in basis]])
for ch in range(2):
 s=[r for r in out if r[2]==ch]
 def stats(v):return [st.median(v),max(v),sum(t>.05 for t in v)]
 print('channel',ch,'median, max, >.05','dither',stats([abs(r[4]) for r in s]))
 for name,idx in [('archive',range(4)),('new',range(4,6))]:
  print(name,'angle, relative complex error',*[stats([abs(r[3][i][j])for i in idx for r in s]) for j in [1,2]])
 print('max/min gain',stats([max(r[5])/min(r[5])for r in s]))
Path('results.json').write_text(json.dumps(out))
