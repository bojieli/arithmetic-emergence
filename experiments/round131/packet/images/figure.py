import sys
sys.path.append("..")
from run import result
from pathlib import Path
x,d=result()
exec(Path('../figure.py').read_text().split("label(42,48")[0])
svg[0]=svg[0].replace('height="950"','height="624"').replace('1320 950','1320 624')
label(42,48,'The moving core leaves and returns on a periodic lattice',navy,35,True)
label(44,85,'Lower branch along W  ·  Times scaled by the predicted half-period translation N  ·  Coupling 0.001',gray,22)
legend(48,128,'320 × 320 × 640',teal);legend(305,128,'400 × 400 × 800',rust,True)
label(593,128,'The transverse length controls the timing.',gray,21)
A=axes((108,198),'A   Signed action in the original cylinder',(0,.5,1,1.5,2),(0,.25,.5,.75,1),'Tick / N',xlim=(0,2.01),ylim=(-.01,1.02))
B=axes((754,198),'B   Intensity in the opposite quadrant',(0,.5,1,1.5,2),(0,.25,.5,.75,1),'Tick / N',xlim=(0,2.01),ylim=(-.01,1.02))
for m,col,dash in [(320,teal,False),(400,rust,True)]:
    pts=list(d[f'{m}_1'].values())
    A([(v['fraction'],v['core']) for v in pts],col,dash,3)
    B([(v['fraction'],v['quadrants'][3]) for v in pts],col,dash,3)
label(46,545,'N / 2',navy,23,True);label(46,582,'Four transverse images',gray,22)
label(468,545,'N',navy,23,True);label(468,582,'Shift by half of each period',gray,22)
label(905,545,'2N',navy,23,True);label(905,582,'Partial return to the center',gray,22)
svg.append('</svg>')
Path('images.svg').write_text('\n'.join(svg)+'\n')
