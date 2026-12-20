"""Bilingual 16:9 editorial graphic for the X article."""
from math import sin, cos, exp, pi, tau
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import kit as g
from kit import line, circle, path, shade, txt, W, C, A, BG, D, M

root = g.folder.parents[1]
latin = g.font

@lru_cache(None)
def han(s,b=True):
    return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',int(s*g.S),index=2 if b else 0)

def wave(x):
    for j in range(20):
        pts=[]
        for i in range(421):
            u=(i-210)/210
            pts.append((x+i-210,525+107*exp(-2.7*u*u)*sin(8*u+j*.15)))
        path(pts,shade('#0c314b',C,j/19),3)
    for i in range(-6,7):
        u=i/6
        circle(x+210*u,525+107*exp(-2.7*u*u)*sin(8*u+2.85),6,W)

def core(x):
    for i in range(43):
        r=54+i*3.85
        pts=[]
        for j in range(181):
            a=tau*j/180
            t=r*(1+.15*cos(3*a+i*.14))
            pts.append((x+t*cos(a),525+t*.59*sin(a)))
        path(pts,shade(A,'#472e28',i/45),2.8)
    for r in range(37,0,-1):
        circle(x,525,r,shade('#0b162b',A,exp(-(r/16)**2)))
    circle(x,525,7,W)

def attraction(x):
    # Shared outer contours and two local field minima.
    for j in range(9):
        a,b=164+j*9,58+j*8
        path([(x+a*cos(t/180*tau),525+b*sin(t/180*tau)*(1-.34*cos(2*t/180*tau+pi)))
              for t in range(181)],shade('#174e68','#10263e',j/8),3)
    for sign in (-1,1):
        cx=x+sign*131
        for i in range(12,0,-1):
            r=9+6*i
            circle(cx,525,r,BG,shade(C,'#144966',i/13),3)
        for r in range(21,0,-1):
            circle(cx,525,r,shade(BG,C,exp(-(r/14)**2)))
        circle(cx,525,7,W)
        g.arrow(cx-sign*39,525,x+sign*16,525,W,7,21)

def draw(zh):
    g.S=2
    g.im=Image.new('RGB',(3840,2160),BG)
    g.d=ImageDraw.Draw(g.im)
    g.font=han if zh else latin
    def pick(a,b):return a if zh else b
    txt(960,105,pick('用 GPT-6.3 Astra 和 32 张 GPU 模拟宇宙','Simulating universes with GPT-6.3 Astra and 32 GPUs'),47,A,True)
    txt(960,242,pick('宇宙的本质是计算吗？','Is the universe a computation?'),122,W,True,'mm',1750)
    line(86,361,1834,361,D,2)
    for x in (665,1255):line(x,402,x,991,D,2)
    wave(370)
    core(960)
    attraction(1550)
    rows=[
        ('能从波中发现乘法吗？','How can waves reveal\nmultiplication?',
         '125 个探测器的读数\n让我们反推出乘法规则','Readings from 125 sensors\nrevealed the rule.'),
        ('粒子为什么能稳定存在？','What keeps particles\ntogether?',
         '守恒律能阻止波团\n彻底散成自由波','Conservation can prevent\ncomplete dispersal.'),
        ('物质为什么会互相吸引？','Why does matter\nattract matter?',
         '波团改变了周围的场\n使另一个波团向它靠近','Each wave packet changes the field\nand draws the other closer.')]
    for i,(q,en,a,ans) in enumerate(rows):
        x=370+590*i
        txt(x,738,pick(q,en),55 if zh else 51,W,True,'mm',550)
        line(x-29,822,x+29,822,[C,A,C][i],5)
        for j,part in enumerate(pick(a,ans).split('\n')):
            txt(x,896+j*62,part,46 if zh else 40,[C,A,C][i],True,'mm',540)
    g.im.resize((1920,1080),Image.Resampling.LANCZOS).save(root/('cover-zh.png' if zh else 'cover.png'))
for cn in (False,True): draw(cn)
