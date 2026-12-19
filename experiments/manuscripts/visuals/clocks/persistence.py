"""Render the R1092 poster from paired retention and phase measurements."""
from pathlib import Path
import csv,subprocess
import draw as d
from draw import line,txt,box,navy,teal,rust,grid,ivory
base=Path(__file__).resolve().parent
data=base.parents[2]/'round1092/persistence/pairs.csv'
cases=list(csv.DictReader(data.open()))
def get(family,case):
 [r]=[r for r in cases if (r['family'],r['case'],r['h'],r['dt'])==(family,case,'1.25','0.05')]
 assert r['usable']=='1'
 return 100*float(r['loc_min']),abs(float(r['ppm']))
rows=[('Diluted W','10% amplitude',*get('weak','C')),('Enhanced P','115% carrier',*get('pure','D'))]
assert [(a>=80,b<=500) for _,_,a,b in rows]==[(False,True),(True,False)]
d.start('A clock can keep time as it disperses','Two simulated packets   ·   Rest and moving pairs   ·   Time 200–900')
for x,a,b in [(433,'Energy retained','Pass at 80% or more'),(854,'Timing error','Pass at 500 ppm or less')]:
 txt(x,213,a,38,navy,True,'middle')
 txt(x,257,b,28,navy,False,'middle')
for i,(title,detail,a,b) in enumerate(rows):
 y=305+180*i
 txt(45,y+51,title,32,navy,True)
 txt(45,y+93,detail,26)
 for x,val,limit,extent,ok,label in [(433,a,80,100,a>=80,f'{a:.1f}%'),(854,b,500,850,b<=500,f'{b:.0f} ppm')]:
  c=teal if ok else rust
  box(x-181,y-12,362,152,'#e4f1ec' if ok else '#f7e8df',14)
  txt(x,y+48,label,49,c,True,'middle')
  txt(x,y+88,'PASS' if ok else 'FAIL',28,c,True,'middle')
  box(x-146,y+106,292,12,'#cbd6d3',4)
  box(x-146,y+106,292*val/extent,12,c,4)
  mark=x-146+292*limit/extent
  line(mark,y+98,mark,y+126,navy,4)
line(45,654,1035,654,navy)
txt(45,704,'Energy takes the lowest share in either tracked sphere.',31,navy,True)
txt(45,746,'Timing uses phase slopes. Dark ticks mark the two limits.',30)
svg=(''.join(d.items)+'</svg>').encode()
(base/'persistence.png').write_bytes(subprocess.check_output(['rsvg-convert'],input=svg))
