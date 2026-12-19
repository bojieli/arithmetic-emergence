from verify import *
from pathlib import Path
import subprocess,tempfile
f=Path('../../manuscripts/visuals/clocks/shared.png').resolve()
def trace(q):
 return ' '.join(f'{185+1140*(j-2000)/5986:.1f},{635-5.45*(q[j]-q[2000]-U[j]+U[2000]):.2f}' for j in [*range(2000,7986,4),7986])
body='<style>body{margin:0;background:#fcfaf5}text{font:30px Arial;fill:#123448}</style><svg width="1440" height="840">'
def label(x,y,s,size=30,color='#123448',bold=400):
 global body
 body+=f'<text x="{x}" y="{y}" style="font-size:{size}px;fill:{color};font-weight:{bold}">{s}</text>'
label(62,82,'Two clocks read along the same moving path',53,bold=700)
label(64,141,'Time gained relative to the path, in simulation units',34)
for j in range(0,81,20):
 y=635-5.45*j
 body+=f'<path d="M185 {y} H1325" stroke="#b7c9c8" stroke-width="2"/>'
 label(107,y+10,str(j))
for j in [2000,4000,6000,7986]:label(148+1140*(j-2000)/5986,706,f'{j:,}')
for q,c in [(W,'#bc511c'),(L,'#00766e')]:
 body+=f'<polyline points="{trace(q)}" stroke="{c}" stroke-width="7" fill="none"/>'
 label(1327,644-5.45*(q[-1]-q[2000]-U[-1]+U[2000]),f'{q[-1]-q[2000]-U[-1]+U[2000]:.1f}',28,c,700)
label(275,279,'Higher frequency clock',36,'#bc511c',700)
label(848,588,'Lower frequency clock',36,'#00766e',700)
label(507,792,'Simulation time along the trip',32)
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'plot.html'
 p.write_text('<!doctype html><meta charset="utf-8">'+body+'</svg>')
 subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--user-data-dir='+d+'/profile','--hide-scrollbars','--window-size=1440,840','--screenshot='+str(f),p.as_uri()],check=True,stderr=subprocess.DEVNULL)
