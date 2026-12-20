import base64,re,os
from pathlib import Path
from PIL import Image
os.chdir(Path(__file__).resolve().parent)
doc=Path('../04-x-article-zh.html').read_bytes()
frames=0
refs=[Path(f) for f in re.findall(r'^!.*?\((figures/[^)]+)\)',Path('article.md').read_text(),re.M)]
files=sorted(set(refs+[p.with_suffix('.png') for p in refs]))
assert len(files)==59
for p in files:
 assert base64.b64encode(p.read_bytes()) in doc,p
 with Image.open(p) as im:
  assert im.size==(1440,810)
  if p.suffix=='.gif':
   assert im.n_frames>1
   frames+=im.n_frames
   for i in range(im.n_frames):
    im.seek(i)
    im.load()
  else:im.load()
print('Chinese figures verified:',len(files),'files,',frames,'animation frames')
