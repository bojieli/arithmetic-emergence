from gpu import *
if __name__=='__main__':
    configs={'tiny':config(0,.001,2,128),'reduced':config(0,.001,2,128)}
    configs['tiny'].update(m=120,n=240)
    launch(configs)
