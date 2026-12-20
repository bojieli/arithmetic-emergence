"""Reachable lattice sites and radial binding results (round412/dimension)."""
from itertools import product
from functools import lru_cache
from PIL import ImageFont
import canvas as c

def growth(t):
    r = round(t * 6)
    c.start(None, pick('空间维数','Spatial dimension'),
            pick(f'最多走 {r} 步，能到达多少个位置？',f'How many sites are within {r} steps?'),
            pick('每步沿一个坐标轴走一格。橙色是起点，亮青色是刚刚能到达的位置。',
                 'One step moves one site along one axis. Gold marks the start. Bright dots are new sites.'))
    for d, x in enumerate((250,720,1190),1):
        c.label(x,208,pick(['直线','平面','三维空间'][d-1],['Line','Plane','3D space'][d-1]),c.W,36,'mm')
        points=[]
        for p in product(range(-6,7),repeat=d):
            dist=sum(map(abs,p))
            if dist>6:continue
            a,b,h=(*p,0,0)[:3]
            u,v=(a*30,b*26) if d<3 else ((a-b*.79)*29,(a*.42+b*.58-h)*26)
            points.append((a+b+h,u,v,dist))
        for _,u,v,k in sorted(points):
            c.circle(x+u,420+v,(5 if d==3 else 9) if k<=r else 2,
                     c.A if not k else c.C if k==r else '#3788a9' if k<r else c.D)
        count=sum(k<=r for *_,k in points)
        assert count == [2*r+1,2*r*(r+1)+1,(4*r**3+6*r*r+8*r+3)//3][d-1]
        c.label(x,654,str(count),c.C,56,'mm')

def binding():
    c.start(None,pick('空间维数','Spatial dimension'),
            pick('波团能留在原地吗？','Can a wave packet stay localized?'),
            pick('同一套方程，改变空间维数。这里的荷来自内部旋转。','Same radial model in each dimension. The charge comes from internal rotation.'))
    rows=[
        ('二维','2D','荷仍集中在原处','Charge stayed localized','周围的场缓慢变化','The field kept drifting'),
        ('三维','3D','荷再小也有束缚态','Binding at arbitrarily small charge','允许静态外场','A static exterior is possible'),
        ('四维','4D','荷足够大才有束缚态','Binding requires a minimum charge','允许静态外场','A static exterior is possible')]
    for x,z,e in [(148,'空间','Space'),(570,'波团','Wave packet'),(1120,'周围的场','Surrounding field')]:
        c.label(x,217,pick(z,e),c.M,32,'mm')
    for i,row in enumerate(rows):
        y=326+139*i
        c.rect(60,y-61,1380,y+61,'#12394b' if i==1 else '#10213b')
        for j,x in enumerate([148,570,1120]):
            c.txt(x,y,pick(*row[j*2:j*2+2]),38 if zh else 34,c.C if i==1 else c.W,True,'mm',[165,595,480][j])
    c.save('binding')

for zh in (False,True):
    def pick(z,e):return z if zh else e
    if zh:
        c.HERE=c.VIS.parent/'zh'/'figures'
        @lru_cache(None)
        def font(size,bold=True):
            return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',int(size*c.g.S),index=2 if bold else 0)
        c.g.font=font
    c.animate('growth',growth,7,850)
    binding()
