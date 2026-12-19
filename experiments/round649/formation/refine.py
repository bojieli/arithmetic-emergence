from run import *
batch([config('space70',E=14,h=1,noise=1e-5),config('time70',E=14,dt=.05,noise=1e-5),config('long70',E=14,T=120000,noise=1e-5)]+[config('rnd'+str(seed),'random',E=14,seed=seed) for seed in range(650,653)])
