"""Exact rational local-moment extrapolation to fixed physical time T=8."""
from fractions import Fraction as F
from math import comb,factorial,log2,floor
from returns import measured
from run import cases
from acquire import truth
import json
from pathlib import Path
eta=F('1.003521721648241')
K=F('.20890894205034952')
x,y=1+eta,1+1/eta
M=x+y
A=F('.08')*M*(M-2)/F('.64')
C=10*(x*(y*(y*x-1)-x)-(y*x-1)-1)
scale=64*A*K
terms=60
max_tail=C*(12*scale)**(terms+1)/factorial(2*terms+3)
def limiting(m,s,q):
 moments=measured(m,s,q,terms)
 L=[sum(comb(i,j)*6**(i-j)*(-1)**j*moments[j] for j in range(i+1)) for i in range(terms+1)]
 assert all(0<=x<=12**i for i,x in enumerate(L))
 return C*sum((-scale)**i*t/factorial(2*i+1) for i,t in enumerate(L))
def main():
 rows={}
 for m,s,q in cases():
  z=truth(m,s,q)
  k=(s,z['b'],z['d'])
  value=limiting(m,s,q)
  if k in rows:assert rows[k]==value
  rows[k]=value
 print('count,tail',len(rows),float(max_tail))
 metrics=[]
 for all_types in [False,True]:
  gap,k,j=min((abs(u-v),k,j) for k,u in rows.items() for j,v in rows.items() if k<j and (all_types or k[2]!=j[2]))
  lower=gap-2*max_tail
  bits=floor(-log2(float(lower/2)))+1
  assert 2*F(1,2**bits)<lower<=gap+2*max_tail<2*F(1,2**(bits-1))
  metrics.append(dict(all_types=all_types,gap=float(gap),a=k,b=j,bits=bits))
 print(metrics)
 # Synthetic endpoint perturbations under each certified budget.
 for metric in metrics:
  for k,v in rows.items():
   for direction in [-1,1]:
    obs=v+direction*F(1,2**metric['bits'])
    winner=min(rows,key=lambda j:abs(rows[j]-obs))
    assert winner==k if metric['all_types'] else winner[2]==k[2]
 gap=abs(rows[35,1,5]-rows[35,1,7])
 print(float(gap))
 observed=json.loads(Path('duration.json').read_text())['rows'][-1]['gap']
 assert abs(float(gap)-observed)<1e-14
 Path('limit.json').write_text(json.dumps(dict(tail=float(max_tail),metrics=metrics,pair=float(gap),
     records=[dict(s=k[0],b=k[1],d=k[2],value_times_1e90=round(v*10**90)) for k,v in rows.items()]),separators=(',',':'))+'\n')
if __name__=='__main__':main()
