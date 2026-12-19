from order import *
def forecast(n,verify):
    a.s=np.sqrt(1-(n/10)**2);a.tau=a.s*a.t
    print('speed',n/10)
    key='axial' if n==3 else 'wide'
    fine=base(1,n)
    if not all(Path(str(q)+'-modes.npz').exists() for q in fine): print('fine reference pending');return
    c,f=[np.stack([phase(j) for j in base(k,n)]) for k in (0,1)]
    observed=a.inverse(phase(Path('../space/compact/rest')),phase(Path('compact/'+key))) if verify else None
    def test(d,label):
        print(label,a.windows(d)[:4],a.windows(d,3000)[:4])
        if verify:print('peak interval prediction error',a.windows(a.tau+d-observed)[:4])
    for exponent in [4,2]:
        w=((2/3)**exponent-.5**exponent)/(1-.5**exponent)
        print('power',exponent,'coarse weight',w)
        test(a.inverse(*(f+w*(c-f))),'phase')
        test(a.inverse(*f)+w*(a.inverse(*c)-a.inverse(*f)),'age')
    if verify:
        test(a.inverse(*c),'coarse carry')
        test(a.inverse(*f),'fine carry')
if __name__=='__main__':
    for n in [5]:forecast(n,'--verify' in sys.argv)
