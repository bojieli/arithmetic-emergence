from pathlib import Path
import os,subprocess as sp,json,zipfile,hashlib
os.chdir(Path(__file__).parent)
P=Path
teal='#00786f';ink='#173352';red='#b04624';grey='#526476'
def label(x,y,s,c=ink,size=24,align='start',bold=400):
    data.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial" font-weight="{bold}" font-size="{size}" text-anchor="{align}">{s}</text>')
def line(points,c=ink,w=3):
    data.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in points)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
def start(title,h):
    global data
    data=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{h}" viewBox="0 0 1100 {h}"><rect width="1100" height="{h}" fill="#f1f5f6"/>']
    label(36,49,title,size=32,bold=700)
def end(name):
    P(name+'.svg').write_text(''.join(data)+'</svg>')
    for ext in ['pdf','png']:
        sp.run(['rsvg-convert','-f',ext,'-w','1600','-o',name+'.'+ext,name+'.svg'],check=True)
start('The path closes in the plane. The third reading changes.',340)
for i in range(3):
    for j in range(2):
        data.append(f'<rect x="{105+i*96}" y="{99+j*96}" width="94" height="94" fill="#c0e5df"/>')
        label(151+i*96,157+j*96,'1',teal,29,'middle',700)
line([(105,291),(393,291),(393,99),(105,99),(105,291)],teal,5)
for x,y,a in [(250,291,0),(393,195,-90),(250,99,180),(105,195,90)]:
    data.append(f'<path transform="translate({x} {y}) rotate({a})" d="M-12 -10 L12 0 L-12 10 Z" fill="{teal}"/>')
label(245,326,'3 steps',grey,22,'middle')
label(412,200,'2 steps',grey,22)
for i,(k,d) in enumerate([('Start','(0, 0, 0)'),('East','(3, 0, 0)'),('North','(3, 2, 6)'),('West','(0, 2, 6)'),('South','(0, 0, 6)')]):
    label(600,111+i*49,k,grey,28)
    label(825,111+i*49,d,red if i>=2 else ink,30,bold=700)
end('loop')
for name,title,labels,ticks,curves in [
('dimension','Volume dimension as we double the travel budget','Radius before doubling',[2,4,8,16,32,64,128],[('full','Unlimited area',teal),('euclidean','Cubic grid',ink),('m64','64 area values',red)]),
('packet','Share of squared displacement in the best five-site region','Tick',[1,8,16,24,32,40,48],[('V9_neighbor0','Added force',red),('V0_neighbor0','Free wave',teal)])]:
    start(title,436)
    dim=name=='dimension'
    def ypos(y):return 335-(y-1.75)*105 if dim else 335-y*240
    for j in ([2,3,4] if dim else [0,.25,.5,.75,1]):
        label(85,ypos(j)+7,str(j) if dim else f'{j:.0%}',grey,21,'end')
        line([(100,ypos(j)),(835,ypos(j))],'#c6d2d8',2)
    def xp(i):return 105+720*(ticks.index(i)/6 if dim else (i-1)/47)
    for i in ticks:label(xp(i),372,str(i),grey,21,'middle')
    label(462,412,labels,grey,23,'middle')
    a=json.loads(P('audit.json').read_text())
    p=json.loads(P('particle/particle.json').read_text())
    for k,l,c in curves:
        if dim:
            v=a['euclidean'] if k=='euclidean' else a['summary'][k]['scales']
            pts=[(xp(i),ypos(v[str(i)])) for i in ticks]
        else:pts=[(xp(row['tick']),ypos(row['best_r1'])) for row in p['traces'][k]]
        line(pts,c,5)
        for x,y in pts[::1 if dim else 47]:data.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
        label(850,pts[-1][1]+7,l,c,25,bold=700)
    end(name)
files=['notes.md','continuum/continuum.md','distance/distance.md','spectral/spectral.md','alternative/alternative.md','maxwell/report.md','energy/energy.md','particle/particle.md','gravity/report.md','gravity/curvature.md']
P('methods.md').write_text('---\ntitle: "Derivations, controls and reproduction"\n---\n\n'+'\n\n'.join(P(f).read_text() for f in files))
sp.run(['pandoc','article.md','--pdf-engine=xelatex','-V','geometry:margin=22mm','-V','papersize=a4','-V','fontsize=11pt','-V','colorlinks=true','-V','urlcolor=teal','-V','mainfont=STIX Two Text','-o','article.pdf'],check=True)
css="""<style>html{background:#fcfcf9;color:#203249}body{margin:auto;padding:5vw;font:19px/1.62 Georgia,serif;max-width:760px}header{text-align:left}h1,h2,h3{line-height:1.14;color:#0b5754}h1{padding-top:1em;border-top:1px solid #b7ccc9;font-size:1.8em}h1.title{border:0;padding:0;font-size:2.4em;margin:0}.subtitle{font-size:1.3em}a{color:#006962}table,pre{display:block;overflow:auto;font:15px/1.5 system-ui}td,th{padding:6px;border-bottom:1px solid #ccc}pre{white-space:pre-wrap}math[display=block]{display:block;overflow:auto}img{width:100%}</style>"""
for k in ['article','methods']:
    s=P(k+'.md').read_text()
    for n in ['loop','dimension','packet']:s=s.replace(n+'.pdf',n+'.svg')
    doc=sp.check_output(['pandoc','-f','markdown+tex_math_single_backslash','-s','--math-method=mathml','-t','html5','--embed-resources']+(['--toc','--toc-depth=1'] if k=='methods' else []),input=s,text=True)
    P(k+'.html').write_text(doc.replace('</head>',css+'</head>'))
with zipfile.ZipFile('../emergence.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    total=''
    for f in sorted(P('.').rglob('*')):
        if f.suffix in ['.md','.pdf','.html','.py','.cpp','.csv','.json','.svg','.png','.txt'] and f.name!='conjecture.md':
            z.write(f,'emergence/'+str(f))
            total+=hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n'
    z.writestr('emergence/SHA256SUMS',total)
