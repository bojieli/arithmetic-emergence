from score import *
def show(f):
    d=np.load(f)
    h=int(d['h'])
    if 'q' in d:
        q=d['q']
        ang,rad,plus,content=q[:,1:5].T;ov=q[:,5:]
    else:
        ang,rad,plus,content,ov=diagnostics(d['a'],h)
    t,c,s,sc,a,b,e,r=d['y'].T
    fre=np.unwrap(np.angle(c+1j*s))
    def win(l,u):
        m=(t>=l)&(t<=u)
        z=(t[::100]>=l)&(t[::100]<=u)
        w=np.polyfit(t[m]-l,fre[m],1)
        phase_err=max(abs(fre[m]-np.polyval(w,t[m]-l)))
        print(f.stem,l,u,*['%.7g'%v for v in [a[m].mean(),b[m].mean(),b[m].min(),e[m].mean(),r[m].mean(),r[m].std(),w[0],phase_err,ang[z].mean(),rad[z].mean(),plus[z].mean(),content[z].mean(),ov[z].mean(0).max(),ang[z].min(),ang[z].max(),sc[m].mean()]])
    print(f.stem,'start',*[round(float(v),7) for v in [a[0],b[0],r[0],ang[0],rad[0],plus[0],content[0],ov[0].max()]])
    for l in range(0,int(t[-1]),5000):win(l,l+5000)
if __name__=='__main__':
    for f in sorted(Path('data').glob('*.npz')):show(f)
