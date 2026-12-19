from solve import *
m=np.array([model(q) for q in 'lmp'])
x=np.load('drive.npz')['v'][cen-205]
pars=np.load('parameters.npz')
beta=np.stack([np.column_stack([np.ones(5),pars[q]])for q in 'lmp'])
A=np.einsum('qik,qkj->qij',beta,m)
print('worst response change per part per million relative weight perturbation, unrestricted area',np.max(3165.5e-6*(abs(A)@abs(x)),axis=0))
print('same, conserving area upper bound',np.max(3165.5e-6*(abs(A-A.mean(2,keepdims=True))@abs(x)),axis=0))
d=A[0]-A[2]
print('gap upper bounds',3165.5e-6*(abs(d)@abs(x)))
for digits in [3,5,7]:
    a=x.round(digits)
    print('decimal digits',digits,'area',sum(a),'peak',peak(a),'worst derivative',max(abs((m[:,1:]@a).ravel()))*3165.5,'worst gap change',max(abs(d@(a-x)))*3165.5)
