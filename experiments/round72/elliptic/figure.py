from run import *
def main():
 x=json.loads(Path('results.json').read_text())
 p=['<svg xmlns="http://www.w3.org/2000/svg" width="1190" height="638" viewBox="0 0 1190 638"><rect width="1190" height="638" fill="#fcfbf5"/>']
 def text(x,y,s,size=19,w=400,c='#172f3d',anchor='start'):
  p.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" font-family="Arial,Helvetica,sans-serif" fill="{c}" text-anchor="{anchor}">{s}</text>')
 def line(x,y,u,v,t=1,c='#b7bfb9'):
  p.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{t}"/>')
 def pulse(x,y,w,h,col,vert):
  p.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{col}" opacity=".16" stroke="{col}" stroke-width="5"/>')
  if vert:line(x,y-41,x,y+41,4,col)
  else:line(x-41,y,x+41,y,4,col)
 text(35,52,'Which changes affect the clock signal?',36,700)
 text(35,90,'Each comparison holds the reported energy, initial velocity and center field fixed.',21)
 text(38,146,'Changes to the launch and readout',21,600)
 text(593,146,'Maximum tag phase difference in radians',21,600)
 for i,(key,s,sub) in enumerate([('shape','Change the envelope','Circle to ellipse'),('swap','Swap the two widths','Keep the pilot and detector fixed'),('rotated','Rotate the complete system','Rotate the pilot and detector too')]):
  y=220+132*i
  pulse(85,y,37 if i==0 else 48,37 if i==0 else 31,'#1d635e',False)
  pulse(212,y,48 if i==0 else 31,31 if i==0 else 48,'#9a3b1f',i==2)
  text(149,y+6,'→',21,600,anchor='middle')
  text(289,y-4,s,20,600)
  text(289,y+22,sub,17)
  for j,q in enumerate([a for a in x['pairs'] if a['label']==key]):
   v=q['peaks']['tag']['peak_angle']
   a=y-13+36*j
   text(598,a+6,f'Group {j+1}',17)
   line(695,a,695+v*min(1050,340/max(r["peaks"]["tag"]["peak_angle"] for r in x["pairs"])),a,14,'#226b82' if j==0 else '#13866e')
   text(1055,a+6,f'{v:.4f}' if v>1e-5 else f'{v:.1e}',18,600)
 text(36,573,'Solid lines inside each shape show the pilot and detector axis. A full rotation also permutes the internal copies.',18)
 text(36,607,'Each maximum covers four written angles and all 601 readout times. Bar lengths use the same linear scale.',18)
 Path('shape.svg').write_text('\n'.join(p+['</svg>'])+'\n')
if __name__=='__main__':main()
