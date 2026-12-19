from pathlib import Path
import subprocess as sp,os,zipfile
os.chdir(Path(__file__).parent)
for name in ['article','notes']:
    sp.run(['pandoc',name+'.md','--pdf-engine=xelatex','-V','geometry:margin=23mm','-V','papersize=a4','-V','fontsize=11pt','-V','colorlinks=true','-V','urlcolor=teal','-V','mainfont=STIX Two Text','-o',name+'.pdf'],check=True)
    doc=sp.check_output(['pandoc',name+'.md','-s','--math-method=mathml','-t','html5'],text=True)
    css='''<style>html{background:#fbfaf6;color:#202f3b}body{max-width:720px;font:19px/1.65 Georgia,serif;padding:5vw;margin:auto}h1,h2{line-height:1.16;letter-spacing:-.02em;color:#154f50}h1{font-size:1.8em;margin-top:2em;padding-top:.9em;border-top:1px solid #95b5ad}h1.title{font-size:2.55em;margin:0;padding:0;border:0}h2{font-size:1.3em}header{text-align:left}.subtitle{color:#526569}a{color:#00635e}table{font: .86em/1.5 system-ui;display:block;overflow:auto}td,th{padding:.6em;border-bottom:1px solid #c3cdc8}blockquote{padding:.5em 1.15em;background:#edf3ed;color:#164745;border-color:#27756f;margin:1em 0}.lab{background:#103c42;color:white;padding:1.2em;border-radius:15px;font: .9em/1.5 system-ui}.lab h2{margin:0;color:#f6de9c}.choices,#ticks{display:flex;gap:.5em;justify-content:space-around;flex-wrap:wrap}#ticks{margin-top:1.4em;text-align:center}.bulb{display:inline-block;width:1.65em;line-height:1.65em;margin:.21em;border-radius:50%;font-weight:bold}.b0{background:#2a565c;color:#bed2d0}.b1{background:#ffda87;color:#342400}select,button{border:0;padding:.55em;border-radius:7px;color:#163841;background:#e2f4eb;font:inherit;cursor:pointer}button{background:#ffda87}math[display=block]{overflow:auto}@media(max-width:500px){body{font-size:17px}.lab{padding:.8em}small{font-size:.75em}}@media print{.lab{display:none}}</style>'''
    if name=='article':
        pos=doc.index('<p>The most revealing')
        doc=doc[:pos]+Path('demo.html').read_text()+doc[pos:]
        doc=doc.replace('</body>','<p><a href="article.pdf">Print edition</a> · <a href="notes.html">Proofs and replication</a></p></body>')
    Path(name+'.html').write_text(doc.replace('</head>',css+'</head>'))
with zipfile.ZipFile('../../where-does-the-number-live.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for f in sorted(Path('.').glob('*')):
        if f.is_file():z.write(f,'autonomy/'+f.name)
