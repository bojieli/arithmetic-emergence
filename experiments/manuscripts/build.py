from pathlib import Path
import re,base64,subprocess,os,tempfile,html,sys,struct,textwrap
os.chdir(Path(__file__).resolve().parent)
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def convert(md,kind):
 return subprocess.check_output(['pandoc','-f','markdown-smart+autolink_bare_uris','--math-method=mathml','-t',kind,'--wrap=none'],input=md.encode()).decode()
def readable_table(match):
 rows=[[v.strip() for v in line.strip('|').split('|')] for line in match[0].strip().splitlines()]
 headings=rows[0]
 blocks=[]
 for row in rows[2:]:
  assert len(row)==len(headings)
  parts=[row[0].upper()]
  for name,value in zip(headings[1:],row[1:]):
   parts.append('  '+name+'\n'+textwrap.fill(value,width=74,initial_indent='    ',subsequent_indent='    '))
  blocks.append('\n'.join(parts))
 return '\n\n'.join(blocks)+'\n'

def plain_article(md):
 text=re.sub(r'^!\[.*?\]\(.*?\)[ \t]*\n\n?', '',md,flags=re.M)
 text=re.sub(r'\[(.*?)\]\((https:.*?)\)',r'\1 (\2)',text)
 text=re.sub(r'^(?:\|[^\n]*\|\n)+',readable_table,text,flags=re.M)
 return re.sub(r'^#+ ','',text.replace('*',''),flags=re.M)

def uri(path):
 return 'data:image/'+path.suffix[1:]+';base64,'+base64.b64encode(path.read_bytes()).decode()

def article_img(match,interactive):
 path=Path(html.unescape(match[1]))
 assert path.suffix in ('.png','.gif'),path
 poster=path.with_suffix('.png')
 width,height=struct.unpack('>II',poster.read_bytes()[16:24])
 still=f'<img class="poster" width="{width}" height="{height}" src="{uri(poster)}"{match[2]}>'
 if not interactive or path.suffix=='.png':return still
 assert struct.unpack('<HH',path.read_bytes()[6:10])==(width,height),path
 return (f'<div class="motion">{still}'
         f'<img class="moving" width="{width}" height="{height}" alt="" aria-hidden="true" data-src="{uri(path)}">'
         '<button type="button" hidden>Play animation</button></div>')

controls="""<script>
(() => {
  const quiz = document.querySelector('[data-quiz]');
  if (quiz) {
    const choices = quiz.querySelectorAll('button');
    const answer = quiz.querySelector('output');
    const result = document.getElementById('ordering');
    result.hidden = true;
    quiz.hidden = false;
    choices.forEach(b => b.addEventListener('click', () => {
      choices.forEach(other => other.setAttribute('aria-pressed',String(b===other)));
      answer.textContent = b.value === 'A'
        ? 'Yes. A sits between the two other crests.'
        : b.value === 'skip' ? 'A is the middle frame.'
        : 'The crest in '+b.value+' is at one extreme. A lies between B and C.';
      result.hidden = false;
    }));
  }
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const items = [...document.querySelectorAll('.motion')];
  function render(box) {
    const on = box.dataset.manual ? box.dataset.manual === 'play' : !reduce.matches;
    const button = box.querySelector('button');
    const image = box.querySelector('.moving');
    button.hidden = false;
    button.textContent = on ? 'Show still image' : 'Play animation';
    const play = on && box.dataset.near === 'true';
    box.classList.toggle('playing', play);
    if (play && !image.hasAttribute('src')) image.src = image.dataset.src;
    if (!play) image.removeAttribute('src');
  }
  const observer = 'IntersectionObserver' in window ? new IntersectionObserver(entries => {
    for (const {target, isIntersecting, intersectionRatio} of entries) {
      target.dataset.near = String(isIntersecting && intersectionRatio >= 0.12);
      render(target);
    }
  }, {rootMargin:'0px',threshold:0.12}) : null;
  items.forEach(box => {
    box.dataset.near = String(!observer);
    if (observer) observer.observe(box);
    box.querySelector('button').addEventListener('click', () => {
      box.dataset.manual = box.classList.contains('playing') ? 'still' : 'play';
      render(box);
    });
    render(box);
  });
  reduce.addEventListener('change', () => items.forEach(box => {
    delete box.dataset.manual;
    render(box);
  }));
})();
</script>"""

def article(f,md):
 body=convert(md,'html5')
 headings=re.findall('<h2 id="([^"]+)">(.*?)</h2>',body)
 toc=''.join(f'<a href="#{i}">{h}</a>' for i,h in headings)
 if toc:
  offset=body.index('<h2 id="'+headings[0][0]+'"')
  body=body[:offset]+'<nav aria-label="Sections"><strong>In this article</strong>'+toc+'</nav>'+body[offset:]
 # Retain actual table headers and give every cell a compact label on phones.
 def table(match):
  names=re.findall(r'<th\b[^>]*>(.*?)</th>',match[0])
  def row(m):
   cells=re.findall(r'<td[^>]*>(.*?)</td>',m[0],re.S)
   if not cells:return m[0]
   assert len(cells)==len(names)
   return '<tr>'+''.join(f'<td data-column="{html.escape(name)}">{cell}</td>' for name,cell in zip(names,cells))+'</tr>'
  return re.sub('<tr>.*?</tr>',row,match[0],flags=re.S)
 body=re.sub('<table>.*?</table>',table,body,flags=re.S)
 quiz='<fieldset data-quiz hidden><legend>Which picture came second?</legend>'+''.join(f'<button type="button" value="{v}">{v}</button>' for v in 'ABC')+'<button type="button" value="skip">Show answer</button><output aria-live="polite"></output></fieldset>'
 start=body.index('<p>My eye follows the crest.')
 end=body.index('</p>',body.index('put A in the middle.',start))+4
 body=body[:start]+quiz+'<div id="ordering">'+body[start:end]+'</div>'+body[end:]
 title=html.escape(md.splitlines()[0][2:])
 css=Path('layout.css').read_text()
 def document(interactive):
  content=re.sub(r'<img src="([^"]+)"([^>]*?)\s*/?>',lambda m:article_img(m,interactive),body)
  return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
          f'<title>{title}</title><style>{css}</style></head><body class="article"><main>'
          '<header><span>Arithmetic and physics</span><span>Research article</span></header>'
          f'{content}</main>{controls if interactive else ""}</body></html>')
 with tempfile.TemporaryDirectory() as tmp:
  root=Path(tmp)
  static=root/'posters.html'
  static.write_text(document(False))
  pdf=root/'article.pdf'
  subprocess.run([chrome,'--headless','--disable-gpu','--disable-background-networking','--no-pdf-header-footer','--user-data-dir='+str(root/'chrome'),'--print-to-pdf='+str(pdf),static.as_uri()],check=True,stderr=subprocess.DEVNULL,timeout=90)
  assert pdf.read_bytes().startswith(b'%PDF')
  final=document(True)
  f.with_suffix('.pdf').write_bytes(pdf.read_bytes())
  f.with_suffix('.html').write_text(final)
  f.with_suffix('.txt').write_text(plain_article(md))
 print(f,len(md.split()),len(final),flush=True)

# Build just the article with python3 build.py 04, or everything with no argument.
for f in sorted(Path('.').glob('0*.md')):
 if f.stem.endswith('-review'):continue
 if sys.argv[1:] and not any(f.name.startswith(prefix) for prefix in sys.argv[1:]):continue
 md=f.read_text()
 for ref in re.findall(r'\]\(([^)]+)\)',md):
  if not ref.startswith('https:'):assert Path(ref.split('#')[0]).exists(),(f,ref)
 x=f.name.startswith('04')
 if x:
  article(f,md)
  continue
 body=convert(md,'html5')
 for img in Path('figures').glob('*.png'):
  body=body.replace(f'src="{img}"','src="data:image/png;base64,'+base64.b64encode(img.read_bytes()).decode()+'"')
 quiz='<fieldset data-quiz hidden><legend>Which picture came second?</legend>'+''.join(f'<button type="button" value="{v}">{v}</button>' for v in 'ABC')+'<button type="button" value="skip">Show answer</button><output aria-live="polite"></output></fieldset>'
 start=body.index('<p>My eye follows the crest.')
 end=body.index('</p>',body.index('put A in the middle.',start))+4
 body=body[:start]+quiz+'<div id="ordering">'+body[start:end]+'</div>'+body[end:]
 title=html.escape(md.splitlines()[0][2:])
 label='Research paper '+f.stem[:2]
 doc=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>{Path("layout.css").read_text()}</style><main><header><span>Arithmetic and physics</span><span>{label} · Draft</span></header>{body}</main></html>'
 out=f.with_suffix('.html');out.write_text(doc)
 with tempfile.TemporaryDirectory() as user:
  subprocess.run([chrome,'--headless','--disable-gpu','--disable-background-networking','--no-pdf-header-footer','--user-data-dir='+user,'--print-to-pdf='+str(f.with_suffix('.pdf').resolve()),out.resolve().as_uri()],check=True,stderr=subprocess.DEVNULL,timeout=50)
 print(f, len(md.split()),len(body),flush=True)
