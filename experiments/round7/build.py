from pathlib import Path
import subprocess as sp, re, tempfile, zipfile, json
p=Path
css="""<style>body{margin:4% auto;max-width:780px;padding:0 4%;font:20px/1.57 Georgia;color:#163144}h1,h2,h3,.subtitle{font-family:Arial;line-height:1.17;break-after:avoid}h1{margin-top:2em;color:#097669}h2{margin-top:2em}header h1{font-size:2.5em;margin:0}.subtitle{font-size:1.5em}a{color:#08726e}img{width:100%;break-inside:avoid}pre,math{overflow:auto}p:has(math[display="block"]){padding:.4em 0;color:#075750;font-size:1.06em;break-inside:avoid}p:has(+p>math[display="block"]){break-after:avoid}table{font-size:75%;display:block;overflow:auto}td,th{padding:.35em;border-bottom:1px solid #bbb} @media print{body{font-size:11pt;margin:0;max-width:none;padding:0}h1{margin-top:1em}h2{font-size:16pt;margin-top:1.2em}h3{font-size:13pt;margin-top:1em}#what-would-change-the-conclusion{break-after:avoid}p:has(+ul){break-after:avoid}p{orphans:3;widows:3}p:has(img){break-inside:avoid}img{max-height:95mm;object-fit:contain}@page{size:A4;margin:18mm}}</style>"""
a=p('article.md').read_text()
assert set(re.findall(r'art/\w+.svg',a))<=set(str(x) for x in p('art').glob('*.svg'))
selection={'round58':{'dispersion','ticks','replica','envelope','finite'},'round59':{'volume','filter','geometry','ranging','directions'},'round60':{'instant','erase','orientation','slowgate','harmonic'},'round61':{'long','reference','precision','twopass'},'round62':{'quadrature','reset'},'round63':{'single','symmetry','finite','projection','clock','localgate'},'round64':{'core','edge','gain','adaptive','tangent'},'round65':{'rotate','speed','stripe','modesum'},'round66':{'joint','time','mesh','estimator','duration'},'round67':{'self','transfer','loss','autonomous'},'round68':{'matched','isolate','precision'},'round69':{'transport','extension','observer','collective','asymmetric'},'round70':{'localized','normal','tradeoff','review'}}
selection.update({'round70': {'normal', 'localized', 'review', 'tradeoff', 'phase', 'correction'}, 'round71': {'parity', 'alternating', 'full', 'odd', 'moving'}, 'round72': {'checkpole', 'retarded', 'elliptic', 'topband', 'green'}, 'round73': {'force', 'gradient', 'selfsource', 'testclock'}, 'round74': {'coexist', 'bias', 'point'}, 'round75': {'transfer', 'detune'}, 'round76': {'disorder', 'probe'}, 'round77': {'secular', 'tunedlocal'}, 'round78': {'scaling'}, 'round79': {'compensation'}})
selection['round77'].add('tunedclock')
selection.update({'round80':{'ramp','detuned','longdetune','projection','cubic'},'round81':{'antipodal','symmetrybreak','transmission'},'round82':{'shell','infrared','resonance'}})
selection['round81'].add('clockforce')
selection.update({'round83':{'decode','isotropic','localphase','oddmean','thirdorder'},'round84':{'angular','shellseed'},'round85':{'continuous','oddshell','refine'}})
selection.update({'round81': {'transmission', 'antipodal', 'twist', 'clockforce', 'symmetrybreak'}, 'round84': {'combined', 'mixed', 'shellseed', 'angular'}, 'round85': {'continuous', 'dispersion', 'oddshell', 'optimaldecode', 'refine'}, 'round86': {'selfreference', 'curvature', 'scaling', 'polynomial'}, 'round87': {'dimension', 'matter', 'blindphase', 'secondband'}, 'round88': {'audit', 'minimal', 'hierarchy'}, 'round89': {'opposed', 'normal', 'collision'}, 'round90': {'identify', 'mixing'}, 'round91': {'late', 'dual', 'period', 'strong'}, 'round92': {'filtered'}, 'round93': {'quantized'}})
selection.update({'round85': {'dispersion', 'oddshell', 'continuous', 'bands', 'optimaldecode', 'refine'}, 'round88': {'minimal', 'audit', 'focus', 'hierarchy'}, 'round90': {'mixing', 'jointcollision', 'identify'}, 'round92': {'energy', 'filtered'}, 'round94': {'precision'}, 'round95': {'unscheduled'}, 'round96': {'routing'}})
def pick(folder,key):
    return (folder not in selection or key in selection[folder] or key in {'program.md','program.html','program.sha256','verification.txt','verify.py'})
methods='---\ntitle: "Experimental notes · Rounds 7–59 and selected studies from rounds 60–96"\n---\n'
for d in [p('.')]+[p('../round'+str(i)) for i in range(8,97)]:
    for f in sorted(d.glob('*/report.md')):
        if not pick(d.name,f.parent.name):continue
        def fix_link(match):
            link=match[1]
            if link.startswith(('#','/','http:','https:','mailto:')):return match[0]
            path,_,anchor=link.partition('#')
            full=f.parent/path
            if full.is_file() and not pick(*full.resolve().relative_to(p('..').resolve()).parts[:2]):return ']'
            if full.is_file():return ']('+str(full)+('#'+anchor if anchor else '')+')'
            return match[0]
        body=re.sub(r'\]\(([^()\s]+)\)',fix_link,f.read_text())
        if d.name in ('round69','round70'):body=body.replace(r'\[','$$').replace(r'\]','$$')
        methods+='\n\n# '+('7' if d==p('.') else d.name[5:])+' / '+f.parent.name+' {#r'+('7' if d==p('.') else d.name[5:])+'-'+f.parent.name+'}\n\n'+re.sub('^#','#'+'#',body,flags=re.M)
for name,s in [('article',a),('program',p('program.md').read_text()),('findings',p('findings.md').read_text()),('methods',methods),('prior-work',p('prior-work.md').read_text())]:
    s=re.sub(r"\\rm (\w+)",r"\\mathrm{\1}",s)
    s=s.replace(r'{\bf1}',r'\mathbf{1}')
    out=sp.check_output(['pandoc','-s','--math-method=mathml','--embed-resources','-t','html5','-V','document-css=false'],input=s,text=True)
    p(name+'.html').write_text(out.replace('</head>',css+'</head>'))
for ref in re.findall(r'methods.html#([a-zA-Z0-9_-]+)',p('findings.md').read_text()):
    assert ('id="'+ref+'"') in p('methods.html').read_text(),ref
with tempfile.TemporaryDirectory() as d:
    sp.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--user-data-dir='+d,'--no-pdf-header-footer','--print-to-pdf='+str(p('article.pdf').resolve()),p('article.html').resolve().as_uri()],check=True)
p('figures').mkdir(exist_ok=True)
for older in p('figures').glob('[0-9][0-9]-*.png'):
    if older.stem[3:] in {f.stem for f in p('art').glob('*.svg')}:older.unlink()
for i,f in enumerate(re.findall(r'art/\w+.svg',a),1):
    n=f'{i:02}-'+p(f).stem+'.png'
    sp.run(['rsvg-convert','-w','1600',f,'-o','figures/'+n],check=True)
    a=a.replace('![]('+f+')','[Insert '+n+']')
equations=json.loads(p('equations.json').read_text())
for i,tex in enumerate(equations):
    target='$$\n'+tex+'\n$$'
    assert a.count(target)==1,tex
    a=a.replace(target,f'FORMULABLOCK{i}END')
assert '$' not in a
plain=sp.check_output(['pandoc','-t','plain','--wrap=none'],input=a,text=True)
for i,expr in enumerate(equations.values()):
    token=f'FORMULABLOCK{i}END'
    assert plain.count(token)==1
    plain=plain.replace(token,expr)
assert all(z in plain for z in equations.values())
assert p('article.html').read_text().count('<math ')==len(equations)
p('x-article.txt').write_text('Does the universe compute?\nWhat light can tell us about space, time and arithmetic\n\n'+plain)
with zipfile.ZipFile('../universe-research.partial','w',8,compresslevel=2) as z:
    for name in ['round'+str(i) for i in range(2,97)]+['emergence','echo']:
        for f in (p('..')/name).rglob('*'):
            rel=f.relative_to('..')
            if not pick(*rel.parts[:2]):continue
            if f.name=="verification.new" or f.suffix=='.part' or (f.suffix=='.bin' and '/'.join(rel.parts[:2]) in {'round76/probe','round77/secular'}):continue
            if any(t.startswith('tmp') for t in rel.parts):continue
            if f.is_file() and '__pycache__' not in str(f) and f.name!='.DS_Store' and f.suffix!='.tmp':z.write(f,f.relative_to('..'))

p('../universe-research.partial').replace('../universe-research.zip')
