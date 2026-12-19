from model import *
def mixed(s):
 x,V,gap=s.prepare('+')
 W=cache(lambda n:tuple(u if i else zero for i,u in enumerate(metric(V(n)))))
 a=cache(lambda n:s.bstar(x,W,n))
 M=s.M(x,a,0)[0]
 # Static leading divergence; lower bound for all time-independent corrections from temporal row
 L=s.L[0]
 return (sqrt(L),abs(M[0]),norm(M[1:]),norm(M),abs(M[0])/sqrt(L),norm(right(s.d[0],M,M)))
def run():
 with open('soft.txt','w')as out:
  print('r epsilon half_x d time_star space_star total_star min_mixed_norm_star right_star time_triangle space_triangle total_triangle min_mixed_norm_triangle right_triangle',file=out)
  for r in [0,1,2]:
   for e in [1.,.25]:
    for j in range(11):
     h=.16/2**j;a=mixed(System(r,e,h));b=mixed(System(r,e,h,True))
     print(r,e,h,*['%.10g'%x for x in (*a,*b[1:])],file=out)
if __name__=='__main__':run()
