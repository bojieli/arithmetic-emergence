from pathlib import Path
import json
rows=json.loads(Path('results.json').read_text())
rows=[r for r in rows if r['t']==40]
assert len(rows)==36
ink='#102d40';white='#f9fcff';pale='#bfdbe4';aqua='#70e3bc';orange='#ffac76';line='#345367'
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="750" viewBox="0 0 1200 750" role="img" aria-label="Every product was correct. The raw gradient passed no test. Applying the same short average along every axis restored all 225 simultaneous measurements.">']
def rect(x,y,w,h,c,r=0):parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>')
def txt(x,y,s,size=24,c=white,anchor='start',bold=False):
 weight='700' if bold else '400'
 parts.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}" text-anchor="{anchor}">{s}</text>')
rect(0,0,1200,750,ink,24)
txt(44,63,'Can one field reveal a product and a gradient?',43,white,bold=True)
txt(44,109,'All 225 products were correct. Only the gradient detector changed below.',28,pale)
txt(44,173,'Local averaging',23,pale,bold=True)
txt(405,173,'Both measurements passed',23,pale,bold=True)
txt(1150,173,'Worst RMS error',23,pale,'end',True)
rect(44,192,1112,2,line)
for j,(label,method) in enumerate((('None','raw'),('Across x','x'),('Across w','w'),('Across all three axes','tensor'))):
 group=[r for r in rows if r['method']==method]
 hit=sum(r['main'][2] for r in group)
 assert sum(r['main'][0] for r in group)==225
 assert sum(r['control'][0] for r in group)==99
 peak=100*max(r['main'][3] for r in group)
 y=240+j*71
 color=aqua if hit==225 else orange
 txt(44,y,label,28)
 rect(405,y-22,408,23,line,6)
 rect(405,y-22,max(2,408*hit/225),23,color,6)
 txt(970,y,str(hit)+' / 225',27,color,'end',True)
 txt(1150,y,(f'{peak:.3f}' if peak<1 else f'{peak:.1f}')+'%',27,color,'end',True)
rect(44,488,1112,2,line)
txt(44,534,'The detector averages three sites along each selected axis.',27,white)
for x,w in ((127,1),(237,2),(347,1)):
 parts.append(f'<circle cx="{x}" cy="609" r="{23+w*7}" fill="{aqua}" fill-opacity="{.40+.28*w}"/>')
 txt(x,618,str(w)+"/4",27,ink,'middle',True)
txt(445,592,'The A input changes sign along w.',27,aqua,bold=True)
txt(445,631,'This average cancels a purely alternating signal.',26,pale)
txt(44,690,'Pass requires a correct product and gradient RMS error below 2% in both distance bands.',24,pale)
txt(44,725,'The 99 missing-input controls stayed silent. Results are from simulated waves.',24,pale)
Path('joint.svg').write_text(''.join(parts)+'</svg>')
