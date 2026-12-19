from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,zipfile
d=Path.cwd()
with TemporaryDirectory() as tmp:
 f=Path(tmp)/'test.html'
 s=Path('index.html').read_text()
 f.write_text(s.replace('</body>','''<script>
window.addEventListener('load',()=>{
const ok=[...document.images].slice(0,6).every(i=>i.complete&&i.naturalWidth>=1600);
const narrow=document.documentElement.scrollWidth<=window.innerWidth;
let html,plain;
document.execCommand=()=>{
const e=new Event("copy",{cancelable:true});e.clipboardData={setData:(k,v)=>k=='text/html'?html=v:plain=v};
document.dispatchEvent(e);return true};
copyStory();
const copied=(plain.match(/\\[Insert /g)||[]).length===5&&html.includes('https://')&&!html.includes('base64');
q('figure img').click();
const zoom=q('dialog').open;
document.body.setAttribute('data-verdict',[ok,narrow,copied,zoom].join('-'))
})
</script></body>'''))
 for w in [395,1200]:
    out=subprocess.check_output(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--disable-background-networking','--no-first-run','--no-default-browser-check','--user-data-dir='+tmp+'/chrome','--window-size='+str(w)+',860','--virtual-time-budget=2500','--dump-dom',f.as_uri()],stderr=subprocess.DEVNULL,timeout=30,text=True)
    print(w,out.split('<body')[1][:90]);assert 'true-true-true-true' in out
with zipfile.ZipFile('../../X-echo-article.zip') as z:
 assert z.testzip() is None
 assert len([k for k in z.namelist() if k.endswith('.png')])==6
