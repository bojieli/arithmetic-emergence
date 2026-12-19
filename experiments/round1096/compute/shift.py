import model as m,sys
from model import *
def use(i):
    w=np.roll(vc.reshape(5,5,5),(i//5,i%5),axis=(1,2)).ravel()
    m.vc=w
    assert np.linalg.norm(w@C-.129194*w)<1e-5
if __name__=='__main__':
    if sys.argv[1]=='choose':
        a=[]
        for i in range(25):
            x=np.load(f'shift{i}.npy')
            a.append(test(x[16:],fit(x[:16])).mean())
        print('selector',a)
        i=np.argmax(a)
        Path('winner.txt').write_text(str(i)+'\n')
        print('winner',i,a[i],flush=True)
    elif sys.argv[1]=='test':
        i=int(Path('winner.txt').read_text())
        use(i)
        x=np.concatenate([np.load(f'shift{i}.npy'),simulate(55,'abelian',5,20,np.arange(24,120))])
        z=simulate(55,'abelian',10,40,refine)
        np.save('winner.npy',x)
        np.save('winner_fine.npy',z)
        p=test(x,fit(x))
        print('winner',i,'fresh',p[24:88].mean(),'old',p[88:].mean(),'minSign',min(p[24:88].mean(0)),'max change',max(abs((test(z,fit(x))-p[refine]).mean(1))))
    else:
        i=int(sys.argv[1])
        use(i)
        np.save(f'shift{i}.npy',simulate(55,'abelian',5,20,np.arange(24)))
