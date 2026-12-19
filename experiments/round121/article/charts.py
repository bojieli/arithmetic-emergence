from pathlib import Path
import ast
def chart(name,title,sub,labels,ys,scale,fmt,legend):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 430" font-family="Arial" fill="#15384a"><rect width="1000" height="430" fill="#f2f7f8" rx="20"/>']
 def label(x,y,t,size=21,c='#15384a',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(36,47,title,31,weight=700);label(36,83,sub,22)
 for j,v in enumerate(scale):
  y=326-192*j/(len(scale)-1)
  label(95,y+7,fmt(v),20,a='end');s.append(f'<path stroke="#bfd0d5" d="M110 {y}H960"/>')
 xs=[138+790*i/(len(labels)-1) for i in range(len(labels))]
 for x,t in zip(xs,labels):label(x,361,t,20,a='middle')
 for j,(vs,c) in enumerate(zip(ys,['#007872','#b44019'])):
  pts=[(x,326-192*(v-scale[0])/(scale[-1]-scale[0])) for x,v in zip(xs,vs)]
  s.append('<polyline fill="none" stroke-width="4" stroke="'+c+'" points="'+' '.join(f'{x},{y}' for x,y in pts)+'"/>')
  for x,y in pts:s.append(f'<circle r="7" cx="{x}" cy="{y}" fill="{c}"/>')
  label(110+j*430,405,legend[j],22,c,weight=700)
 Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
bits=[int(l.split()[3]) for l in Path('../precision/run.log').read_text().splitlines()]
chart('bits','Smaller physical signals require finer measurements','First successful number of fractional bits at each scale ε',['1']+['1/'+str(2**i) for i in range(1,8)],[bits[:8],bits[8:]],range(30,43,3),str,['Read at time 0.8','Read at time 1.6'])
v={d:[] for d in ['8','16','32','64']}
for l in Path('../../round122/moving/run.log').read_text().splitlines():
 if l.split()[0] in v and l.split()[1] in ['1','2','5']:v[l.split()[0]].extend(ast.literal_eval('('+l.split('(')[-1]))
chart('speeds','Three wave types approach one limiting speed','Packet speed as a fraction of c across four directions at each scale ε',['1/'+d for d in v],[[f(row) for row in v.values()] for f in [max,min]],[.94,.96,.98,1],lambda x:f'{x:.2f}',['Fastest of 12 tests','Slowest of 12 tests'])
