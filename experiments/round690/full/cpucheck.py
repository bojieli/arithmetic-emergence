from score import load,np
for cpu,gpu in [('axis.txt','axis_gpu.txt'),('generic_cpu.txt','plus_gpu.txt')]:
    a,b=load(cpu),load(gpu)
    assert a.shape==b.shape==(31,24)
    np.testing.assert_allclose(a[:,:23],b[:,:23],atol=1e-8,rtol=1e-8)
    print(cpu,gpu,'max absolute error',abs(a[:,:23]-b[:,:23]).max())
