from score import *
n=len(list(Path('alt').glob('?.log')))
def data(k):return np.concatenate([np.load(f'alt/{j}_{k}.npy')for j in range(n)])[:,:,:,0,16:]
a,l,m,p=map(data,['main','linear','missing','fine'])
with open('altscores.csv','w')as h,open('altscenarios.csv','w')as r:
 w=csv.writer(h);t=csv.writer(r);t.writerow(['id','scene','acc'])
 w.writerow('id acc old gate linear missing fine coarse6 maxFineDiff lowNoise halfNoise doubleNoise worst worstSign xorNorm'.split())
 for j,x in enumerate(a):
    s=score(x)
    u=fit(x[:24]);z=test(p[j],u)
    f,b=s[:64],s[64:]
    for i,val in enumerate(s):t.writerow([j+48,i+24,val])
    center,v=u
    out=ndtr((x[24:88]-center)@v*Y/(.002*np.linalg.norm(v))).mean(0)
    norm=np.linalg.norm((x[24:88]*Y[None,:,None]).mean(1),axis=1).mean()
    w.writerow([j+48,f.mean(),b.mean(),int(min(f.mean(),b.mean())>=.9),score(l[j],n=6).mean(),score(m[j],n=6).mean(),z.mean(),f[:6].mean(),max(abs(z-f[:6])),*[score(x,vv)[:64].mean()for vv in [.0005,.001,.004]],min(f),min(out),norm])
s=np.genfromtxt('altscores.csv',names=True,delimiter=',')
print('tested',len(s),'passes',sum(s['gate']),s['id'][s['gate']==1])
for key in s.dtype.names[1:]:
    print(key,*[round(f(s[key]),7)for f in [min,np.mean,max]])
for i in np.argsort(-s['acc'])[:8]: print('ID',s[i]['id'],s[i]['acc'],s[i]['old'],s[i]['worst'],s[i]['worstSign'])
