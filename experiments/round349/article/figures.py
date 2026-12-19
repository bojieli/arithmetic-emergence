from pathlib import Path
import json,math
def svg(name,head,sub,draw):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 455" font-family="Arial" fill="#123547"><rect width="1000" height="455" rx="18" fill="#f2f7f8"/>']
 def label(x,y,t,size=22,c='#123547',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(34,46,head,31,weight=700);label(34,83,sub,21)
 draw(label,s);Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
teal='#006f69';orange='#ad441e'
def bars(name,title,subtitle,names,values,units,foot,log=False):
 def draw(label,s):
  for i,(key,v,t) in enumerate(zip(names,values,units)):
   y=145+66*i
   c=teal if i%2==0 else orange
   label(36,y,key,22)
   x=345
   w=410*((math.log10(v)+13)/12 if log else v/max(values))
   s.append(f'<rect x="{x}" y="{y-22}" width="{w}" height="27" rx="5" fill="{c}"/>')
   label(x+w+12,y,t,21,c,weight=700)
  label(36,425,foot,19)
 svg(name,title,subtitle,draw)
bars('dimension','What changes when the pulse lasts twice as long?','Predicted ratio of damping coefficients for a slow point source.', ['Two large dimensions','Three','Four','Five'],[2,1,.5,.25],['× 2','× 1','× 0.5','× 0.25'],'Only the three-dimensional coefficient approaches a nonzero constant.')
bars('gravity','A conservation test for gravitational radiation','Median relative residual at refinement 32. Each equal length represents a factor of ten.', ['Mass response omitted','Mass response included','Opposite sign','Trace term omitted'],[.00413,8.42e-12,.00830,.001116],['0.00413','8.42 × 10⁻¹²','0.00830','0.001116'],'Logarithmic scale from 10⁻¹³. Smaller residuals indicate better cancellation.',True)
bars('reversal','How accurately did the matter wave return?','Error in the complex wave after removing a common phase. Smaller is better.', ['Reverse both fields','Reverse matter alone','Also reverse inner field','Alter distant radiation'],[2.52e-10,2.87,2.117,6.85],['below 10⁻⁹%','2.87%','2.12%','6.85%'],'Last case reverses both fields, then rotates two exterior velocity components.')
def order(label,s):
 for i,p in enumerate([[0,1,2,3],[0,1,1,2],[0,0,1,1]]):
  y=154+85*i;label(40,y+8,'Site '+str(1+i),23)
  for j in range(4):
   x=210+j*185
   s.append(f'<rect x="{x}" y="{y-28}" width="152" height="57" rx="9" fill="{teal if j!=2 else orange}"/>')
   label(x+76,y+8,'Stage '+str(p[j]),22,'white','middle')
 label(34,417,'Neighboring sites stay within one stage. Each column shows a possible snapshot.',20)
svg('order','Different sites can advance at different times','Three sites in a line. Read each row from left to right.',order)
def leak(label,s):
 rows=Path('../../round352/lifetime/short.log').read_text().splitlines()
 for i,key in enumerate(['Q0.01_1','Q0.005_1','F0.01_1','F0.005_1']):
  j=next(j for j,r in enumerate(rows) if r.startswith(key+' '))
  val=float(rows[j+1].split()[1])
  y=148+65*i
  label(34,y,('Coarse' if i<2 else 'Fine')+' grid, A ≈ '+key[1:-2],22)
  w=460*val/5.6e-14
  s.append(f'<rect x="334" y="{y-20}" width="{w}" height="23" rx="3" fill="{teal if i%2==0 else orange}"/>')
  label(350+w,y,f'{val*1e15:.3g}',21,weight=700)
 label(34,427,'Local energy current in model units × 10¹⁵. Both grids use the same detector and interval.',20)
svg('leakage','Halving the oscillation sharply reduces matter loss','Measured outward matter power compared across two grids.',leak)
