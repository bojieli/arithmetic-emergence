from shift import *
with open('feedback.csv','w') as f:
    out=csv.writer(f)
    out.writerow('k h dt amp model v omega rest ratio target shift v_rest v_full measured measured_shift error scalar_rest scalar_move'.split())
    import subprocess
    D=load()
    for h,dt0 in [(.16,.032),(.08,.016),(.08,.008)]:
        for k in (1,2):
            target=read(weak(k,1.6*mass[k]))[1]/read(weak(k,0))[1]
            for amp in [.03,.01,.003,.001]:
                if h<.16 and amp!=.03:continue
                obs=read(D[2,k,.004,amp,True]);base=read(D[2,k,.004,amp,False])
                meas=obs[1]/base[1]
                for model in [2,3,1,0]:
                    def test(moving):
                        a=np.frombuffer(subprocess.check_output(['./feedback',str(k),str(moving),str(model),str(amp),str(h),str(dt0)]),dtype=float).reshape(81,250,3)
                        return read((a[:,:,0]+1j*a[:,:,1])*1e-5/amp),a[:,:,2].min()
                    b,s0=test(0);u,s1=test(1)
                    out.writerow([k,h,dt0,amp,model,*u[:2],b[1],u[1]/b[1],target,u[1]/b[1]-target,b[0],obs[0],meas,meas-target,u[1]/b[1]-meas,s0,s1])
                    f.flush()
