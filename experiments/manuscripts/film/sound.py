from pathlib import Path
import numpy as np,soundfile as sf,subprocess,os
from story import story
d=Path(os.environ.get('FILM_WORK','/tmp/fieldfilm'));sr=24000
v=np.zeros(sr*180);music=np.zeros_like(v)
def note(start,dur,f,vol,attack,decay):
 p=round(sr*start);t=np.arange(min(len(v)-p,round(dur*sr)))/sr
 tone=np.sin(2*np.pi*t*f)+.22*np.sin(2*np.pi*t*f*2.001)+.11*np.sin(2*np.pi*t*f*3.003)
 music[p:p+len(t)]+=vol*tone*(1-np.exp(-t/attack))*np.exp(-t/decay)*np.clip((dur-t)/.65,0,1)
def stamp(t):
 i=round(t*1000);return f'00:{i//60000:02}:{i//1000%60:02},{i%1000:03}'
srt=[];notes=['# Could the universe be computational?','']
for i,(title,a,b) in enumerate(story):
 notes.extend([f'## {i//5:02}:{12*i%60:02}  '+title,'',a+' '+b,''])
 for j,line in enumerate([a,b]):
  x,s=sf.read(d/f'{i}-{j}.wav');assert s==sr
  if len(x)>5.38*s:
   x=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(s),'-ac','1','-i','-','-af',f'atempo={len(x)/s/5.35}','-f','f32le','-'],input=x.astype('f').tobytes()),dtype='f')
  slot=12*i+6*j;p=round(sr*(slot+.32))
  x=x*.103/np.sqrt(np.mean(x*x));x=np.tanh(x*1.06)
  x[:200]*=np.linspace(0,1,200);x[-400:]*=np.linspace(1,0,400)
  v[p:p+len(x)]=x
  assert len(x)<sr*5.6
  srt.append(f'{2*i+j+1}\n{stamp(slot+.12)} --> {stamp(slot+5.92)}\n'+line+'\n')
 for chord in range(2):
  ti=12*i+6*chord
  keys=[[38,45,52,53,60],[34,41,48,53,57],[41,48,52,57,60],[36,43,50,52,55]][(2*i+chord)%4]
  if i==14:keys=[38,45,50,53,57]
  for j,key in enumerate(keys):
   f=440*2**((key-69)/12)
   note(ti+j*.08,9,f,.010 if j<3 else .005,1.25,5)
  for j in range(4):
   key=keys[2+(i+j*2)%3]+12
   note(ti+1.5*j+.06,3.8,440*2**((key-69)/12),.012 if j==0 else .006,.016,1.15)
music[-sr*4:]*=np.linspace(1,0,4*sr)
audio=np.stack([v+music,v+.86*music+.14*np.roll(music,357)],1)
sf.write(d/'audio.wav',audio*.93/np.max(abs(audio)),sr)
Path('film.srt').write_text('\n'.join(srt));Path('transcript.md').write_text('\n'.join(notes))
