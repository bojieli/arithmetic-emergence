"""Causal pulse ranging on the continuum magnetic base of round33/scale."""
from pathlib import Path
from math import exp,sinh,tanh,pi,sin,sqrt
import statistics,json,tempfile,subprocess
root=Path(__file__).resolve().parent

def heat(L,ct,r):
    # Independent Laplace Green function at unit inverse time.
    if r==0:return exp(-L)
    b=pi*r/6
    def integrand(y):
        t=exp(y)
        return t*L*b*exp(-t-L**2*(ct**2/t+(1-ct**2)*b/tanh(b*t))/4)/(sinh(b*t)*sqrt(4*pi*t))
    return sum(integrand(i*.005) for i in range(-2000,1000))*.005

def solve(exe,params,band):
    nt=params[-1]
    output=subprocess.check_output([exe,*map(str,params),str(band)],text=True)
    rows={}
    for line in output.splitlines():
        r,L,ct,c,D,res,*amp=map(float,line.split())
        peak=max(amp)
        def cross(a):
            j=next(i for i,x in enumerate(amp) if x>=a*peak)
            assert j>0
            return (j-1+(a*peak-amp[j-1])/(amp[j]-amp[j-1]))/nt
        def vertex(j):
            if j==len(amp)-1:return j/nt
            a,b,d=amp[j-1:j+2]
            return (j+.5*(a-d)/(a-2*b+d))/nt
        first=next((j for j in range(1,len(amp)-1) if amp[j-1]<amp[j]>=amp[j+1] and amp[j]>.1*peak),len(amp)-1)
        error=0.
        if not r and not band:
            error=max(abs(y-(sin(pi*t/D)**4 if 0<=t<=D else 0)) for j,y in enumerate(amp) for t in [j/nt-L])
        rows[(r,L,ct,c,D)]=dict(r=r,L=L,ct=ct,c=c,D=D,band=band,
            heat_error=abs(res-heat(L,ct,r)),free_error=error,pre=max(amp[:round(L*nt)]),height=peak,
            markers=[cross(.01),cross(.1),vertex(first),vertex(amp.index(peak))],
            boundary=amp.index(peak)==len(amp)-1)
    for (r,L,ct,c,D),item in rows.items():
        ref=rows[(0,3,1,c,D)]
        item['bias']=[a-b-(L-3) for a,b in zip(item['markers'],ref['markers'])]
        # At two closer known stations estimate a constant launch-time correction.
        if r and L==7:
            item['remaining']=[v-statistics.mean(rows[(r,d,ct,c,D)]['markers'][i]-d for d in (3,5))-7
                               for i,v in enumerate(item['markers'])]
    return list(rows.values())

def clipped(n):
    # Exact ideal passband [carrier-2*pi/D,carrier+2*pi/D] on a free translated envelope.
    samples=[(j+.5)/n for j in range(n)]
    def amplitude(u):
        return sum(sin(pi*x)**4*sin(2*pi*(u-x))/(pi*(u-x)) for x in samples)/n
    return [abs(amplitude(u)/amplitude(.5)) for u in (-.5,-.1,0.)]

def main():
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'retarded'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'retarded.cpp'),'-o',str(exe)],check=True)
        coarse=sum([solve(exe,(40,65,.5,32,80),band) for band in (0,5)],[])
        rows=sum([solve(exe,(52,95,.4,41,160),band) for band in (0,5)],[])
    def conv(k):return max(abs(x[k]-y[k]) for x,y in zip(rows,coarse))
    checks=dict(heat=max(x['heat_error'] for x in rows),free=max(x['free_error'] for x in rows),pre=max(x['pre'] for x in rows),
        height_change=conv('height'),marker_change=[max(abs(x['markers'][j]-y['markers'][j]) for x,y in zip(rows,coarse)) for j in range(4)],
        boundary=sum(x['boundary'] for x in rows))
    assert checks['heat']<1e-10 and checks['free']<1e-5
    summary=[]
    for r in (1,4):
        for band in (0,5):
            cases=[x for x in rows if x['r']==r and x['band']==band and x['L']==7]
            def aggregate(key):
                return [[statistics.median(map(abs,a)),max(map(abs,a))] for a in zip(*(x[key] for x in cases))]
            summary.append(dict(r=r,band=band,n=len(cases),bias=aggregate('bias'),remaining=aggregate('remaining')))
    assert max(abs(a-b) for a,b in zip(clipped(2000),clipped(4000)))<1e-10
    out=dict(clipped_amplitude=clipped(4000),marker_names=['one_percent','ten_percent','first_peak_over_ten_percent','window_peak'],checks=checks,summary=summary,rows=rows)
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
