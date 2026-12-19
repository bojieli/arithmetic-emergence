from check import *
for w in [.394591845,.407,.4089,.412,.414]:
 print('w',w)
 for N,cut,n in [(2,None,1),(3,None,1),(4,None,1),(4,None,2),(4,None,4),(4,200,4)]:
    a=check(w,N,cut,n)
    print(N,cut,n,'center err',a[11]-a[12],'relative flux residual',a[14],'shell5  and cancellation',a[16],a[16]/a[17],'osc',a[18]/a[3])
