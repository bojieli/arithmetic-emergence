from pathlib import Path
import base64,subprocess
code=Path('analyze.py').read_text().split("if __name__")[0]+'''
import tempfile
tag='1_1_0.125_0_1_84'
a=np.memmap(tag+'.raw',dtype='<f8',mode='r',shape=(9601,5,388))
with tempfile.TemporaryDirectory(dir='/dev/shm') as temp:
 path=Path(temp)/(tag+'.raw')
 b=np.memmap(path,dtype='<f8',mode='w+',shape=(9601,5,513))
 b[:,:,:388]=a
 J=np.arange(125)
 w=np.sqrt(5)*(J//5%5==0)-1
 w/=np.sqrt(np.mean(w*w))
 om=np.loadtxt('params.txt')[:2].sum()
 t=np.arange(9601)*.5
 b[:,:,388:]=(np.cos(t[:,None]*om+2*np.pi*(J%5)/5)*w)[:,None,:]
 b.flush();del b
 out=analyze(str(path),1,.125,84)['rows']
 ref=json.loads(Path(tag+'.out').read_text())['rows']
 assert all(all(x[k]==v for k,v in y.items()) for x,y in zip(out,ref))
 print('matched rows',len(out),'band',out[0]['power'],'total',out[0]['total'])
 assert abs(out[0]['power']-.25)<1e-6 and abs(out[0]['total']-.25)<1e-10
'''
cmd='cd /dev/shm/ae1301 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
print(subprocess.check_output(['mier-connect','ssh','cloudml4','--',cmd]).decode())
