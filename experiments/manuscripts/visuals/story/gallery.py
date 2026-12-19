from pathlib import Path
import re,html,base64
from PIL import Image
root=Path(__file__).resolve().parents[2]
src=(root/'04-x-article.md').read_text()
pages=re.findall(r'^!\[(.*?)\]\((visuals/(?:story|wide)/.*?)\)',src+"\n"+(root/"clock-gallery.md").read_text(),re.M);assert len(pages)==len(set(n for c,n in pages))==42
def uri(name):
 return 'data:image/'+Path(name).suffix[1:]+';base64,'+base64.b64encode((root/name).read_bytes()).decode()
body=[]
sheet=Image.new('RGB',(2560,1440),'#060c18')
numbers=(root/'visuals/wide/numbers.txt').read_text().split()
for i,(cap,name) in enumerate(pages):
 p=Path(name).with_suffix('.png')
 if i<35:
  with Image.open(root/p) as im:
   assert im.size==(1440,810)
   sheet.paste(im.resize((400,225),Image.Resampling.LANCZOS),(20+424*(i%6)+(212 if i>=30 else 0),12+238*(i//6)))
 if i==35:body.append('</section><h2>Additional clock experiments from the earlier edition</h2><section>')
 number=numbers[i] if i<35 else f'C{i-34}'
 label='Play' if name.endswith('gif') else 'View'
 media=uri(name) if label=="Play" else ""
 body.append(f'<button data-media="{media}" aria-label="{label} figure {number}"><img src="{uri(p)}" alt="{html.escape(cap)}"><span>{number}　{label}</span></button>')
sheet.save(root/'visual-index.jpg',quality=95,subsampling=0)
doc='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Can simple rules give rise to physics?</title>
<style>*{box-sizing:border-box}body{font:18px/1.45 Arial,sans-serif;background:#050c19;color:#f3f8ff;margin:0}main{width:min(1350px,95%);margin:auto;padding:2em 0 4em}h1{font-size:clamp(30px,5vw,62px);letter-spacing:-.04em;margin:0 0 12px}a{color:#4ce9e2}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(335px,100%),1fr));gap:16px}button{display:block;cursor:pointer;color:white;background:#152844;border:0;border-radius:12px;padding:0;font:700 17px Arial;overflow:hidden}button:hover,button:focus{outline:2px solid #4ce9e2}button span{display:block;padding:11px}img{width:100%;display:block}dialog{background:#0c1c35;border:none;color:white;padding:0;width:min(98vw,138vh,1440px);max-width:99vw;max-height:99dvh;border-radius:14px}dialog img{max-height:74vh;object-fit:contain}dialog::backdrop{background:#000d}footer{display:flex;justify-content:space-between;gap:5px;padding:10px}footer button{min-height:42px;flex:1;font-size:15px}dialog p{font-size:16px;line-height:1.3;padding:0 15px;margin:6px auto 15px}button[hidden]{display:none}</style>
<main><h1>Can simple rules give rise to physics?</h1><a href="04-x-article.html">Read the article</a>　<a href="film/film.mp4">Watch the three-minute film</a><p>The 35 widescreen figures follow the article. Seven earlier clock illustrations appear separately below. Open any image, then swipe or use the arrow keys. Choose Still to hold the last frame.</p><section>'''+''.join(body)+'''</section></main><dialog><footer><button id="prev">Back</button><button id="play">Still</button><button id="next">Next</button><button id="exit">Close</button></footer><img id="large" alt=""><p></p></dialog><script>
const q=s=>document.querySelector(s),dlg=q("dialog"),cards=[...document.querySelectorAll("section button")];let i=0;
function show(n,move=!matchMedia("(prefers-reduced-motion: reduce)").matches){
 i=(n+cards.length)%cards.length;const b=cards[i],im=b.querySelector("img");
 q("#large").src=move&&b.dataset.media?b.dataset.media:im.src;q("#large").alt=im.alt;q("dialog p").textContent=im.alt;
 q("#play").hidden=!b.dataset.media;q("#play").textContent=move?"Still":"Play";
 if(!dlg.open)dlg.showModal();dlg.scrollTop=0}
cards.forEach((b,n)=>b.onclick=()=>show(n));q("#exit").onclick=()=>dlg.close();
q("#play").onclick=()=>show(i,q("#play").textContent==="Play");
q("#prev").onclick=()=>show(i-1);q("#next").onclick=()=>show(i+1);
dlg.onkeydown=e=>{if(e.key==="ArrowLeft")show(i-1);if(e.key==="ArrowRight")show(i+1)};
let start;
dlg.ontouchstart=e=>start=e.touches[0];
dlg.ontouchend=e=>{if(!start)return;let end=e.changedTouches[0],x=end.clientX-start.clientX;if(Math.abs(x)>55&&Math.abs(x)>Math.abs(end.clientY-start.clientY))show(i-Math.sign(x));start=null};
dlg.onclose=()=>q("#large").removeAttribute("src");
</script></html>'''
(root/'gallery.html').write_text(doc)
