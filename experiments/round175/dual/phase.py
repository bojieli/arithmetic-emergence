from run import *
Path('challenge').mkdir(exist_ok=True)
J=[('challenge/h%d'%i,(0,26.2,34),makejob(i%5,0,0,11051037+i*6791),40)for i in range(10)]
if __name__=='__main__':run(J)
