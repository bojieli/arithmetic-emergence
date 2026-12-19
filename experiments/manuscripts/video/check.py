"""Check encoded frames, dimensions, subtitle agreement and total runtime."""
from pathlib import Path
from subprocess import check_output, run
from edit import scenes
import json, hashlib
probe=json.loads(check_output('ffprobe -v error -of json -show_streams -show_format -count_frames intro.mp4'.split()))
s,=probe['streams']
assert (s['codec_name'],s['pix_fmt'],s['width'],s['height'],s['r_frame_rate'])==('h264','yuv420p',1920,1080,'24/1')
assert int(s['nb_read_frames'])==4320 and float(s['duration'])==180.0
data=Path('intro.mp4').read_bytes()
assert len(data)<65_000_000 and data.index(b'moov')<data.index(b'mdat')
print('Decoded 4,320 frames, 24 fps, 180 s, 1920 × 1080, H.264 yuv420p, silent, fast start.')
print(len(data),'bytes',hashlib.sha256(data).hexdigest())
def t(s):
    assert s.endswith(',000')
    h,m,sec=map(int,s[:-4].split(':'))
    return h*3600+m*60+sec
end=0
words=[]
for j,cue in enumerate(Path('intro.srt').read_text().strip().split('\n\n')):
    n,clock,*ls=cue.splitlines()
    assert int(n)==j+1 and 1<=len(ls)<=2 and max(map(len,ls))<=44
    a,b=map(t,clock.split(' --> '))
    assert a==end and b>a
    end=b
    words+=ls
assert end==180 and ' '.join(words)==' '.join(q+' '+b for _,q,b,_,_ in scenes)
print('All 54 contiguous subtitle cues match the 18 on-screen questions and captions.')
run(['ffmpeg','-loglevel','error','-y','-i','intro.mp4','-vf',r'select=eq(mod(n\,240)\,124),scale=512:288,tile=3x6','-frames:v','1','-q:v','2','decoded.jpg'],check=True)
