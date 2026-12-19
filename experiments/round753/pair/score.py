from init import *
Q=.8879636367810232
def prediction(D,T):
    return np.array([c**3*Q*T**2/D**2,-c*Q/D])
def get(law,job,h,T,R):
    n=2 if job.startswith(('pair','raw')) else 1
    a=np.loadtxt(f'{law}_{job}_{h}_{T}_2.txt')
    assert a.shape==((T+1)*3*n,8) and np.isfinite(a).all()
    a=a[a[:,2]==R].reshape(T+1,n,8)
    assert np.all(a[:,:,0]==np.arange(T+1)[:,None])
    return a
def score(law,job,h,T,R,start):
    D=int(job[-3:])
    expect=prediction(D,T)
    pair=get(law,job,h,T,R)
    single=get(law,'iso',h,T,R)
    def slope(x):return np.polyfit(x[start:,0,0],x[start:,:,6],1)[0]
    delta=pair[:,:,3]-pair[0,:,3]
    closing=delta[-1,0]-delta[-1,1]
    drift=delta[-1].mean()-(single[-1,0,3]-single[0,0,3])
    def reference(x):return slope(x)/slope(single)-1
    rates=reference(pair)
    try:cal=reference(get(law,'scale'+str(D),h,T,R))[0]
    except FileNotFoundError:cal=np.nan
    norm=(pair[:,:,5]/pair[0,:,5]).min()
    print(law,h,job,R,start,'closure pred relerr cmcorr shiftL shiftR pred meanerr matched excess min_norm')
    print(*['%.8g'%x for x in [closing,expect[0],closing/expect[0]-1,drift,*rates,expect[1],rates.mean()-expect[1],cal,rates.mean()-cal,norm]])
    return [abs(closing/expect[0]-1)<.25,abs(drift)<.1*expect[0],np.all(abs(rates-expect[1])<.1*abs(expect[1])),abs(rates.mean()-cal)<.1*abs(expect[1]),norm>.9]
if __name__=='__main__':
    gates=[]
    for law in ('tour','uniform'):
        for job in ('pair200','pair240','raw200'):
            for h in ('.04','.08','.02'):
                if not Path(f'{law}_{job}_{h}_320_2.txt').exists():continue
                for R,start in [(36,80),(28,80),(42,80),(36,160)]:
                    checks=score(law,job,h,320,R,start)
                    if R==36 and start==80 and job!='raw200' and h=='.04':
                        gates.append(all(checks))
                        print('gates',list(map(bool,checks)))
    print('primary joint',len(gates)==4 and all(gates))
