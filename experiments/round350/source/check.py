from score import *
o=json.loads(Path('results.json').read_text())
for key,z in o.items():
 t=z['terms'];peak=max(z['bands'],key=lambda x:x[2])
 print(key,'f/q cancellation cosine',round(z['ratio'],7),round(z['cross']/(t[0]*t[1]+1e-90),6),'detector/q',round(t[5]/t[0],6),'error/detector',round(z['delta']/t[5],7),'peak bin',peak[0],round(peak[6],6),'max bin ratio',round(max(x[6]for x in z['bands']),6))
for key in ['box','wall','sync','fine']:
 _,S,A=load(key);t,q,f,v,d,b,M=A
 def smooth(a):
  l=round(8/(t[1]-t[0]))
  return [sum(a[j:j+l])/l for j in range(0,len(a)-l,l)]
 print(key,'8-unit relative residual',rms(smooth([x+y-z for x,y,z in zip(q,f,v)]))/rms(smooth(v)))
