import sys
from pathlib import Path
sys.path.insert(0,'../../manuscripts/visuals/story')
import kit as k
from kit import *
k.folder=Path.cwd()
vals=[]
for name in ('gauss','freegauss'):
 a=np.genfromtxt(name+'_0.5_4_768.csv',delimiter=',',names=True)
 vals.append(a['inner']/a['non'][0])
def draw(t):
 start('Can a wave stay in one place?')
 txt(480,172,'Same starting wave in three dimensions',40,M)
 i=int(1536*t)
 txt(480,245,f'Time   {i/2:,.0f}  /  768',42,W)
 for j,(col,name) in enumerate([(C,'Interacting'),(A,'Free')]):
  x=250+j*460
  txt(x,327,name,45,col)
  z=vals[j][i]
  for l in range(100):
   b=math.tau*(l+.5)/100-math.pi/2
   line(x+126*math.cos(b),521+126*math.sin(b),x+160*math.cos(b),521+160*math.sin(b),col if l<round(z*100) else D,6)
  txt(x,522,f'{100*z:.1f}%',57,W)
 txt(480,748,'Initial wave energy still inside radius 24',39,M)
 if t<.5:end('Both start with the same shape.\nWatch how much energy stays nearby.')
 else:end('The interacting wave keeps over 77%.\nThe free wave spreads out.')
animate('compare',draw,81,85,2800)
