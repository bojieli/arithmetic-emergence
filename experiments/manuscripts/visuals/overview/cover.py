from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv
base=Path(__file__).resolve().parents[2]
lines=['I Gave GPT-6.3 Astra','32 GPUs to Investigate','Whether the Universe','Could Be Computational']
assert ' '.join(lines)==(base/'04-x-article.md').read_text().splitlines()[0][2:]
data=list(csv.DictReader((base/'visuals/algebra/detectors.csv').open()))
assert len(data)==125
S=2
im=Image.new('RGB',(1800*S,900*S),'#102f42')
d=ImageDraw.Draw(im)
def text(x,y,s,n,col,face='Arial Bold'):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+face+'.ttf',n*S)
 assert d.textlength(s,font=f)+x*S<1770*S
 d.text((x*S,y*S),s,font=f,fill=col,anchor='lt')
def line(x,y,a,b,col,w=2):d.line((x*S,y*S,a*S,b*S),fill=col,width=w*S)
mint='#86e8d0';cream='#fcfaf5';coral='#ffac8c'
text(90,98,'ARITHMETIC AND PHYSICS',30,mint)
line(90,170,1710,170,'#537581')
for i,s in enumerate(lines):text(86,246+119*i,s,84,mint if i==1 else cream,'Georgia')
for i,(key,label,col) in enumerate([('heisenberg','Heisenberg group',mint),('carry','Carry group',coral)]):
 y=410+i*260
 text(1160,y-166,label,31,col)
 line(1160,y,1710,y,'#628492')
 for j,val in enumerate(sorted([float(r[key]) for r in data],reverse=True)):
  x=1160+j*4.4
  line(x,y,x,y-val*114,col,2)
  d.ellipse(((x-2)*S,(y-val*114-2)*S,(x+2)*S,(y-val*114+2)*S),fill=col)
line(90,753,1710,753,'#537581')
text(90,792,'Two systems with identical frequencies give different responses at 125 detectors.',35,cream,'Arial')
im.resize((1800,900),Image.Resampling.LANCZOS).save(base/'cover.png')
