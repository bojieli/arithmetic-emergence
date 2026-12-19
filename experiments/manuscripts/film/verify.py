from pathlib import Path
import json,subprocess,hashlib
from story import story
f=Path('film.mp4')
v,a=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
assert (v['width'],v['height'],v['nb_frames'],v['r_frame_rate'],v['codec_name'])==(1920,1080,'4320','24/1','h264')
assert a['codec_name']=='aac' and a['channels']==2 and float(v['duration'])==float(a['duration'])==180
assert [x.splitlines()[2] for x in Path('film.srt').read_text().strip().split('\n\n')]==[x for row in story for x in row[1:]]
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(f),'-map','0','-f','null','-'],check=True)
print('Decoded H264 1920x1080 4320 frames at 24 fps and 180 s stereo AAC. Checked 30 subtitle cues.')
print(hashlib.sha256(f.read_bytes()).hexdigest(),f.name)
