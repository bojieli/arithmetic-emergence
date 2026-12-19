from pathlib import Path
from base64 import b64encode
import html,zipfile,subprocess,re,hashlib
names=['00-cover','01-four-spaces','02-counting','03-weak-echo','04-cancellation','05-two-tones']
alts=['Illustrated light paths curving around a spherical space.','First echo centres in units of the wave period T. Three-sphere 2T, projective space T, Poincaré T/5, prism T/30. At T only the three-sphere has zero electric return. The other three return at full strength.','At times 0, 1/5, 1/3, 2/5, 1/2, 3/5, 2/3, 4/5 and 1 times T, the Poincaré space has 1, 12, 20, 12, 30, 12, 20, 12 and 1 copies. Total 120.','Simulated Poincaré echo close to half a period. The magnetic signal scaled by the speed of light peaks at about 0.051 of launch strength, versus 0.00104 for the electric signal.','Degree-two cancellation. The endpoints contribute 6, the halfway group contributes −30, the thirds contribute 0 and the fifths contribute 24. The total is zero.','Two spatial patterns of degrees 12 and 20 correspond to 14 and 22 turns in two periods. Superposition keeps both. Their complex product turns 36 times. Removing two turns of the reference gives 34, matching the wave for degree 32.']
def markup(i):
    file=names[i]+'.png'
    raw=b64encode((Path('assets')/file).read_bytes()).decode()
    im='<img src="data:image/png;base64,'+raw+'" alt="'+html.escape(alts[i])+'">'
    a='<a download="'+file+'" href="#" onclick="this.href=this.closest(\'figure,header\').querySelector(\'img\').src">Save '+('cover' if i==0 else 'PNG')+' ↓</a>'
    if i==0:return im+a
    return f'<figure data-file="{file}">'+im+'<aside><span>'+file+'</span>'+a+'</aside></figure>'
def convert(s,fmt):
    return subprocess.check_output(['pandoc','-f','markdown-smart','-t',fmt,'--wrap=none'],input=s,text=True)
s=Path('article.md').read_text()
title,body=s.split('\n',1);title=title.removeprefix('# ')
web=convert(body,'html5').replace('<p><em>What light can tell us about space, time and arithmetic</em></p>', '<p class="subtitle">What light can tell us about space, time and arithmetic</p>')
txt=body
for i,key in enumerate(['FIG 1','FIG 2','TRACE','FIG 3','FIG 4'],1):
    assert web.count('<p>['+key+']</p>')==1
    web=web.replace('<p>['+key+']</p>',markup(i))
    txt=txt.replace('['+key+']','[Insert '+names[i]+'.png]')
assert '<table' not in web and web.count('<figure')==5
plain=re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)',r'\1',txt)
links=re.findall(r'\[([^\]]+)\]\((https?://[^\)]+)\)',txt)
plain=re.sub(r'^## ','',plain,flags=re.M).replace('*','')
Path('X-article.txt').write_text(title+'\n'+plain+'\n'+'\n'.join(u for _,u in links)+'\n')
Path('alt-text.txt').write_text('\n\n'.join(f'{n}.png\n{a}' for n,a in zip(names,alts))+'\n')
page=Path('work/template.html').read_text().replace('__TITLE__',html.escape(title)).replace('__MAIN__',web).replace('__COVER__',markup(0))
Path('index.html').write_text(page)
Path('Start here.txt').write_text('''Does the universe compute?
What light can tell us about space, time and arithmetic

Open index.html for the illustrated draft. Copy the title and body separately. The body includes five image cues. Replace each cue with its matching PNG from assets. Use 00-cover.png for the header. Check paragraph styles and links in the X editor before publishing.

X-article.txt gives a plain text version with source links at the end. Alt text is in alt-text.txt. The article is in English. The original draft and figure programs were produced by Claude Fable 5.2. Codex edited the text, checked the data, and prepared the layout and exports. The research is a numerical study of assumed geometries. Nothing has been posted.

Source includes editable vector files and the article in Markdown. The optional research methods PDF is separate from the article.
''')
with zipfile.ZipFile('../../X-echo-article.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for f in [Path(i) for i in ['Start here.txt','article.md','index.html','X-article.txt','alt-text.txt']]+sorted(Path('assets').glob('*.png'))+sorted(Path('source').glob('*')):
        z.write(f,'X-echo/'+str(f))
    z.write('../echo/methods.pdf','X-echo/research-methods.pdf')
print(len(page),len(txt.split()),len(links))
