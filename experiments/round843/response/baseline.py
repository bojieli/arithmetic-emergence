import sys
sys.argv=['baseline.py','.5','.0625']
exec(open('run.py').read().split('q=subprocess')[0])
q=subprocess.check_output(['./wave',str(L),str(h),str(dt),str(T),'0'],input=b''.join(pre))
np.save('half.npy',np.frombuffer(q,'d').reshape(T+1,2,125))
