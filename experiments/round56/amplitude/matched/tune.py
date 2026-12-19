from forecast import *
import sys

def tracks(path):
 d={}
 for line in Path(path).read_text().splitlines():
  a=list(map(float,line.split()))
  if a[0]==5 and a[1]==8 and a[3]==640:
   d.setdefault((a[24],a[5]),[]).append(a[8:])
 return [(A,k,fit(positions(r[50:],640))) for (A,k),r in d.items()]

def sweep(j):
 initial=tracks('../early.txt')
 histories=[tracks(f'step{i}.txt') for i in range(j)]
 to_run=[]
 for A in [.8,1.,1.2]:
  for target in [.42,.56]:
   v=[(k,b) for a,k,b in initial if a==A]
   lo=max(x for x in v if x[1]<target)
   hi=min(x for x in v if x[1]>=target)
   anchors=sorted([lo,hi],key=lambda x:-abs(x[1]-target))
   anchors+=[(k,b) for data in histories for a,k,b in data if a==A and ((target==.42 and k<20.65) or (target==.56 and k>20.65))]
   assert len(anchors)==j+2
   (q,w),(r,z)=anchors[-2:]
   k=round(r+(r-q)*(target-z)/(z-w),7) if z!=w else r
   to_run.append((A,target,k))
 return to_run
if __name__=='__main__':
 j=int(sys.argv[1])
 data=sweep(j)
 if j<2:
  Path(f'step{j}.in').write_text(''.join(f'5 8 40 640 40 {k:.7f} .01 {A}\n' for A,t,k in data))
 else:
  Path('targets.json').write_text(json.dumps(data,indent=2)+'\n')
  for name,T in [('early',40),('late',240)]:
   Path(name+'.in').write_text(''.join(f'{m} 8 40 640 {T} {k:.7f} .01 {A}\n' for m in [5,25] for A in [.8,1.,1.2] for k in [20]+[q for a,t,q in data if a==A]))
