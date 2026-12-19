from pathlib import Path as P
import os,subprocess as sp,json,zipfile,hashlib
os.chdir(P(__file__).parent)
cases=json.loads(P('null/results.json').read_text())['pulses']
a,b=(x[-1] for x in cases)
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="528" viewBox="0 0 1200 528"><rect width="1200" height="528" fill="#edf3f4"/>']
def text(x,y,s,size=26,c='#17344b',w=400):
    v.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="Arial" font-weight="{w}">{s}</text>')
text(36,58,'Nearly equal arrivals, different elapsed times',39,w=700)
text(36,104,'Same initial energy at every site   /   Finest grid   /   Model time units',25,'#415569')
for i,(key,title) in enumerate([('W','Wave peak at the receiver'),('clock','Time recorded by the central clock')]):
    y=163+181*i
    text(36,y,title,29,w=700)
    for j,(case,label,c) in enumerate([(a,'Same signs','#00776c'),(b,'Opposite signs','#aa432a')]):
        val=case[key];yy=y+48+47*j
        text(36,yy,label,24,c,600)
        v.append(f'<rect x="246" y="{yy-23}" width="{val*42}" height="26" fill="{c}"/>')
        text(1010,yy,f'{val:.5f}',26,c,700)
text(36,504,'Both bars start at zero. The clock runs for 18 coordinate time units.',23,'#415569')
P('signals.svg').write_text(''.join(v)+'</svg>')
sp.run(['rsvg-convert','-w','1600','-o','signals.png','signals.svg'],check=True)
names=['integrated','source','null','feedback','clocks','bridge','gauge','dimension','motion','collisions','primes']
css='''<style>body{background:#fffefa;color:#1e3345;font:18px/1.6 Georgia,serif;margin:auto;padding:5vw;max-width:790px}img{width:100%}h1,h2,h3{color:#075c5b;line-height:1.15}h1{border-top:1px solid #acc6c5;padding-top:1em;margin-top:2em;font-size:1.85em}h1.title{margin:0;border:0;padding:0;font-size:2.4em}header{text-align:left}a{color:#056865}table,pre{display:block;overflow:auto;font:15px/1.5 system-ui}td,th{padding:6px;border-bottom:1px solid #ccc}pre{white-space:pre-wrap}math[display=block]{display:block;overflow:auto}</style>'''
article=P('overview.md').read_text()
reports=''.join('\n\n'+(P(n)/'report.md').read_text() for n in names)
for stem,doc in [('article',article.split('# How to check')[0]),('research',article+reports)]:
    out=sp.check_output(['pandoc','-s','-f','markdown+tex_math_single_backslash','-t','html5','--embed-resources','--math-method=mathml']+(['--toc','--toc-depth=1'] if stem=='research' else []),input=doc,text=True)
    P(stem+'.html').write_text(out.replace('</head>',css+'</head>'))
with zipfile.ZipFile('../round6.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    manifest=''
    for f in sorted(P('.').rglob('*')):
        if f.suffix in ('.cpp','.json','.md','.html','.py','.txt','.png','.svg'):
            z.write(f,'round6/'+str(f))
            manifest+=hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n'
    z.writestr('round6/SHA256SUMS',manifest)
