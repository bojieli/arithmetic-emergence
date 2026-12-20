from pathlib import Path
import os,re,zipfile,subprocess,tempfile,html
os.chdir(Path(__file__).resolve().parent)
source=Path('04-x-article.md').read_text()
figures=re.findall(r'^!\[(.*?)\]\((visuals/.*?)\)',source,re.M)
for f in Path('.').glob('0*.html'):
 if f.stem=='04-x-article-zh':
  cn=f.read_text()
  assert 'lang="zh-CN"' in cn and cn.count('src="data:image/png')==len(figures) and cn.count('data-src="data:image/gif')==sum(x.endswith('.gif') for _,x in figures)
  continue
 t=f.read_text()
 assert all('id="'+s+'"' in t for s in re.findall('href="#([^"]+)"',t))
 assert 'class="math inline">\\(' not in t
 pdf=' '.join(subprocess.check_output(['pdftotext',f.with_suffix('.pdf'),'-']).decode().split())
 if f.name.startswith('02'):assert '1.247' in pdf and '0.565%' in pdf
 if f.stem=='04-x-article':
  assert t.count('<h2 id=')==3 and t.count('<h3 id=')==12
  assert 'Part III' in pdf and 'How much can a universe understand about itself?' in pdf
  assert t.count('src="data:image/png')==len(figures) and t.count('data-src="data:image/gif')==sum(x.endswith('.gif') for _,x in figures)
  for v in ['77.920','20 times stronger','16 controls','2.016','four steps apart','increases y by one']:assert v in pdf,v
  for url in re.findall(r'\]\((https:.*?)\)',source):assert url in t,url
  assert all(p in Path('04-x-article.txt').read_text() for p in ['increases y by one','16 controls'])
# Keep the opening overview and closing assessment separate.
def render_table(table, title, out):
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)/'table.html'
  p.write_text('<!doctype html><meta charset=utf-8><style>body{margin:44px 66px;color:#f3f8ff;background:#081123;font:28px/1.2 Arial}h1{font:700 54px Arial;margin:0 0 28px}table{width:100%;border-collapse:collapse}td{padding:18px 14px;border-bottom:1px solid #304968;vertical-align:top}td:first-child{color:#4ce9e2;font-weight:bold;width:16%}td:nth-child(2){width:' + ('84%' if len(table[0])==2 else '25%') + '}tr:nth-child(odd){background:#11233b}tr:first-child td{background:#4ce9e2;color:#081123;font-weight:bold}</style><h1>' + title + '</h1><table>'+''.join('<tr>'+''.join('<td>'+html.escape(s)+'</td>' for s in row)+'</tr>' for i,row in enumerate(table) if i!=1)+'</table>')
  if len(table[0])==2:p.write_text(p.read_text().replace('width:16%', 'width:34%').replace('width:84%', 'width:66%').replace('28px/1.2','23px/1.16').replace('padding:18px','padding:8px 14px'))
  else:p.write_text(p.read_text().replace('width:16%','width:14%').replace('28px/1.2','24px/1.16').replace('padding:18px','padding:9px').replace('</style>','td:nth-child(3){width:33%}</style>'))
  snap=Path(tmp)/'s.png'
  subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--user-data-dir='+tmp+'/profile','--hide-scrollbars','--window-size=1920,1080','--screenshot='+str(snap),p.as_uri()],check=True,stderr=subprocess.DEVNULL,timeout=45)
  out.write_bytes(snap.read_bytes())

tables=[[[cell.strip() for cell in line.strip('|').split('|')] for line in block.splitlines()] for block in re.findall(r'^(?:[|].*\n)+',source,re.M)]
assert [len(t) for t in tables]==[14,12]
assert [len(t[0]) for t in tables]==[2,4]
intro=Path('visuals/wide/main-findings.png')
out=Path('visuals/wide/findings.png')
render_table(tables[0],'Main findings',intro)
render_table(tables[1],'What could we learn from inside the simulation?',out)
media={'00-main-findings.png':intro,'28-findings.png':out}
guide=['# Article media in reading order','Use cover.png for the English cover or cover-zh.png for the Chinese cover. Use the first line of 04-x-article.txt as the title. The text includes links inline. The closing table is also available as 28-findings.png. The numbered list gives the preceding text and a caption for each illustration. Each GIF has a still image in posters/. The optional video is a separate introduction.','']
guide.extend(['## 00-main-findings.png','Optional opening table under Main findings. Replace the text from HOW DO ADDITION AND MULTIPLICATION through CAN WE INFER before Part I.',''])
numbers=Path('visuals/wide/numbers.txt').read_text().split()
for i,(cap,path) in enumerate(figures,1):
 pre=source[:source.index('!['+cap+']')].strip()
 number=numbers[i-1]
 name=number+'-'+Path(path).name
 media[name]=Path(path)
 if name.endswith('gif'):media['posters/'+name[:-3]+'png']=Path(path).with_suffix('.png')
 guide.extend(['## '+name,re.findall('^##+ (.*)',pre,re.M)[-1]+'  ','After “'+pre.splitlines()[-1].replace('*','')+'”','',cap,''])
guide.extend(['## 28-findings.png','Optional image for the closing table in Section 12. Replace the text from ARITHMETIC through OBSERVERS before “At school I studied mechanics, heat and optics”',''])
Path('UPLOAD.md').write_text('\n'.join(guide))
def pack(name,files):
 with zipfile.ZipFile(name,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for arc,f in files.items():z.write(f,arc)
 with zipfile.ZipFile(name) as z:assert z.testzip() is None
 print(name,len(files),Path(name).stat().st_size)
small={v:Path(v) for v in ['04-x-article.txt','UPLOAD.md','cover.png','cover-zh.png']}
pack('x-ready.zip',{**small,**media})
allfiles=[*Path('.').glob('0*.*'),*Path('figures').glob('*'),*Path('visuals').rglob('*'),*Path('video').rglob('*'),*[f for f in Path('film').glob('*') if f.suffix in ('.py','.md','.mp4','.srt','.sh','.txt') or f.name=='cover.png'],*[Path(v) for v in ['open-questions.md','zh/dials.png','clock-gallery.md','gallery.html','visual-index.jpg','cover.png','cover-zh.png','layout.css','build.py','package.py','README.md','UPLOAD.md']]]
pack('arithmetic-and-physics.zip',{str(f):f for f in allfiles if f.is_file() and not f.stem.endswith('-review') and '__pycache__' not in f.parts and not f.name.startswith('.')})
