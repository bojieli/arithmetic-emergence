import csv,numpy as np
from pathlib import Path
rows=list(csv.DictReader(open('windows.csv')))
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 610"><rect width="1040" height="610" fill="#fff"/>']
def label(x,y,t,size=16,c='#213248',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="{bold}" fill="{c}" font-size="{size}" text-anchor="{anc}">{t}</text>')
label(46,51,'A short record can work at one start time and fail at another',27,bold=700)
label(46,87,'Share of start times at which all five blind pairs passed both error limits',18)
label(46,140,'Scalar observable',16,bold=700)
for i,n in enumerate([3,4,8,16,32,64,128,256]):
 x=320+84*i;label(x,140,str(n),17,bold=700,anc='middle')
 for j,(k,r,name) in enumerate([('variance','20','Variance at r20'),('variance','both','Variance at both radii'),('intensity','20','Carrier intensity at r20'),('intensity','both','Intensity at both radii'),('raw','both','One counter, both radii')]):
    y=180+59*j
    if i==0:label(46,y+6,name,17)
    z=next(float(row['all_pass']) for row in rows if row['kind']==k and row['radius']==r and row['order']=='1' and int(row['n'])==n)
    color='#' + ''.join(f'{int(a):02x}' for a in (np.array([239,244,246])*(1-z)+z*np.array([5,101,108])))
    out.append(f'<rect x="{x-40}" y="{y-27}" width="80" height="54" rx="4" fill="{color}"/>')
    label(x,y+6,('100%' if z==1 else f'{z*100:.1f}%'),16,'#fff' if z>.58 else '#22344a',600,'middle')
label(636,489,'Consecutive measurement times',17,bold=600,anc='middle')
label(46,532,'First differences on sliding windows in t400…1080. The two radii are 20 and 40.',16)
label(46,565,'Overlapping windows reuse the same five pairs. This retrospective check measures start-time sensitivity.',16)
Path('windows.svg').write_text(''.join(out)+'</svg>')
