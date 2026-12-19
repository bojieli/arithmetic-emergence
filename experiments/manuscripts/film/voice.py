import os
os.environ['OMP_NUM_THREADS']='3'
from pathlib import Path
from story import story
import soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
import onnxruntime as ort
d=Path(os.environ.get('FILM_WORK','/tmp/fieldfilm'))
opt=ort.SessionOptions();opt.intra_op_num_threads=4;opt.inter_op_num_threads=1
session=ort.InferenceSession(str(d/'kokoro-v1.0.int8.onnx'),sess_options=opt,providers=['CPUExecutionProvider'])
tts=Kokoro.from_session(session,str(d/'voices-v1.0.bin'))
for i,(_,a,b) in enumerate(story):
 for j,line in enumerate([a,b]):
  f=d/f'{i}-{j}.wav'
  key=f.with_suffix('.line')
  if f.exists() and key.exists() and key.read_text()==line:continue
  text=line.replace('GPT-6.3 Astra','G P T six point three Astra').replace('32 GPUs','thirty two G P Us').replace('Wolfram’s',"Wolfram's")
  x,s=tts.create(text,voice='af_heart',speed=1.04,lang='en-us')
  k=np.flatnonzero(abs(x)>.003);x=x[max(0,k[0]-1000):k[-1]+2400]
  print(i,j,len(x)/s,flush=True)
  sf.write(f,x,s)
  key.write_text(line)
