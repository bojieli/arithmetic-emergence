from pathlib import Path
import json,math as m
gaps=json.loads(Path('../inertia/results.json').read_text())['refined'][0]['lowest']
def disp(K,b):
    if b=='first':return m.sqrt(K*(K+2)),2*(K+1),2
    B=1+b*b/2;D=m.sqrt(B*B+b*b*K)
    return m.sqrt(K*(K+2)/(K+B+D)),1-b*b/(2*D),1/B
rows=[]
for b in ('first',0,-1,-4):
 for gap in gaps:
    lam=gap['lam']
    w0,a,c2=disp(lam,b)
    for wl in [16,64,256,1024,4096,16384]:
        k=m.tau/wl
        w,d,_=disp(lam+4*m.sin(k/2)**2,b)
        v=d*m.sin(k)/w
        def ratio(x,y,u):
            beta2=u*u/c2
            return (u*k-(x-y))/y*(1+m.sqrt(1-beta2))/beta2
        exact=ratio(w,w0,v)
        beats=[]
        for n in [4,16,64]:
            h=m.tau/(n*wl)
            def E(k):return disp(lam+4*m.sin(k/2)**2,b)[0]
            l=E(k-h);r=E(k+h)
            speed=(r-l)/(2*h)
            beats.append(ratio((l+r)/2,E(h),speed))
        if wl==16384:
            assert abs(exact-c2/a)<2e-6
            assert max(abs(z-exact) for z in beats)<2e-6
        rows.append(dict(b=b,r=gap['r'],wavelength=wl,speed=v,ratio=exact,limit=c2/a,beats=beats))
for b in ('first',0,-1,-4):
 for wl in (16,256,16384):
    x=[r for r in rows if r['wavelength']==wl and r['b']==b]
    print(b,wl,min(r['ratio'] for r in x),max(r['ratio'] for r in x),max(abs(r['beats'][0]-r['beats'][2]) for r in x))
sound=[]
for wl in (16,64,256,1024,4096,16384):
    k=m.tau/wl
    def c(axis):
        K=4*axis*m.sin(k/(2*m.sqrt(axis)))**2
        return m.sqrt(K*(K+2))/k
    sound.append(dict(wavelength=wl,axis=c(1),diagonal=c(3),relative=c(3)/c(1)-1))
print(sound)
Path('results.json').write_text(json.dumps(dict(rows=rows,sound=sound),indent=2)+'\n')
