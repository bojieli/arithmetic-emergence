from pathlib import Path
import subprocess as sp,os,zipfile,hashlib
os.chdir(Path(__file__).parent)
for k in ['article','methods']:
    if not Path(k+'.md').exists():continue
    sp.run(['pandoc',k+'.md','--pdf-engine=xelatex','-V','geometry:margin=22mm','-V','papersize=a4','-V','fontsize=11pt','-V','colorlinks=true','-V','urlcolor=teal','-V','mainfont=STIX Two Text','-o',k+'.pdf'],check=True)
    s=Path(k+'.md').read_text().replace('early.pdf','early.svg').replace('hidden.pdf','hidden.svg')
    doc=sp.check_output(['pandoc','-f','markdown','-s','--math-method=mathml','-t','html5','--embed-resources'],text=True,input=s)
    css="""<style>html{background:#fbfaf6;color:#202f3b}body{max-width:745px;font:19px/1.64 Georgia,serif;padding:5vw;margin:auto}h1,h2{line-height:1.17;letter-spacing:-.02em;color:#154f50}h1{font-size:1.8em;margin-top:2em;padding-top:.9em;border-top:1px solid #95b5ad}h1.title{font-size:2.55em;margin:0;padding:0;border:0}h2{font-size:1.3em}header{text-align:left}.subtitle{color:#526569}a{color:#00635e}table{font: .86em/1.5 system-ui;display:block;overflow:auto}td,th{padding:.6em;border-bottom:1px solid #c3cdc8}math[display=block]{overflow:auto}img{width:100%}p:has(>em:only-child){font: .88em/1.5 system-ui;color:#536270}</style>"""
    Path(k+'.html').write_text(doc.replace('</head>',css+'</head>'))
files=[f for f in sorted(Path('.').glob('*')) if f.suffix in ['.py','.svg','.csv','.md','.pdf','.html','.json']]
with zipfile.ZipFile('../../maxwell-echo.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(f,'echo/'+f.name)
    z.writestr('echo/SHA256SUMS',''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in files))
