"""Plot the paired original-rule runs from R462, each relative to its own start."""
from functools import lru_cache
from PIL import ImageFont
import numpy as np
import canvas as c

def median_change(name):
    rows = c.read(c.ROOT/'round462'/'entropy'/name)
    runs = {}
    for row in rows:
        if row['rule']=='orig' and float(row['dt'])==.05 and row['t'].isdigit():
            runs.setdefault(row['seed'], {})[int(row['t'])]=float(row['S'])
    assert len(runs)==8
    return np.median([[run[t]-run[0] for t in range(0,61,5)] for run in runs.values()],axis=0)

past=median_change('backward_traces.csv')
future=median_change('traces.csv')
print(past,future)
def draw(t):
    c.start(None,pick('时间方向','Time reversal'),
            pick('从左往右看，统计熵先降后升','Read left to right. Entropy falls, then rises.'),
            pick('纵轴表示动能分配的统计熵相对零时刻的变化。每个点是八次实验的中位数。','Change in entropy of the kinetic energy split. Each dot is the median of eight runs.'))
    X,Y=c.axes((-60,60),(-.10,2.85),list(range(-60,61,15)),[0,1,2,2.5],
               pick('统计熵的变化','Entropy change'),box=(122,252,1318,605))
    c.label(721,690,pick('模拟时间','Simulation time'),c.M,31,'mm')
    c.label(510,198,pick('零时刻之前','Before zero'),c.A,33,'mm')
    c.label(930,198,pick('零时刻之后','After zero'),c.C,33,'mm')
    c.line(X(0),242,X(0),610,c.M,2)
    values=np.r_[past[:0:-1],future]
    n=round(t*24)
    for j in range(n+1):
        u,v=X((j-12)*5),Y(values[j])
        col=c.A if j<=12 else c.C
        if j:
            c.line(X((j-13)*5),Y(values[j-1]),u,v,col,5)
        c.circle(u,v,8,col)
    if n>=12:
        c.circle(X(0),Y(0),10,c.W)
        c.label(540,554,pick('最低点','Minimum'),c.W,30,'mm')

for zh in (False,True):
    def pick(z,e):return z if zh else e
    if zh:
        c.HERE=c.VIS.parent/'zh'/'figures'
        @lru_cache(None)
        def font(size,bold=True):
            return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',int(size*c.g.S),index=2 if bold else 0)
        c.g.font=font
    c.animate('timearrow',draw,25,165)
