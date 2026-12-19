from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import csv,os
P=Path('../../../round1091/memory')
G='#087f76';R='#ba4c2c';B='#fcfaf5';N='#122f42';T='#49616b'
img=Image.new('RGB',(2160,2580),B)
d=ImageDraw.Draw(img)
def label(x,y,s,size,col=N,align='lm',bold=True):
    root=Path(os.getenv('FONTS','/System/Library/Fonts/Supplemental'))
    f=ImageFont.truetype(str(root/('Arial Bold.ttf' if bold else 'Arial.ttf')),2*size)
    box=d.textbbox((x*2,y*2),s,font=f,anchor=align)
    assert box[0]>=0 and box[2]<2160,(s,box)
    d.text((2*x,2*y),s,fill=col,font=f,anchor=align)
def cell(x,y,w,h,c):
    d.rounded_rectangle(((x-w/2)*2,(y-h/2)*2,(x+w/2)*2,(y+h/2)*2),radius=15,fill=c)
label(49,49,'SIMULATION    /    ONE BIT OF MEMORY',30,G)
label(47,111,'Which dimensions retain the bit?',56)
label(49,172,'Correct reads for the less reliable rotation direction.',37,T,bold=False)
label(50,249,'Initial field',36)
for j in range(5):label(442+j*131,249,str(j+1)+'D',40,N,'mm')
cases=[('','peak','Width 70',800),('extra','peak','Width 70',3200),('fine','peak','Width 70',3200),('fine','narrow','Width 50',3200),('fine','rms','Equal RMS size',3200),('extra','linear','Linear field',3200)]
for i,(folder,mode,title,L) in enumerate(cases):
    y=326+100*i
    label(49,y-18,title,37)
    label(50,y+21,f'R = {L:,}    h = '+('0.5' if folder=='fine' else '2'),28,T,bold=False)
    a=[r for r in csv.DictReader(open(P/folder/'scores.csv')) if r['floor']=='fixed' and r['mode']==mode and r['window']=='30000']
    if folder=='fine' and mode=='peak':
        a+=[r for r in csv.DictReader(open(P/'final/scores.csv')) if r['d']=='4' and r['floor']=='fixed' and r['window']=='30000']
    for j in range(5):
        if folder=='fine' and j==0:
            cell(442,y,119,85,'#d9dfdb')
            label(442,y,'–',35,N,'mm')
            continue
        rows=[r for r in a if int(r['d'])==j+1]
        assert len(rows)==2
        c=min(int(r['correct']) for r in rows)
        ok=c>=96 and all(r['opposite']=='0' for r in rows)
        x=442+j*131
        cell(x,y,119,85,G if ok else R)
        label(x,y,f'{c/101:.0%}',37,B,'mm')
label(49,926,'Teal passes. Rust fails. Gray is untested.',39)
label(49,989,'Both directions need at least 96 of 101 correct reads',36,N,bold=False)
label(49,1036,'and no wrong signs from time 30,000 to 40,000.',36,N,bold=False)
label(49,1100,'Signals below 10% of the reference count as unread.',34,T,bold=False)
label(49,1164,'R is the outer radius.  h is the radial grid spacing.',34,T,bold=False)
label(49,1216,'The linear control uses width 70.',34,T,bold=False)
img.resize((1080,1290),Image.Resampling.LANCZOS).save('memory.png')
img.resize((420,502),Image.Resampling.LANCZOS).save('/tmp/memory1091.png')
