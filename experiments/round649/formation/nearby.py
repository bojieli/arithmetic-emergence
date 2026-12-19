from run import *
batch([config('new'+str(W),W=W,E=E) for W,E in [(70,14),(50,13),(40,12),(30,11.2)]]+[config('noise70',W=70,E=14,noise=1e-5)])
