from model import *
winner=int(Path('winner.txt').read_text())
p=[]
for i in range(25):
    x=np.load(f'shift{i}.npy')
    p.append(test(x[16:],fit(x[:16])).mean())
assert np.argmax(p)==winner
assert np.max(abs(np.load('shift0.npy')-np.load('55_abelian.npy')[:24]))<1e-10
x=np.load('winner.npy')
assert np.max(abs(x[:24]-np.load(f'shift{winner}.npy')))<1e-10
q=test(x,fit(x));z=test(x,fit(old(55)))
print('winner',winner,'y,z',divmod(winner,5),'validation',p[winner],'fresh',q[24:88].mean(),'old',q[88:].mean(),'transfer',z[24:88].mean(),z[88:].mean())
w=np.roll(vc.reshape(5,5,5),divmod(winner,5),axis=(1,2)).ravel()
assert abs(w@w/125-1)<1e-10 and np.linalg.norm(C@w-.129194001357*w)<1e-9
print('validation range',min(p),max(p),'count at .9',sum(np.array(p)>=.9))
a=np.load('winner_fine.npy')
print('fine parity',relative(parity(x[refine]),parity(a)),'max score change',max(abs((test(a,fit(x))-q[refine]).mean(1))))
for j in [55,67]:
    for k in keys+['ordered']+(['winner']if j==55 else []):
        x=np.load(f'{j}_{k}.npy'if k!='winner'else 'winner.npy')
        f=fit(x)
        q=test(x[24:88],f)
        print(j,k,'min sign',q.mean(0).min(),'min launch',q.mean(1).min(),'noise .001',ndtr(((x[24:88]-f[0])@f[1])*Y/.001).mean())
