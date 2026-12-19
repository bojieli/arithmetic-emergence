rows={}
for line in open('direct.txt'):
 m,r,a,*v=map(float,line.split())
 rows[int(m),int(r),a]=v
def norm(x,y,T=140):return max(abs(a-b) for a,b in zip(x[:T+1],y[:T+1]))
def mean(x,y):return [(a+b)/2 for a,b in zip(x,y)]
def predict(x,T):
 distances=sorted((norm(x,rows[r,r,0],T),r) for r in (1,2,5,10))
 return distances[0][1] if distances[1][0]-distances[0][0]>1e-13 else None,distances[0][0],(distances[1][0]-distances[0][0])/2
print('fixed order, max absolute normalized trace change across m=r and m=10')
for r in (1,2,5):
 d=[norm(rows[r,r,a],rows[10,r,a]) for a in (0,.01,.47)]
 print(r,*d)
 assert d[0]<1e-14
for T in (20,70,140):
 print('ticks',T,'amplitude hits total worst residual min half gap')
 for amp in (.01,-.01,.47,-.47,'pair.01','pair.47'):
  examples=[]
  for (m,r,a),x in rows.items():
   if a!=0:continue
   if isinstance(amp,str):
    z=float(amp[4:]);v=mean(rows[m,r,z],rows[m,r,-z])
   else:v=rows[m,r,amp]
   label,err,gap=predict(v,T)
   examples.append((label==r,err,gap))
  print(amp,sum(x[0] for x in examples),len(examples),max(x[1] for x in examples),min(x[2] for x in examples))
