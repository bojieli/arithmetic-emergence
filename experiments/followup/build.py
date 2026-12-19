from pathlib import Path as P
import os,subprocess as sp,hashlib,zipfile
os.chdir(P(__file__).parent)
css='''<style>body{background:#fffdf8;color:#203245;font:18px/1.6 Georgia,serif;margin:auto;padding:5vw;max-width:790px}h1,h2,h3{color:#075c5b;line-height:1.15}h1{border-top:1px solid #acc6c5;padding-top:1em;margin-top:2em;font-size:1.85em}h1.title{margin:0;border:0;padding:0;font-size:2.4em}header{text-align:left}a{color:#056865}table,pre{display:block;overflow:auto;font:15px/1.5 system-ui}td,th{padding:6px;border-bottom:1px solid #ccc}pre{white-space:pre-wrap}math[display=block]{display:block;overflow:auto}</style>'''
names=['time','space','distance','dimension','energy','particle','gravity','light','joint','robust','single','algebra']
folders=['round2','round3','round4','round5']
data=P('overview.md').read_text()
for key in names:
    for f in folders:
        p=P('..')/f/key/'report.md'
        if p.exists():data+='\n\n'+p.read_text().replace('# ', '# '+f.replace('round','Round ')+' · ',1)
data+='\n\n'+P('../probe-tests/README.md').read_text()
out=sp.check_output(['pandoc','-s','-f','markdown+tex_math_single_backslash','-t','html5','--toc','--toc-depth=1','--math-method=mathml'],input=data,text=True)
P('research.html').write_text(out.replace('</head>',css+'</head>'))
with zipfile.ZipFile('../followup.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    manifest=''
    for d in folders+['probe-tests','followup']:
        for f in sorted((P('..')/d).rglob('*')):
            if f.suffix in ('.cpp','.json','.md','.html','.py','.txt','.csv','.sh','.png','.svg'):
                rel=str(f.relative_to('..'))
                z.write(f,rel)
                manifest+=hashlib.sha256(f.read_bytes()).hexdigest()+'  '+rel+'\n'
    z.writestr('SHA256SUMS',manifest)
