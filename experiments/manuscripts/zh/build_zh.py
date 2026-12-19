"""Build the offline Chinese edition. Run from any directory with Python 3 and Pandoc."""
from pathlib import Path
import re, subprocess, html, base64
root=Path(__file__).resolve().parent
en=(root.parent/'04-x-article.md').read_text()
md=(root/'article.md').read_text()
assert re.findall(r'\]\((https:.*?)\)',en)==re.findall(r'\]\((https:.*?)\)',md)
def names(src):return re.findall(r'^!.*?/([^/]+)\)$',src,re.M)
assert names(en)==names(md) and len(names(md))==36
body=subprocess.check_output(['pandoc','-f','markdown-smart+autolink_bare_uris','-t','html5','--wrap=none'],input=md.encode()).decode()
parts=re.findall('<h2 id="(.*?)">(.*?)</h2>',body)
assert len(parts)==3 and body.count('<h3 id=')==11
nav='<nav aria-label="目录">'+''.join(f'<a href="#{k}">{v}</a>' for k,v in parts)+'</nav>'
body=body.replace('<h2 ',nav+'<h2 ',1)
def fmt_table(m):
 headers=re.findall('<th[^>]*>([^<>]+)</th>',m[0])
 def row(r):
  cells=re.findall('<td[^>]*>(.*?)</td>',r[0])
  if not cells:return r[0]
  assert len(cells)==len(headers)
  return '<tr>'+''.join(f'<td data-column="{n}">{v}</td>' for n,v in zip(headers,cells))+'</tr>'
 return re.sub('<tr>.*?</tr>',row,m[0],flags=re.S)
body=re.sub(r'<table>.*?</table>',fmt_table,body,flags=re.S)
quiz='<fieldset data-quiz hidden><legend>选出中间帧</legend>'+''.join(f'<button type="button" value="{v}">{v}</button>' for v in 'ABC')+'<button type="button" value="skip">看答案</button><output aria-live="polite"></output></fieldset>'
a=body.index('<p>我先看波峰');b=body.index('</p>',body.index('哪一头是未来',a))+4
body=body[:a]+quiz+'<div id="ordering">'+body[a:b]+'</div>'+body[b:]
js=(root.parent/'build.py').read_text().split('controls="""')[1].split('"""')[0]
for a,b in [('Yes. A sits between the two other crests.','答对了。A 的波峰正好在另外两个波峰之间。'),('A is the middle frame.','中间帧是 A。'),("The crest in '+b.value+' is at one extreme. A lies between B and C.","再看一下波峰。'+b.value+' 的波峰在一端，A 的波峰在 B 和 C 之间。"),('Show still image','查看静态图'),('Play animation','播放动图')]:
 assert a in js
 js=js.replace(a,b)
css=(root.parent/'layout.css').read_text()+"""
body.article{--zh:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;font:18px/1.9 var(--zh);line-break:strict}
.article :is(h1,h2,h3,h4,button,header,table,nav,strong,figcaption,legend,output){font-family:var(--zh)}
.article h1{font-weight:680;font-size:clamp(1.72rem,4.4vw,2.75rem);line-height:1.38;letter-spacing:0;text-wrap:balance}
.article h2,.article h3,.article h4{line-height:1.5;letter-spacing:0}
@media(max-width:420px){.article h1{font-size:min(1.72rem,6.9vw)}}
.article h1 span{white-space:nowrap}
.article header{letter-spacing:.08em}
.article p,.article li{overflow-wrap:anywhere}
.article main>h1+p{font:500 1.09em/1.85 var(--zh);color:#075b55}
.article nav a{line-height:1.6}
.article figcaption{line-height:1.75}
.article table{line-height:1.65;font-size:.9em}
.article table th,.article table td{padding:.6em .7em}
.article table:first-of-type col:first-child{width:35%!important}.article table:first-of-type col:nth-child(2){width:65%!important}.article table td:first-child{white-space:normal}
.article main>p:has(>strong:only-child){line-height:1.55}
.article .equation{font:600 1.08em/1.55 Georgia,serif;white-space:normal;overflow-wrap:normal}
.article .equation strong{font-family:inherit}
@media(max-width:640px){
 body.article{font-size:17px;line-height:1.83}
 .article h2{font-size:1.43em}.article h3{font-size:1.23em}
 .article table td{padding:.16em 0}
 .article table:first-of-type td+td::before{display:none}
 .article .equation{font-size:.96em}
}
@media print{body.article{font-size:10.5pt;line-height:1.6}.article h1{font-size:23pt}.article table{font-size:9pt}.article table:last-of-type + p{break-before:auto}}
"""
headline=html.escape(md.splitlines()[0][2:])
display=headline.replace('GPT-6.3 Astra','<span>GPT-6.3 Astra</span>').replace('32 张 GPU','<span>32 张 GPU</span>').replace('？我用','？<br>我用').replace('模拟了几个宇宙','<span>模拟了几个宇宙</span>')
body=body.replace(headline,display,1)
body=body.replace('<p><strong>(x,','<p class="equation"><strong>(x,').replace('<p><strong>d²','<p class="equation"><strong>d²')
def uri(p):return 'data:image/'+p.suffix[1:]+';base64,'+base64.b64encode(p.read_bytes()).decode()
def attach(m):
 p=root/m[1]
 alt=re.search(r'alt="(.*?)"',m[2])[1]
 assert re.search('[一-龥]',alt)
 still=f'<img class="poster" width="1440" height="810" alt="{alt}" src="{uri(p.with_suffix(".png"))}">'
 if p.suffix=='.png':return still
 return f'<div class="motion">{still}<img class="moving" width="1440" height="810" alt="" aria-hidden="true" data-src="{uri(p)}"><button type="button" hidden>播放动图</button></div>'
assert '**' not in body, [s for s in body.splitlines() if '**' in s]
body=re.sub(r'<img src="([^"]+)"([^>]*?)\s*/?>',attach,body)
assert body.count('data:image/png')==36 and body.count('data:image/gif')==19
doc=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(md.splitlines()[0][2:])}</title><style>{css}</style></head><body class="article"><main><header><span>算术与物理</span><span>模拟实验笔记</span></header>{body}</main>{js}</body></html>'''
(root.parent/'04-x-article-zh.html').write_text(doc)
