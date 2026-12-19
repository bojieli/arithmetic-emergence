import csv,numpy as np
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 705"><rect width="1050" height="705" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1,dash=''):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,rad):
 out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
a,b,c='#076f78','#b14d17','#665293'
rows=[x for x in csv.DictReader(open('compatibility.csv')) if x['mode']=='direct']
groups=['R563/D260','R566/D260','R572/D290','R566/D300','R579']
labels=['R563 · 260','R566 · 260','R572 · 290','R566 · 300','R579 · hidden']
label(44,52,'Could the best-fitting distance still be wrong?',29,bold=700)
label(44,87,'Residuals after allowing the wave amplitudes to vary freely within each linear response model',17)
dot(61,129,a,6);label(77,135,'Compatible with winning model',16)
dot(375,129,b,6);label(390,135,'Outside compatibility radius',16)
line(669,129,697,129,c,3,'5 4');label(710,135,'Half-separation cutoff',16)
x=lambda r:209+148*r
y=lambda g:225+73*g
for r in range(6):
 line(x(r),181,x(r),571)
 label(x(r),600,str(r),16,anc='middle')
for g,group in enumerate(groups):
 label(184,y(g)+4,labels[g],17,bold=600,anc='end')
 sub=[r for r in rows if r['id']==group]
 for j,r in enumerate(sub):
    k=float(r['fit'])*1e6;cut=float(r['modeledHalfSeparation'])*1e6
    Y=y(g)+(j-2)*11
    dot(x(k),Y,a if int(r['accepted']) else b,4.5)
    line(x(cut),Y-4,x(cut),Y+4,c,2.7)
label(566,644,'RMS residual × 10⁶',18,anc='middle')
label(44,682,'Five cases per group. Candidate distances are 260, 280 and 290. The 300 cases test an omitted distance.',16)
out.append('</svg>')
Path('compatibility.svg').write_text(''.join(out))
