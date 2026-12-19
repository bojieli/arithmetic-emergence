"""Scalar Schur complement with a positive definite 24-dimensional complement."""
from decimal import Decimal as D,getcontext
import json,math
from pathlib import Path
getcontext().prec=77
k0=D('.20890894205034952')
def atan(x):
 t=x;s=0
 for j in range(90):
  s+=t/(2*j+1)
  t*= -x*x
 return s
pi=16*atan(D(1)/5)-4*atan(D(1)/239)
def cosine(x):
 t=D(1);s=0
 for j in range(75):
  s+=t
  t*= -x*x/((2*j+1)*(2*j+2))
 return s
cos=[cosine(2*pi*min(j,25-j)/25) for j in range(25)]
d=2-2*cos[5];d2=2-2*cos[10]
def solve(q,t):
 M=[[D(0)]*25 for j in range(25)]
 for i in range(25):
  for a,k in [(5,1),(1,t)]:
   M[i][i]+=k*(4-2*cos[(i*a*q)%25])
   for s in [-a,a]:M[i][(i+s)%25]-=k
 def complement(l):
  # Eliminate the anchor coordinate 0. Positive LDL pivots check the remaining block.
  A=[row[:] for row in M]
  for i in range(25):A[i][i]-=l
  for i in range(1,25):
   assert A[i][i]>0
   B=[0]+list(range(i+1,25))
   for j in B:
    if not A[j][i]:continue
    p=A[j][i]/A[i][i]
    for k in B:A[j][k]-=p*A[i][k]
  y=[D(1)]+[D(0)]*24
  for i in reversed(range(1,25)):
   y[i]=-(A[i][0]+sum(A[i][j]*y[j] for j in range(i+1,25)))/A[i][i]
  return A[0][0],y
 l=4*t
 for _ in range(20):
  f,y=complement(l)
  if abs(f)<D('1e-68'):break
  l+=f/sum(x*x for x in y)
 error=max(abs(sum(row[k]*y[k] for k in range(25))-l*y[j]) for j,row in enumerate(M))
 assert error<D('1e-67')
 assert complement(l-D('1e-65'))[0]>0>complement(l+D('1e-65'))[0]
 return l,error
def c4(q):return (12-4*cos[q])/d**3-4/(d*d*d2)
def main():
 records=[]
 for j in range(11):
  e=D(2)**-j
  k=k0*e*e
  w=1+k0-k
  t=k/w
  rows=[]
  for q in (1,6,11,16,21,-1):
   l,err=solve(q,t)
   obs=(l-4*t+4*t*t/d)/t**4
   rows.append(dict(q=q,eigen=str(l),residual=str(err),c4=float(c4(q)),obs=float(obs),error=float(abs(obs-c4(q)))))
  assert abs(D(rows[0]['eigen'])-D(rows[-1]['eigen']))<D('1e-66')
  gaps=[D(u['eigen'])-D(v['eigen']) for u in rows[:5] for v in rows[:5] if u!=v]
  diff=D(rows[1]['eigen'])-D(rows[0]['eigen'])
  pred=c4(6)-c4(1)
  records.append(dict(e=float(e),t=float(t),c4_diff=float(pred),diff=float(diff),relative=float(abs(diff/t**4/pred-1)),
          minimum=float(min(abs(x) for x in gaps)),physical_diff=float(diff*w/e**2),rows=rows))
  print(j,*[records[-1][k] for k in ['c4_diff','relative','physical_diff']],max(v['error'] for v in rows))
 Path('fourth.json').write_text(json.dumps(records,indent=1)+'\n')
if __name__=='__main__':main()
