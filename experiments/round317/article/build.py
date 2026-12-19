from pathlib import Path
import subprocess as sp,tempfile,re,zipfile
s=Path('article.md').read_text()
assert all(Path(img).is_file()for img in re.findall(r"!\[\]\((.*?)\)",s))
css="""body{margin:4em auto;max-width:700px;color:#112f42;font:18px/1.48 Georgia,serif;padding:0 5%}
header,h2,strong,.subtitle,pre{font-family:Arial,sans-serif}
header,h2,strong,a{color:#006761}h1{margin:0;letter-spacing:-.04em;font-size:2.1em}
.subtitle{font-size:1.22em;margin:.25em 0 1.4em;color:#173a54}
h2{font-size:1.32em;line-height:1.17;break-after:avoid;margin:1.25em 0 .6em}
p{margin:.7em 0;orphans:3;widows:3}
pre{background:#edf7f5;text-align:center;padding:.45em;white-space:pre-wrap;break-inside:avoid}
code{font:1.05em Arial,sans-serif}
img{display:block;margin:auto;width:100%;break-inside:avoid}
@page{size:A4;margin:17mm 21mm 18mm;@bottom-right{content:counter(page);font:9pt Arial;color:#006761}}
@media print{h2:first-of-type ~ p img{max-height:66mm}h2:nth-of-type(7) ~ p img{max-height:71mm}h2:nth-of-type(n+2){break-before:page}body{padding:0;margin:0;font-size:11.5pt;line-height:1.35;print-color-adjust:exact}img{max-height:83mm;object-fit:contain}a{text-decoration:none;border-bottom:1px solid #86bbb9}}"""
def render(s,*args):return sp.check_output(['pandoc',*args],input=s,text=True)
h=render(s,'-s','--embed-resources','-t','html5','-V','document-css=false')
Path('article.html').write_text(h.replace('</head>','<style>'+css+'</style></head>'))
with tempfile.TemporaryDirectory() as d:
 sp.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--user-data-dir='+d,'--no-pdf-header-footer','--print-to-pdf='+str(Path('article.pdf').resolve()),Path('article.html').resolve().as_uri()],check=True)
Path('figures').mkdir(exist_ok=True)
files=[]
for i,img in enumerate(re.findall(r'!\[\]\((.*?)\)',s),1):
 f=f'{i:02}-{Path(img).stem}.png'
 files.append('figures/'+f)
 sp.run(['rsvg-convert','-w','1600',img,'-o',files[-1]],check=True)
 s=s.replace('![]('+img+')','[Insert '+f+']')
x='Does the universe compute?\nWhat light can tell us about space, time and arithmetic\n\n'+render(s,'-t','plain','--wrap=none')
Path('x-article.txt').write_text(x)
Path('README.txt').write_text('Insert the PNGs in numbered order at the markers. Restore the article links in order.\n'+ '\n'.join(re.findall(r'https://[^)]+',s))+'\nThe PDF and standalone HTML contain embedded figures and links.\n')
with zipfile.ZipFile('../../universe-article-317.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['x-article.txt','README.txt','article.pdf','article.html']:z.write(f)
