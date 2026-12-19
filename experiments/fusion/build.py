import os,subprocess,hashlib,zipfile,re
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
p='\n\n'.join(Path(k+'.md').read_text() for k in 'main coverage efficiency slice winding stability grid robust topology absorber chain redundancy refinement certify spectral herald review conclusion'.split())
p=re.sub(r'\\rm\s*([a-zA-Z]+)',r'\\mathrm{\1}',p)
p=p.replace('^†',r'^\dagger').replace('ℤ',r'\mathbb{Z}').replace('−','-')
p=p.replace('The construction need not optimize the acceptance probability.', 'We optimize the acceptance probability for odd q below.')
p=p.replace('the absolute alternating sum of folded masses on this window is $W_{H+d,H}$','the absolute alternating sum of folded masses on this window is $|W_{H+d,H}|$')
p=p.replace('The encoded type survives; the reliability cost accumulates.', 'The encoded type survives while reliability declines.')
Path('manuscript.md').write_text(p)
s=subprocess.run(['pandoc','-s','-f','markdown','--math-method=mathml','--toc','--toc-depth=1','-t','html5'],input=p,text=True,capture_output=True,check=True)
if s.stderr:print(s.stderr[:1200])
css="""<style>html{background:#f8faf8;color:#1e3142}body{font:17px/1.7 system-ui;max-width:850px;padding:4vw}h1,h2,h3{line-height:1.22;text-align:left}h1{color:#075e5b;font-size:1.72em;margin-top:2em;border-top:1px solid #aecac4;padding-top:.9em}h2{font-size:1.3em}h1.title{font-size:2.3em;border:0;margin-top:.4em}header{text-align:left;margin-bottom:1em}.subtitle{font-size:1.2em}nav ul{list-style:none;padding:0;font-size:.93em}a{color:#005e5a}code{overflow-wrap:anywhere}math[display=block],pre,table{overflow:auto}table{display:block;font-size:.93em}td,th{padding:.5em;border-bottom:1px solid #bacaca}#demo{background:#0c3545;color:#f1ffff;border-radius:14px;padding:1em 1.6em}#demo label{display:inline-block;margin:6px}select,input,button{font:inherit;border-radius:5px;padding:5px;border:0}button{cursor:pointer}input{width:5em}#stat{color:#ffda91;font-size:1.22em;font-weight:bold}#demo details{margin-top:1em}summary{cursor:pointer}@media print{#demo{display:none}h1,h2{break-after:avoid}}</style>"""
Path('index.html').write_text(s.stdout.replace('</head>',css+'</head>'))
s=subprocess.run(['pandoc','manuscript.md','--pdf-engine=xelatex','-V','geometry:margin=21mm','-V','fontsize=11pt','-V','colorlinks=true','-V','linkcolor=teal','-V','urlcolor=teal','-V','mainfont=STIX Two Text','--toc','--toc-depth=1','-o','paper.pdf'],text=True,capture_output=True)
print(s.stderr[:1800]);s.check_returncode()
files=[f for f in sorted(Path('.').glob('*')) if f.suffix in ('.pdf','.py','.html','.json','.md','.txt')]
with zipfile.ZipFile('../../physical-state-arithmetic.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(f,'fusion/'+str(f))
    z.writestr('fusion/SHA256SUMS',''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n' for f in files))
print(len(files),'files')
