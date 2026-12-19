"""Static diagrams for the 125-field classical model and proposed observer tests."""
from PIL import Image, ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
from os import getenv
here=Path(__file__).resolve().parent
W=1024
S=3
BG='#fcfaf5'; N='#122f42'; T='#087f76'; R='#ba4c2c'
gray='#405966'; rule='#bdcecb'; soft='#e4f0eb'; sand='#f6e7de'
@lru_cache(None)
def font(size,style):
    fn={'bold':'Arial Bold','normal':'Arial','serif':'Georgia'}[style]
    return ImageFont.truetype(str(Path(getenv('FONTS','/System/Library/Fonts/Supplemental'))/(fn+'.ttf')),size*S)
def text(x,y,s,sz=34,ink=N,style='bold',anchor='mm'):
    p=x*S,y*S
    f=font(sz,style)
    box=d.textbbox(p,s,font=f,anchor=anchor)
    assert min(box[:2])>0 and box[2]<W*S and box[3]<H*S,(s,box)
    d.text(p,s,fill=ink,font=f,anchor=anchor)
def box(x,y,u,v,color,rad=18,edge=None,width=2):
    d.rounded_rectangle((x*S,y*S,u*S,v*S),radius=rad*S,fill=color,outline=edge,width=width*S)
def line(x,y,u,v,col=rule,width=2):
    d.line((x*S,y*S,u*S,v*S),fill=col,width=width*S)
def dot(x,y,r,col):
    d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col)
def start(h,title,sub):
    global im,d,H
    H=h
    im=Image.new('RGB',(W*S,H*S),BG)
    d=ImageDraw.Draw(im)
    text(44,57,title,53,N,'serif','lm')
    text(46,122,sub,34,gray,'normal','lm')
    line(44,167,980,167)
def save(tag):
    fn=here/(tag+'.png')
    im.resize((W,H),Image.Resampling.LANCZOS).save(fn,optimize=True)
    with Image.open(fn) as check:
        assert check.size==(W,H) and check.getpixel((0,0))==(252,250,245)
        check.load()
    print(tag,W,H,fn.stat().st_size)
def overview():
    start(1016,'Two kinds of field connections','Each site holds 125 real values in this classical field.')
    # Check the two internal graph edges, both taken from the middle vertex.
    x,y,z=(1,0,0)
    labels=[((x+1)%5,y,z),(x,y,z),(x,(y+1)%5,(z+x)%5)]
    assert labels==[(2,0,0),(1,0,0),(1,1,1)]
    for x,name in [(214,'Site A'),(810,'Site B')]:
        box(x-165,200,x+165,639,soft)
        text(x,245,name,39)
        line(x,329,x,565,T,7)
        for y,s in [(387,'X'),(505,'Y')]:
            dot(x,y,24,T)
            text(x,y,s,31,BG)
    for y,s in zip((326,446,566),map(str,labels)):
        line(214,y,810,y,R,7)
        for x in [214,810]:
            box(x-112,y-32,x+112,y+32,BG,31,T,3)
            text(x,y,s,35)
    text(512,380,'Same label',33,R)
    text(512,502,'Adjacent sites',32,R)
    text(512,680,'Three of the 125 internal labels are shown.',32,gray,'normal')
    line(44,723,980,723)
    for y,tag,desc,col in [
        (765,'Within a site','X and Y link different labels.',T),
        (819,'Between sites','Matching labels interact.',R),
        (895,'Assumed','Links, forces and evolution in time.',N),
        (951,'Measured','Wave speeds and clock readings.',N)]:
        text(46,y,tag,35,col,'bold','lm')
        text(344,y,desc,34,N,'normal','lm')
    line(44,855,980,855)
    save('overview')
def selection():
    start(1060,'Do some laws favor observers?','Test three abilities in separate experiments.')
    box(44,199,980,339,soft)
    text(512,242,'Vary the model',38,T)
    text(512,298,'Change the dimension or the spatial links.',35,N,'normal')
    text(46,398,'Task',38,N,'bold','lm')
    text(978,398,'Test question',35,gray,'normal','rm')
    line(44,435,980,435)
    for j,(tag,task,score) in enumerate([
        ('Memory','Write one bit. Read it later.','Is the bit intact?'),
        ('Local inference','Shuffle three snapshots.','Which came second?'),
        ('XOR','Send two signed pulses.','Do the signs differ?')]):
        y=503+j*133
        text(50,y-19,tag,37,T,'bold','lm')
        text(50,y+30,task,33,N,'normal','lm')
        text(976,y+4,score,34,N,'bold','rm')
        line(44,y+66,980,y+66)
    box(44,875,980,1018,sand)
    text(512,918,'Score each task independently',39,R)
    text(512,976,'Do scores vary with dimension or speed gaps?',35,N,'normal')
    save('selection')
if __name__=='__main__':
    overview()
    selection()
