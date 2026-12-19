from canvas import *
from discovery import symmetry
def reversal():
 start(20,'Prediction','Reverse the mismatch. Does the drift reverse?','One pair at the outer sensor. Dots show every 20th reading. The test used all readings and all six pairs.')
 def history(folder):
  data=[]
  for s in ['1.25','1.5']:
   def phase(e):
    a=np.loadtxt(ROOT/folder/f'phase-{s}-.0625-{e}.txt')
    return np.unwrap(np.arctan2(a[:,10:13:2],a[:,9:12:2]),axis=0)
   p=phase('0');q=phase('.08')-p
   data.append((q[1260:2301]-q[500])*200/(p[500]-p[100]))
  return np.column_stack(data)
 ref=history('round1820/one.0625')
 lo=history('round1821/0.9_.0625')-ref;hi=history('round1821/1.1_.0625')-ref
 # Compare the first rhythm of each of the two clocks, tracked at y=10.
 x=np.arange(630,1150.1,.5);y=(hi[:,0]-hi[:,2])*1000;pred=(lo[:,2]-lo[:,0])*1000
 top=math.ceil(max(abs(y).max(),abs(pred).max()))
 print('reversal',top,y.min(),y.max())
 X,Y=axes((630,1150),(-top,top),[630,760,890,1020,1150],[-top,0,top],'Change in timing gap  /  thousandths',(134,260,1314,604))
 legend(790,193,C,'Prediction');circle(1088,193,9,A);label(1110,193,'Measured',A,31)
 trace(X,Y,x,pred,C,False,4)
 for u,v in zip(X(x[::20]),Y(y[::20])):circle(u,v,7,A,BG,1)
 label(720,685,'Simulation time',M,30,'mm')
 save('reversal')
def inverse():
 start(22,'Gravity','How quickly does attraction weaken?','Dots show the seven runs. The two lines nearly coincide over the distances tested.')
 x,y=np.loadtxt(VIS/'gravity/acceleration.csv',delimiter=',',skiprows=1).T
 p,b=np.polyfit(np.log(x),np.log(y),1)
 assert round(-p,3)==2.016
 X,Y=axes((200,320),(6,18),list(map(int,x)),[6,8,10,12,15,18],'Relative acceleration  /  millionths',(157,246,930,606),True,True)
 r=np.geomspace(200,320,200)
 trace(X,Y,r,np.exp(b)*r**p,C,False,8)
 yy=2*.712768189823743**3*.8879636367810232e6/r**2
 for j in range(0,len(r)-4,9):line(X(r[j]),Y(yy[j]),X(r[j+4]),Y(yy[j+4]),A,4)
 for u,v in zip(X(x),Y(y)):circle(u,v,11,BG,W,5)
 label(535,682,'Initial separation',M,30,'mm')
 for j,(c,t,z) in enumerate([(C,'Fitted exponent','2.016'),(A,'Inverse square','2.000')]):
  a=283+190*j
  if j:line(1028,a,1052,a,c,5);line(1065,a,1089,a,c,5)
  else:line(1028,a,1089,a,c,6)
  label(1110,a,t,c,32);label(1028,a+74,z,W,63)
 save('inverse')
def memory():
 start(24,'Dimensions','Where can a wave store a readable bit?','Both spin directions must pass. The initial size matters in four dimensions.')
 d=[r for name in ('fine','final') for r in read(ROOT/f'round1091/memory/{name}/scores.csv') if r['floor']=='fixed' and r['window']=='30000']
 for j,(s,c) in enumerate([('0',C),('1',A)]):
  x=386+659*j
  for m in np.arange(0,5.25,.04):
   theta=lambda a:(x+81*cos(a),303+(1-2*j)*81*sin(a))
   line(*theta(m),*theta(m+.04),shade(BG,c,.25+.75*m/5.3),9)
  arrow(*theta(5.24),*theta(5.65),c,8,22);label(x,303,s,W,68,'mm')
 for j in range(4):
  x=544+225*j;label(x,455,f'{j+2}D',M,35,'mm')
  for k,mode in enumerate(('peak','rms')):
   rows=[r for r in d if int(r['d'])==j+2 and r['mode']==mode]
   assert len(rows)==2
   ok=all(int(r['correct'])>=96 and int(r['opposite'])==0 and int(r['write']) for r in rows)
   col=C if ok else R;y=540+102*k
   if not j:label(97,y,['Fixed width','Matched size'][k],W,36)
   rect(x-105,y-44,x+105,y+44,shade(BG,col,.15),r=11)
   label(x,y,'Pass' if ok else 'Fail',col,35,'mm')
 save('memory')
def observer():
 start(25,'Observers','Do successful detectors need equal wave speeds?','Each dot is a medium. The dashed line marks 90% accuracy. Dots can overlap.')
 data=read(ROOT/'round1095/selection/joined.csv')[8:40]
 fam=dict(zip(['balanced','unbiased','slab','cycle'],[C,V,R,A]))
 for i,(name,c) in enumerate(fam.items()):
  x=210+289*i;circle(x,200,9,c);label(x+23,200,name.capitalize(),c,29)
 for k,key in enumerate(['acc','halfNoise']):
  l=134+682*k
  X,Y=axes((0,15),(68,100),[(i,f'{i}%') for i in [0,5,10,15]],[(i,f'{i}%') for i in range(70,101,10)],' ',(l,312,l+521,593),sz=27)
  passed=sum(float(r[key])>=.9 for r in data)
  assert passed==[0,13][k]
  label(l,266,['Original noise','Half the noise'][k],W,34)
  label(l+521,266,f'{passed} of 32 pass',M,29,'rm')
  dashed(l,Y(90),l+521,Y(90),W,2)
  for r in data:circle(X(100*float(r['gap_check'])),Y(100*float(r[key])),8,None,fam[r['family']],3)
 label(720,684,'Horizontal   Speed gap                Vertical   Detector accuracy',M,30,'mm')
 save('observer')
if __name__=='__main__':run([symmetry,reversal,inverse,memory,observer])
