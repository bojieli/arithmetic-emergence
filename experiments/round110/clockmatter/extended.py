from gpu import *
def group(j):
    batches=[{'larger_positive':config(0,.001,1,128),'larger_negative':config(0,-.001,1,128),'larger_zero':config(0,0.,1,128)},
             {'weak_zero':config(1,0.,0,128),'weak_positive':config(1,.001,0,7232)},
             {'weak_negative':config(1,-.001,0,7232)},
             {'long_zero':config(0,0.,0,7232)},
             {'weak_long_zero':config(1,0.,0,7232)}]
    return batches[j]
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for j in map(int,sys.argv[1:]):
        batch=group(j)
        assert all(not Path(k+'.part').exists() for k in batch)
        launch(batch)
