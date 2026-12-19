from pathlib import Path
import sys,zipfile,os,hashlib,subprocess
D=Path(__file__).resolve().parent
os.chdir(D)
p=Path('paper.md').read_text()
p=p.replace('# 1. The right','LABHERE\n\n# 1. The right')
for key,f in zip('ABCDE',['integer.md','referee.md','probes.md','independent/note.md','replication.md']):
    p+='\n\n# Appendix '+key+' · '+Path(f).read_text()[2:]
Path('manuscript.md').write_text(p.replace('LABHERE',''))
s=subprocess.run(['pandoc','-s','-f','markdown','--math-method=mathml','--toc','--toc-depth=1','-t','html5'],input=p,text=True,capture_output=True,check=True)
if s.stderr:print(s.stderr[:900])
css="""<style>html{background:#f8faf8;color:#1e3142}body{font:17px/1.7 system-ui;max-width:850px;padding:4vw}h1,h2,h3{line-height:1.22;text-align:left}h1{color:#075e5b;font-size:1.72em;margin-top:2em;border-top:1px solid #aecac4;padding-top:.9em}h2{font-size:1.3em}h1.title{font-size:2.3em;border:0;margin-top:.4em}header{text-align:left;margin-bottom:1em}.subtitle{font-size:1.2em}nav ul{list-style:none;padding:0;font-size:.93em}a{color:#005e5a}code{overflow-wrap:anywhere}math[display=block],pre,table{overflow:auto}table{display:block;font-size:.93em}td,th{padding:.5em;border-bottom:1px solid #bacaca}#demo{background:#0c3545;color:#f1ffff;border-radius:14px;padding:1em 1.6em}#demo label{display:inline-block;margin:6px}select,input,button{font:inherit;border-radius:5px;padding:5px;border:0}button{cursor:pointer}input{width:5em}#stat{color:#ffda91;font-size:1.22em;font-weight:bold}#demo details{margin-top:1em}summary{cursor:pointer}@media print{#demo{display:none}h1,h2{break-after:avoid}}</style>"""
doc=s.stdout.replace('</head>',css+'</head>').replace('<p>LABHERE</p>',Path('lab.html').read_text())
assert 'LABHERE' not in doc and '<section id="demo">' in doc
Path('index.html').write_text(doc)
if '--pdf' in sys.argv:
    subprocess.run(['pandoc','manuscript.md','--pdf-engine=xelatex','-V','geometry:margin=25mm','-V','fontsize=11pt','-V','colorlinks=true','-V','linkcolor=teal','-V','urlcolor=teal','--toc','--toc-depth=1','-o','paper.pdf'],check=True)
refs=['observables/results.json','next/dual/offsets.json','next/dual/dual.json','next/shears/results.json','next/transport/wave.csv','next/static/static.csv']
files=[(f,'synthesis/'+str(f)) for f in sorted(Path('.').rglob('*')) if f.suffix in ('.pdf','.py','.html','.cjs','.json','.md','.txt')]+[(Path('..')/f,f) for f in refs]
with zipfile.ZipFile('../../arithmetic-synthesis.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for path,name in files:z.write(path,name)
    z.writestr('SHA256SUMS',''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+n+'\n' for f,n in files))
print(len(files),'files,',doc.count('<math'),'formulas')
