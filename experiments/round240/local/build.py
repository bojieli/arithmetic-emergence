from pathlib import Path
s=Path('trans.py').read_text().split('def run(')[0]
s=s.replace('x=1.-v;y=x-v/T;P=[]','x=1.-v;y=x-v/T;P=[];trace=[y,x]').replace('x,x\n P=np.array','x,x\n  trace.append(x)\n P=np.array')
s=s.replace('np.cos(2*np.pi*(X.reshape(-1,1)*a+Y.reshape(-1,1)*b)/5)','np.cos(2*np.pi*X.reshape(-1,1)*a/5)*np.cos(2*np.pi*Y.reshape(-1,1)*b/5)')
s=s.replace('return J,g,error','return J,g,error,np.asarray(trace)')
s=s.replace('np.cos(2*np.pi*(i*a+j*b)/5)','np.cos(2*np.pi*i*a/5)*np.cos(2*np.pi*j*b/5)')
s=s.replace('stream=[];avg=[];local=[]','stream=[];avg=[];local=[];trace=[old[0,0,0],x[0,0,0]];imag=[]')
s=s.replace('  stream.append(q[:,0,0,0].real)','  stream.append(q[:,0,0,0].real)\n  trace.append(x[0,0,0]);imag.append(q[:,0,0,0].imag)')
s=s.replace(',np.array(stream)\n',',np.array(stream),np.asarray(trace),np.asarray(imag)\n')
Path('core.py').write_text(s)
