from pathlib import Path
import json,xml.etree.ElementTree as ET
def read(key):return json.loads(Path(key+'.json').read_text())
low,high='lower','equalE'
colors={low:'#b33e21',high:'#006b68'}
curves={}
for key in colors:
 d=read(key)['snapshots']
 time=read(key+'-time')['windows']
 curves[key]=dict(size=[(0.,1.)]+[(int(k)*.2-.2,v['full']['r_last']/v['full']['r0']) for k,v in d.items() if int(k)<=320],error=[(.2*r['t'],100*r['inward']) for r in time])
z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720"><rect width="1280" height="720" fill="#fff"/><g font-family="Arial, sans-serif" fill="#18283b">']
def text(x,y,label,size=19,bold=False,anchor='start',color='#18283b'):
 z.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{700 if bold else 400}">{label}</text>')
def line(x,y,u,v,color,width=1,dash=''):
 z.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')
text(60,66,'Two packets with the same initial energy spread at different rates',32,True)
text(60,105,'Both generate a scalar field. The slower packet stays closer to the static point prediction.',22)
for i,k in enumerate(colors):
 left=65+350*i
 line(left,152,left+46,152,colors[k],5)
 text(left+60,159,['Lower band','Upper band'][i],21,True,color=colors[k])
for i,(key,label,tmin,tmax,xticks,ymin,ymax,yticks) in enumerate([
 ('size','RMS radius / initial radius',0,64,[0,16,32,48,64],.9,2.6,[1,1.5,2,2.5]),
 ('error','Gradient RMS error (%)',48,64,[48,52,56,60,64],0,30,[0,5,10,15,20,25,30])]):
 left=110+610*i
 text(left,222,label,23,True)
 X=lambda t:left+485*(t-tmin)/(tmax-tmin)
 Y=lambda y:527-278*(y-ymin)/(ymax-ymin)
 for y in yticks:
  line(left,Y(y),left+485,Y(y),'#d6dfe7')
  text(left-15,Y(y)+6,str(y),18,anchor='end')
 for x in xticks:
  line(X(x),527,X(x),535,'#425a70')
  text(X(x),559,str(x),18,anchor='middle')
 line(left,249,left,527,'#425a70')
 line(left,527,left+485,527,'#425a70')
 line(left,Y([1.1,10][i]),left+485,Y([1.1,10][i]),'#364c60',2,'6 5')
 for k,col in colors.items():
  pts=' '.join(f'{X(t):.3f},{Y(y):.3f}' for t,y in curves[k][key])
  z.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/>')
 text(left+243,594,'Simulation time',19,anchor='middle')
text(60,650,'Dashed lines indicate 10% growth and 10% RMS error. The right panel uses all 81 overlapping windows.',19)
text(60,686,'The uncoupled packets spread at the same rates to the displayed precision. These runs do not establish binding.',19)
z.append('</g></svg>')
out='\n'.join(z)
ET.fromstring(out)
Path('branch.svg').write_text(out)
