from PIL import Image,ImageSequence
from pathlib import Path
import numpy as np
for name in ['order','product','inference']:
    gif=Path(name+'.gif')
    a=Image.open(gif)
    assert a.size==(1024,836) and gif.stat().st_size<5000000 and a.info['loop']==0
    times=[];b=[]
    for f in ImageSequence.Iterator(a):
        times.append(f.info['duration'])
        if len(times) in [1,a.n_frames//2,a.n_frames]:
            b.append(f.convert('RGB').resize((480,392)))
    p=np.array(Image.open(name+'.png'),dtype=float)
    diff=np.abs(np.array(f.convert('RGB'))-p)
    assert diff.mean()<.75 and 6000<=sum(times)<=10000
    print(name,len(times),sum(times),'ms',gif.stat().st_size,'bytes',round(diff.mean(),4),'mean absolute channel difference')
    preview=Image.new('RGB',(480,392*3))
    for i,tile in enumerate(b):preview.paste(tile,(0,392*i))
    preview.save('/tmp/algebra_'+name+'.png')
