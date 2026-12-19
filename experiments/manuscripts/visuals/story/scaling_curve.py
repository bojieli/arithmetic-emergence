"""Reproduce the Section 3 plot from R1160. Run with the story figure environment."""
from pathlib import Path
import csv, math
import kit as g

def scaling():
    folder=Path(__file__).resolve().parent
    data=folder.parents[2]/'round1160/cycles/data.log'
    peaks={}
    for line in data.read_text().splitlines():
        n,mix,both,d,dt,peak,_=line.split()
        if float(mix) or int(both) or float(dt)!=.05: continue
        key=int(n),int(d)
        assert key not in peaks and float(peak)>0
        peaks[key]=float(peak)
    colors={5:g.C,7:g.A,9:g.V,11:g.R}
    assert set(peaks)=={(n,2**i) for n in colors for i in range(6)}
    with (folder.parent/'scaling/ratios.csv').open() as f:
        ratios={int(r['N']):float(r['ratio']) for r in csv.DictReader(f) if r['launch']=='single'}
    g.start('How fast does charge drift shrink?')
    g.txt(480,162,'Peak fractional change over 100 time units',36,g.M,False)
    def y(v):return 230+(-math.log10(v)-5)*23.2
    def x(i):return 149+107*i
    for m in [5,10,15,20,25]:
        yy=y(10**-m)
        g.line(x(0),yy,x(5),yy,g.D,2)
        g.txt(77,yy,'10',35,g.M,anchor='rm')
        g.txt(78,yy-12,'−'+str(m),24,g.M,anchor='lm')
    for i,t in enumerate(['1','1/2','1/4','1/8','1/16','1/32']):
        g.line(x(i),230,x(i),725,g.shade(g.D,g.BG,.32),2)
        g.txt(x(i),764,t,32,g.W)
    g.txt(416,822,'Relative wave amplitude',37,g.W)
    g.txt(724,230,'Last step',32,g.M,anchor='lm')
    for n,c in colors.items():
        pts=[(x(i),y(peaks[n,2**i])) for i in range(6)]
        ratio=peaks[n,16]/peaks[n,32]
        assert abs(ratio-ratios[n])<1e-8 and abs(math.log2(ratio)-(n-2))<.01
        g.path(pts,c,5)
        for a,b in pts:
            g.circle(a,b,10,g.BG,c,4)
        b=pts[-1][1]
        g.txt(724,b-20,f'{n} sites',35,c,anchor='lm')
        g.txt(724,b+20,f'{round(ratio)}× drop',31,g.W,False,anchor='lm')
    g.line(46,866,914,866,g.D,2)
    g.txt(480,907,'Each step right halves the amplitude.',36,g.M)
    g.save('scaling')

if __name__=='__main__':scaling()
