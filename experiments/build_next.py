import csv,os,subprocess,zipfile,pathlib,html,hashlib
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def read(p):return Path(p).read_text()
def rows(p):
    with open(p) as f:return list(csv.DictReader(f))
def graph(series,xt,yt,caption):
    def X(x):return 60+646*(x-min(xt))/(max(xt)-min(xt))
    def Y(y):return 265-210*(y-min(yt))/(max(yt)-min(yt))
    out=['<figure><svg viewBox="0 0 750 312" role="img" aria-label="'+html.escape(caption)+'" xmlns="http://www.w3.org/2000/svg">']
    for y in yt:
        out.append(f'<path d="M60 {Y(y)}H706" stroke="#d5dfdc"/><text x="48" y="{Y(y)+5}" text-anchor="end">{y}</text>')
    for x in xt:out.append(f'<text x="{X(x)}" y="292" text-anchor="middle">{x}</text>')
    for i,(name,parts) in enumerate(series):
        color=['#06716b','#b33c16'][i]
        out.append(f'<text x="{60+310*i}" y="28" fill="{color}" font-weight="bold">{name}</text>')
        for points in parts:
            out.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" points="'+' '.join(f'{X(x):.3f},{Y(y):.3f}' for x,y in points)+'"/>')
            if len(points)<20:
                for x,y in points:out.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="{color}"/>')
    return ''.join(out)+'</svg><figcaption>'+html.escape(caption)+'</figcaption></figure>'
d=rows('next/dual/width.csv')
parts=[[]]
for r in d:
    if not r['winding']:parts.append([])
    else:parts[-1].append((float(r['width']),float(r['winding'])))
dual=graph([('Area', [[(float(r['width']),float(r['area'])) for r in d]]),('Clockwise winding',parts)],[2,2.5,3,3.5,4],[8,10,12,14,16],'Rectangle width varies at fixed height 4. Winding is undefined at widths 2.5 and 3.5 where the path crosses defects.')
p=[r for r in rows('pump/pump.csv') if r['group']=='gap']
gap=graph([('Integrated current Q', [[(float(r['offset']),float(r['Q'])) for r in p]]),('Degree prediction', [[(0,1),(.99,1)],[(1.01,0),(1.5,0)]])],[0,.25,.5,.75,1,1.25,1.5],[0,.25,.5,.75,1],'Drive offset on the horizontal axis. At period 160 the finite-speed result varies smoothly across the gap closing. Lines connect sampled currents.')
chapters=['next/intro.md','next/dual/report.md','next/shears/report.md','next/area/report.md','pump/report.md']+['next/'+c+'/report.md' for c in ['transport','static','noise','thermal','memory']]+['next/audit/audit.md']
body=[]
for i,f in enumerate(chapters):
    s=read(f)
    if f=='pump/report.md':s='# Can a physical cycle write an integer?\n'+s.split('---',2)[2]
    s=s.replace('∣','|')
    h,sep,b=s.partition('\n')
    body.append('# '+str(i+1)+'. '+h[2:]+'\n\n*Source file*  '+chr(96)+f+chr(96)+'\n\n'+b)
doc=subprocess.run(['pandoc','-f','markdown','-t','html5','--math-method=mathml','-s','--toc','--toc-depth=1','-M','title=Numbers, transformations and topology','-M','subtitle=When does physical evolution produce a readable integer?'],input='\n\n'.join(body),capture_output=True,text=True,check=True)
if doc.stderr:print(doc.stderr[:1500])
css="""<style>html{background:#fafbf8;color:#1b3043}body{max-width:860px;padding:4vw;font:17px/1.65 system-ui}h1,h2,h3{line-height:1.23;text-align:left}h1{font-size:1.7em;color:#075954;margin-top:2.1em;padding-top:.7em;border-top:1px solid #a8bebb}h1.title{font-size:2.25em;margin-top:0}header{text-align:left;margin-bottom:1.5em}nav ul{list-style:none;padding:0}nav li{padding:.18em 0}a{color:#056665}pre,table,math[display=block]{overflow:auto}table{display:block;font-size:95%}td,th{border-bottom:1px solid #c6d6d1;padding:.4em}figure{margin:1.2em 0;padding:1em;background:white;border-radius:12px}svg{width:100%;font-size:16px}figcaption{font-size:90%;color:#495969}code{overflow-wrap:anywhere}@media print{h1:not(.title){break-before:page}figure,table{break-inside:avoid}}</style>"""
s=doc.stdout.replace('</head>',css+'</head>').replace('<p>DUALFIGURE</p>',dual).replace('<p>PLOTINSERT</p>',gap)
assert s.count('<figure>')==2 and s.count('<h1')==12 and 'INSERT' not in s
Path('findings.html').write_text(s)
files=[Path(p) for p in ['verify_next.py','build_next.py','findings.html']]+[p for folder in ['next','pump'] for p in sorted(Path(folder).rglob('*')) if p.suffix in ['.py','.md','.cpp','.json','.csv','.txt']]
with zipfile.ZipFile('../physical-arithmetic.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(f)
    z.writestr('SHA256SUMS',''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n' for f in files))
print(len(files),'files')
