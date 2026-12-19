from pathlib import Path
s=Path('finite.cpp').read_text().replace('if(source){','if(true){').replace('amp*B[j]', '(source?amp:1.)*B[j]').replace('v[j]=(1-mask[i])','double g=source?mask[i]:0;v[j]=(1-g)').replace('+mask[i]*(.5','+g*(.5').replace('V B(N*L),C(N*L);','V B(N*L),C(N*L),direct(N*L);').replace('translate(Y,C,code&2);','''translate(Y,C,false);translate(S,direct,false);
  for(int j=0;j<N*L;j++)C[j]+=direct[j];''')
Path('receiver.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./finite'","'./receiver'").replace('T=1080','T=800').replace('L=int(1640','L=int(1180')
s=s.replace("for tag in ['weak','mixed']:","for tag in ['weak',sys.argv[9]]:")
i=s.index(' records.append')
s=s[:i]+''' def phase(q):
  w=mode(q)
  return np.r_[0,np.cumsum(np.angle((w[:-1].conj()*w[1:]).sum(1)))]
 ref=phase(R);obs=phase(R+Z+C)
 records.append([CubicSpline(ref,t,extrapolate=False)(obs)-t,ref,obs,C.mean(1)])
np.savez_compressed(f'recv{sys.argv[9]}_{sys.argv[8]}_{sys.argv[7]}_{sys.argv[5]}_{h}_{dt}.npz',t=t,x=records)
'''
Path('recv.py').write_text(s)
