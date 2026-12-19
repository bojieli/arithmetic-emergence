from score import *
def project(y):
    return y.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
def gradient(bank,z,eps=.05):
    q=project(sample(bank,z))
    dq=(project(sample(bank,z+eps))-project(sample(bank,z-eps)))/(2*eps)
    return np.sum((q.conj()*dq).imag,axis=1)/np.sum(abs(q)**2,axis=1)
def spatial(mode):
    name=f'balanced_{mode}_.02_0_240'
    a=np.loadtxt(name+'.txt')
    bank=np.load(name+'.npy',mmap_mode='r')
    z=a[:,1]
    x,w=np.polynomial.legendre.leggauss(5)
    field=gradient(bank,z)
    changes={}
    for name,col in columns.items():
        if name=='axis':continue
        dz=a[:,col]-z
        changes[name]=sum(weight*gradient(bank,z+.5*(1+s)*dz) for s,weight in zip(x,w))*.5*dz
    return field,changes
def main():
    if not Path('results.csv').exists():return
    rows=list(csv.DictReader(open('results.csv')))
    rs,rest=spatial('0');out=[]
    for m in modes[1:]:
        known=[z for z in rows if z['k']==m]
        if not known:continue
        g,d=spatial(m)
        for lo,hi in windows:
            xy={r['tracker']:r for r in known if int(r['lo'])==lo}
            r0=float(xy['axis']['ratio']);v0=float(xy['axis']['v'])
            w0=float(xy['axis']['wrest'])
            k=w0*v0/(U**2*predict(v0))
            for key in d:
                y=xy[key]
                observed=float(y['delta'])
                computed=(slope(d[key],lo,hi)-r0*slope(rest[key],lo,hi))/float(y['wrest'])
                s=slice(lo,hi+1)
                out.append(dict(kick=m,lo=lo,hi=hi,tracker=key,observed=observed,spatial=computed,
                       diff=observed-computed,gradientMean=-g[s].mean(),gradientSD=g[s].std(),idealK=k,
                       tangent=float(y['tangent'])))
                if key=='K55' or (m=='.48' and lo==40):print(m,lo,key,*[round(v,8)for v in list(out[-1].values())[4:]])
    write('gradients.csv',out)
if __name__=='__main__':main()
