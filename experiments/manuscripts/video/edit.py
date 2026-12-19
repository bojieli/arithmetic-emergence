"""Render the silent three-minute film from the manuscript illustrations."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from functools import lru_cache
from subprocess import Popen,PIPE,run

import os,sys
os.chdir(Path(__file__).resolve().parent)
fps=24
seconds=10
W,H=1920,1080
navy,ivory,teal,rust='#122f42','#fcfaf5','#087f76','#ba4c2c'
mint,coral,muted='#79e1ca','#ffac8c','#b9cfd6'
# Chapter, editorial question, caption, source illustration, evidence.
scenes=[
('THE QUESTION','Can arithmetic explain matter, time and gravity?',
'Stephen Wolfram’s work inspired my belief that the universe is computational. I wanted to test what simple rules could explain.',None,''),
('THE EXPERIMENT','What could we test in two days?',
'I spent hours discussing the idea with GPT-6.3 Astra. Then we ran two days of experiments using up to 32 GPUs.',None,''),
('ARITHMETIC','What changes when I reverse two steps?',
'Each point has a counter. A step up adds the horizontal coordinate to it. The paths end at one spot with different counts.','algebra/order.gif','RULE   /   125 internal states'),
('ARITHMETIC','Where does multiplication appear?',
'After three steps right, each step up adds three. Two steps up give six. Our counter wraps around at five, leaving one.','algebra/product.gif','RULE   /   Arithmetic modulo five'),
('ARITHMETIC','Could an observer tell the rules apart?',
'The steps connect states that carry waves. Two systems had identical frequencies, yet a tap gave 18 distinct readings in one and 39 in the other.','algebra/inference.gif','SIMULATION   /   Ideal linear waves'),
('MATTER','Can a diffuse cloud form a core?',
'We gave a spherical cloud of energy an internal rotation. Interacting waves gathered near the center. Free waves spread out.','matter/formation.gif','SIMULATION   /   Prepared initial state'),
('MATTER','How long does the core last?',
'After 100 million simulated time units, this core retained 78% of its early energy. It was still losing energy. Its lifetime remains unknown.','matter/survival.png','MEASUREMENT   /   One selected run'),
('ENTROPY','Can order and entropy grow together?',
'Both models formed energy peaks. Only the nonlinear rule made the momenta much more typical. This measures one part of entropy.','entropy/entropy.gif','CONTROL   /   Eight reversible runs per model'),
('SPEED','Can different local speeds average out?',
'Broad pulses traveled at nearly the same speed on two lines with varying bonds. They moved apart on uniform lines.','speed/propagation.gif','SIMULATION   /   Four independent lines'),
('SPEED','Does every direction give the same speed?',
'Each line follows the same statistical rule. But when neighboring lines share a pattern, speeds can differ by 31% across directions.','speed/correlations.gif','CALCULATION   /   Long waves in two dimensions'),
('TIME','Can we recover time from snapshots?',
'We hid the timestamps on three wave measurements. The equations picked out the middle snapshot. Both directions of time still fit.','clocks/order-time.gif','SIMULATION   /   Known equations of motion'),
('CLOCKS','Can a moving field serve as a clock?',
'We used relativity to prepare a moving wave. In this uniform model, it ticked at 66% of the resting rate, as predicted.','clocks/dilation.gif','SIMULATION   /   Motion at 75% of wave speed'),
('CLOCKS','How closely did the clocks agree?',
'We tracked three returning clocks and corrected their readings. For all three, the RMS error fell below 0.3% of the peak predicted shift.','clocks/comparison.png','MEASUREMENT   /   Root mean square error'),
('CLOCKS','Does the rule hold throughout the trip?',
'One clock gained too much time on the return. With the incoming wave we assumed, no change of path could explain it.','clocks/return.gif','TEST   /   Mixed clock on a near return'),
('GRAVITY','Do two cores attract each other?',
'The two cores moved closer. We tested seven starting distances. The acceleration fell roughly as the inverse square of distance.','gravity/gravity.gif','SIMULATION   /   Relative acceleration'),
('GRAVITY','Does this gravity bend light?',
'The model’s neutral signal travels straight through the exterior field. General relativity predicts bending. This scalar theory misses that effect.','gravity/light.gif','THEORY   /   Analytic comparison'),
('DIMENSIONS','Why three dimensions of space?',
'For one shared geometry, a fourth-power interaction fits three spatial dimensions. A sixth-power interaction fits two. We still supply the interaction.','gravity/dimensions.png','THEORY   /   Conditional on a common geometry'),
('OPEN QUESTION','Can one model do all of this?',
'We found these results in related models with different assumptions. I still want to know which physical laws the arithmetic alone can explain.',None,'')
]
assert len(scenes)*seconds==180
@lru_cache(None)
def face(size,kind='regular'):
    if kind=='title':return ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia.ttf',size)
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index={'regular':7,'medium':5,'bold':0,'demi':2}[kind])
def txt(d,x,y,s,size,color=ivory,kind='medium',maxw=None):
    f=face(size,kind)
    if maxw:assert f.getlength(s)<=maxw,(s,f.getlength(s))
    d.text((x,y),s,font=f,fill=color,anchor='la')
def lines(s,f,w):
    a=['']
    for term in s.split():
        line=(a[-1]+' '+term).strip()
        if f.getlength(line)<=w:a[-1]=line
        else:a.append(term)
    # Keep the last word from standing alone.
    if len(a)>1 and ' ' in a[-2] and len(a[-1].split())==1:
        rest,word=a[-2].rsplit(' ',1)
        if f.getlength(word+' '+a[-1])<=w:a[-2],a[-1]=rest,word+' '+a[-1]
    return a
def para(d,x,y,s,w,sz,kind,color,leading,end):
    for size in range(sz,29,-1):
        a=lines(s,face(size,kind),w)
        step=round(size*leading)
        if y+step*len(a)<=end:break
    assert y+step*len(a)<=end
    for j,line in enumerate(a):txt(d,x,y+j*step,line,size,color,kind,w)
    print(size,len(a),end=' ')
    return y+step*len(a)
def panel(i):
    chapter,q,body,file,src=scenes[i]
    out=Image.new('RGB',(W,H),navy);d=ImageDraw.Draw(out)
    x=68
    print('\n',i+1,end=' ')
    txt(d,x,69,chapter,32,mint,'bold')
    if file:
        d.rectangle((747,0,W,H),fill=ivory)
        y=para(d,x,178,q,615,66,'title',ivory,1.15,463)
        d.rectangle((x,y+34,x+87,y+40),fill=coral)
        para(d,x,y+92,body,615,43,'medium',ivory,1.31,930)
        txt(d,811,42,src,30,teal,'demi',1065)
        d.line((811,105,1856,105),fill='#b4cbc7',width=2)
    else:
        y=para(d,x,187,q,1035,93,'title',ivory,1.18,562)
        d.rectangle((x,y+30,x+109,y+38),fill=coral)
        para(d,x,y+105,body,1010,52,'medium',ivory,1.31,941)
        if i==0:
            # First sequence from (0,0,0) through three X steps then two Y steps.
            for a in range(5):
                for b in range(5):
                    xx,yy=1215+a*141,781-b*141
                    if a<4:d.line((xx,yy,xx+141,yy),fill='#335569',width=3)
                    if b<4:d.line((xx,yy,xx,yy-141),fill='#335569',width=3)
                    d.ellipse((xx-10,yy-10,xx+10,yy+10),fill=muted)
        else:
            labels=[('01','Arithmetic','Steps and wave signals'),('02','Matter','Formation and survival'),('03','Time and gravity','Clocks and attraction')] if i==1 else [('01','What we supplied','States and interactions'),('02','What we measured','Motion and clock rates'),('03','What remains open','A shared physical law')]
            for j,(n,h,s) in enumerate(labels):
                y=212+j*223
                d.line((1195,y,1833,y),fill='#528292',width=2)
                txt(d,1195,y+34,n,30,coral,'bold')
                txt(d,1264,y+22,h,47,mint,'demi',575)
                txt(d,1264,y+94,s,37,ivory,'regular',575)
    txt(d,x,970,f'{i+1:02}   /   18',31,muted,'demi')
    for k in range(18):
        xx=250+24*k
        d.rectangle((xx,993,xx+17,999),fill=coral if i==k else mint if i>k else '#4d6a78')
    return out
def still(i):
    im=panel(i)
    if scenes[i][3]:
        add(im,Image.open('../visuals/'+scenes[i][3].replace('gif','png')))
    elif i==0:tap(im,8)
    return im
def tap(im,t):
    path=[(1215,781),(1356,781),(1497,781),(1638,781),(1638,640),(1638,499)]
    d=ImageDraw.Draw(im)
    for j,((x,y),(u,v)) in enumerate(zip(path,path[1:])):
        frac=min(1,max(0,(t-1-j*1.29)/.90))
        frac=frac*frac*(3-2*frac)
        if frac>0:
            c=mint if j<3 else coral
            a,b=round(x+frac*(u-x)),round(y+frac*(v-y))
            d.line((x,y,a,b),fill=c,width=11)
            d.ellipse((a-15,b-15,a+15,b+15),fill=c)
    d.ellipse((1197,763,1233,799),fill=ivory)
def add(bg,im):
    p=ImageOps.contain(im.convert('RGB'),(1137,927),Image.Resampling.LANCZOS)
    bg.paste(p,(1333-p.width//2,582-p.height//2))
def frames(i):
    bg=panel(i)
    file=scenes[i][3]
    if file:
        source=Image.open('../visuals/'+file)
        dest=0
        for j in range(getattr(source,'n_frames',1)):
            source.seek(j);dest+=source.info.get('duration',10000)
            img=bg.copy();add(img,source)
            stop=min(240,round(dest*fps/1000))
            if j==0:start=0
            for f in range(start,stop):yield img
            start=stop
        assert dest<=10000
        for f in range(start,240):yield img
    else:
        for f in range(240):
            im=bg.copy()
            if i==0:tap(im,f/fps)
            elif i in (1,17):
                # Reveal the three lines in sequence while leaving the captions visible.
                for j in range(3):
                    alpha=max(0,min(1,(f-10-45*j)/14))
                    if alpha<1:
                        y=212+j*223
                        area=(1170,y,1900,y+180)
                        im.paste(Image.blend(Image.new('RGB',(730,180),navy),bg.crop(area),alpha),area)

            yield im
def fmt(n):
    return '00:%02d:%02d,000'%divmod(n,60)
def docs():
    def splitcue(s):
        if len(s)<=44:return s
        ws=s.split()
        candidates=[(' '.join(ws[:k]),' '.join(ws[k:])) for k in range(1,len(ws))]
        a,b=min(candidates,key=lambda z:max(map(len,z))-(5 if z[0].endswith(('.',',','?')) else 0))
        assert max(map(len,(a,b)))<=44,s
        return a+'\n'+b
    script='';srt=''
    for i,(ch,q,b,src,typ) in enumerate(scenes):
        t=i*10
        script+=f'## {fmt(t)[3:8]}  {q}\n\n{b}\n\n'
        if src:script+=f'[{typ}](../visuals/{src})\n\n'
        # One question cue and two balanced sentence fragments on screen.
        ws=b.split()
        cut=min(range(1,len(ws)),key=lambda j:abs(len(' '.join(ws[:j]))-len(b)/2)-(13 if ws[j-1].endswith('.') else 5 if ws[j-1].endswith(',') else 0))
        for idx,(a,e,s) in enumerate([(t,t+2,q),(t+2,t+6,' '.join(ws[:cut])),(t+6,t+10,' '.join(ws[cut:]))]):
            srt+=f'{i*3+idx+1}\n{fmt(a)} --> {fmt(e)}\n{splitcue(s)}\n\n'
    Path('intro.srt').write_text(srt)
    Path('transcript.md').write_text('# Can arithmetic explain matter, time and gravity?\n\n'+script)
def preview():
    proof=Image.new('RGB',(3*592,6*333))
    for i in range(len(scenes)):
        im=still(i)
        if i==0:im.save('cover.png')
        proof.paste(im.resize((592,333),Image.Resampling.LANCZOS),((i%3)*592,(i//3)*333))
    proof.save('proof.jpg',quality=90)
def render():
    cmd='ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size 1920x1080 -framerate 24 -i pipe:0 -an -filter_threads 2 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -threads 4 -preset veryfast -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 48 -movflags +faststart new.mp4'.split()
    with Popen(cmd,stdin=PIPE) as p:
        for i in range(len(scenes)):
            count=0
            for f,img in enumerate(frames(i)):
                count+=1
                # Running time is local to the selected chapter.
                img=img.copy()
                draw=ImageDraw.Draw(img)
                draw.rectangle((68,1046,673,1050),fill='#335569')
                draw.rectangle((68,1046,68+round(605*(f+1)/240),1050),fill=mint)
                if i and f<6:
                    img=Image.blend(last,img,(f+1)/6)
                p.stdin.write(img.tobytes())
            last=img
            assert count==240
            print('encoded',flush=True)
        p.stdin.close()
        assert p.wait()==0
    Path('new.mp4').replace('intro.mp4')
    run('ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,pix_fmt -show_entries format=size intro.mp4'.split(),check=True)
if __name__=='__main__':
    docs();preview()
    if '--preview' not in sys.argv:render()
