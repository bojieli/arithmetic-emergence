from walk import *
def first(r,bits,states):
    p=0;counts=[r]*125
    for stepno in range(661):
        if p==0 and counts[0]%4==0 and counts[0]//4>=2:
            j=counts[0]//4
            if tuple(v-4*j for v in counts)==states[bits[j-2:j]]:
                return stepno,j
        i,k=divmod(counts[p],4)
        if i>=len(bits):return
        b=bits[i]^(k.bit_count()&1)
        counts[p]+=1
        p=step(p,b)
if __name__=='__main__':
    _,S,_=allwalk()
    for r in range(4):
        cases=[t for t in product(range(2),repeat=3)]
        z=[first(r,t,S) for t in cases]
        assert all(u and u[1]==2 and u[0]<=660-125*r for u in z)
        print('r',r,'initial prefixes to first accepted state',list(zip(cases,z)))
