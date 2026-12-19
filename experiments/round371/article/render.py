from pathlib import Path
import re,html,base64,xml.etree.ElementTree as ET
s=Path('article.md').read_text()
title,subtitle=re.findall('^(?:title|subtitle): "(.*)"',s,re.M)
out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+' '+subtitle+'</title><style>body{max-width:740px;margin:3em auto;padding:0 5%;font:19px/1.56 Georgia,serif;color:#15364b}h1,h2,header,pre{font-family:Arial,sans-serif;line-height:1.2}header{font-size:1.32em}h1{font-size:2.2em;margin-bottom:.2em;letter-spacing:-.035em}h1,h2,a,strong{color:#006760}h2{font-size:1.48em;margin-top:2.2em}img{width:100%}pre{padding:1em;background:#edf7f5;white-space:pre-wrap;line-height:1.45;text-align:center}@media print{h2{break-before:page}h2:first-of-type{break-before:auto}body{font-size:11pt;margin:0}img{max-height:68mm}pre,img{break-inside:avoid}}</style><h1>'+title+'</h1><header>'+subtitle+'</header>']
i=0
for p in s.split('---\n',2)[2].strip().split('\n\n'):
 if p.startswith('![]'):
  a=Path(p.strip()[4:-1]).read_bytes();ET.fromstring(a);i+=1
  out.append('<img alt="Figure '+str(i)+'" src="data:image/svg+xml;base64,'+base64.b64encode(a).decode()+'">')
 elif p.startswith('## '):out.append('<h2>'+html.escape(p[3:])+'</h2>')
 elif p.startswith('    '):out.append('<pre>'+html.escape(p.replace('    ','').strip())+'</pre>')
 else:
  p=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',html.escape(p))
  p=re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',p)
  out.append('<p>'+p+'</p>')
a='\n'.join(out)+'</html>'
assert a.count('<h2>')==28 and a.count('data:image/')==s.count('![](') and 'ADDITIONS' not in a
Path('article.html').write_text(a);print('verified',i,'figures',len(a))
paths=re.findall(r'^!\[\]\(([^)]+)\)',s,re.M)
assert len(paths)==len(set(paths))==i
assert len({Path(path).read_bytes() for path in paths})==i
