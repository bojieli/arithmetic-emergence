from exact import *
def check():
 count=Counter();hcounts=Counter();T=gram(A[2][3],A[2][3])
 for tag in tags:
  J=jets(tag,4)
  match=True
  for h in (-1,1):
   a,b,d=[int(tag[q]) for q in (h,-h,2*h)]
   def vec(values):
    C=Counter(z%5 for z in values)
    return [C[j] for j in range(5)]
   P=vec([0,a])
   W=vec([-a,2*a,b,d])
   assert J[h][2]==P and J[h][3]==[12*t for t in P]
   assert J[h][4]==[106*t+v for t,v in zip(P,W)]
   target=sorted(zip(A[h][2],A[h][4]))
   match&=sorted(zip(P,J[h][4]))==target
  assert match==affine(tag)
  count['affine' if match else 'nonaffine']+=1
  if match:continue
  state=2
  for h in (-2,2):
   t=gram(J[h][3],J[h][3])
   if t[0]*T[1]!=T[0]*t[1]:state=0;continue
   assert t==T
   H=gram(A[h][3],A[h][4]);V=gram(J[h][3],J[h][4])
   if (H[0]-V[0])*T[1]!=T[0]*(H[1]-V[1]):state=min(state,1)
  hcounts[state]+=1
 assert hcounts[2]==0
 print('arbitrary receiver permutations',count,'outer ratio leading vs next',hcounts)
if __name__=='__main__':check()
