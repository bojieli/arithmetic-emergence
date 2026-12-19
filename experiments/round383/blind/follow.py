from pathlib import Path
exec(Path('test.py').read_text().split('maxerr=0.')[0])
rng=np.random.default_rng(1383)
D=256**2
scores={.001:[],.01:[]}
for n in rng.permutation(np.arange(129,257)):
    f=fast(n)
    u,v=basis(D),basis(D)
    x=unit(rand(D))
    g=10**rng.uniform(-2,2)*np.exp(1j*rng.uniform(-np.pi,np.pi))
    for s in scores:
        _,score=observer(overlaps(masked(f,u,v,g,s),x))
        label=score<100*s**2
        scores[s].append([n,truth(n),label,score])
for s,z in scores.items():
    z=np.asarray(z)
    np.savetxt('new-'+str(s)+'.txt',z,fmt='%d %d %d %.12g')
    p=z[:,1]==1
    print('noise',s,'prime true/total',int(z[p,2].sum()),sum(p),'composite true/total',int(sum(1-z[~p,2])),sum(~p),'max prime min composite',max(z[p,3]),min(z[~p,3]))
