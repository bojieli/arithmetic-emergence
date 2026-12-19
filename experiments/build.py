from pathlib import Path
import subprocess,zipfile,os
os.chdir(Path(__file__).resolve().parent)
def read(path):return Path(path).read_text()
chapters=['overview.md','theory/circle.md','degree/degree.md','theory/bridge.md','observables/report.md','addition/report.md','composition/report.md','optics/report.md','crossings/report.md','bench/report.md']
html=read('crossings/demo.html')+'\n<script>\n'+read('crossings/demo.js')+'\n</script>'
body='\n\n'.join(read(c)+('\n\nDEMOINSERT\n' if c=='crossings/report.md' else '') for c in chapters)
doc=subprocess.run(['pandoc','--standalone','--toc','--toc-depth=1','--math-method=mathml','-M','title=数字、变换与拓扑','-M','subtitle=结构定理、反例与八组计算实验','-f','markdown','-t','html5'],input=body,text=True,capture_output=True,check=True)
if doc.stderr:print(doc.stderr[:700])
css="""<style>
html{background:#f9faf8;color:#1a2e40}body{max-width:860px;padding:4vw;line-height:1.85;font-family:system-ui,sans-serif}h1,h2,h3{line-height:1.45;text-align:left}h1{font-size:1.58em;border-top:1px solid #7ba8ab;color:#064f55;padding-top:.8em}h1.title{font-size:2.2em}header{text-align:left;margin-bottom:1em}a{color:#00636b}nav{margin-bottom:3em}nav ul{padding:0;list-style:none;counter-reset:sect}nav li{counter-increment:sect}nav li:before{content:counter(sect) "  ";color:#93602c}table{display:block;overflow:auto;font-size:.95em}td,th{padding:.48em;border-bottom:1px solid #c3d5d1}pre,math[display=block]{overflow:auto}code{overflow-wrap:anywhere}#experiment{background:#0b2938;color:white;padding:1em;border-radius:12px;overflow:auto}
#map,#line{min-width:410px;max-width:100%;font:15px/1.3 monospace}#line span,#map i{display:inline-block;text-align:center;width:2.8%;font-style:normal}#line{white-space:nowrap}#line span{font-size:11px}#map i.A,#line .A{color:#62defd}#map i.B,#line .B{color:#ffba69}#out{color:#92f4c2;font-size:12px;max-height:9em}button,input{padding:.4em;margin:.2em;border-radius:4px;border:0;font:inherit}button{cursor:pointer}#step{padding:0}#counts{color:#92f4c2}
@media print{#experiment{display:none}h1,h2{break-after:avoid}body{padding:0}}
</style>"""
s=doc.stdout.replace('</head>',css+'</head>').replace('<p>DEMOINSERT</p>',html).replace('<html xmlns=', '<html lang="zh-Hans" xmlns=')
assert 'DEMOINSERT' not in s and 'function simulate' in s and '<math' in s and len(s)>22000
Path('research.html').write_text(s)
with zipfile.ZipFile('../arithmetic-lab-v2.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(Path('.').rglob('*')):
        if p.is_file() and p.suffix in ('.md','.py','.csv','.json','.cjs','.js','.html'):z.write(p)
