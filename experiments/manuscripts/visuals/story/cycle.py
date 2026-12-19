from kit import *
import csv
base=folder.parents[2]
def retention():
 vals=[]
 for name in ('gauss','freegauss'):
  a=np.genfromtxt(base/'round1242/binding'/(name+'_0.5_4_768.csv'),delimiter=',',names=True)
  vals.append(a['inner']/a['non'][0])
 def draw(t):
  start('Can waves hold a clock together?')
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
  txt(480,748,'Clock energy inside radius 24 vs. launch',39,M)
  if t<.5:end('Both start with the same shape.\nWatch how much energy stays nearby.')
  else:end('The interacting wave keeps over 77%.\nThe free wave spreads out.')
 animate('retention',draw,81,85,2800)
def cycle():
 rows=list(csv.DictReader((base/'round1244/cycle/scores.csv').open()))
 scores={int(r['start']):float(r['peak']) for r in rows if (r['h'],r['kind'],r['b'],r['method'])==('0.25','ground','-0.02','positive')}
 start('When did the clocks drift most?')
 txt(480,177,'The background field dips by 2%, then recovers.',37,M,maxw=890)
 X=[165,375,585,795]
 for i,(x,key,label) in enumerate(zip(X,[112,224,368,480],['Falling','Steady','Rising','Restored'])):
  h=scores[key];color=C if h<500 else A
  txt(x,337,label,37,W)
  y=693-.36*h
  rect(x-57,y,x+57,693,color,r=10)
  txt(x,y-26,str(round(h)),38,color)
  def smooth(u):return u**3*(10-15*u+6*u*u)
  path([(x-105+210*t,234+54*[smooth(t),1,1-smooth(t),0][i]) for t in np.linspace(0,1,41)],M,6)
 line(61,694,899,694,D,4)
 for i in range(65,900,22):
  if all(abs(i+5-x)>52 for x in X[:3]):line(i,513,i+10,513,W,4)
 txt(480,746,'Largest rate error in parts per million',38,M)
 end('Only after the field returned to normal\ndid the error exceed our limit of 500.')
 save('cycle')
if __name__=='__main__':cycle();retention()
