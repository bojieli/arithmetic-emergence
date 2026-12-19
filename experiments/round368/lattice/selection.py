from batch import *
def selected(R,N,T,which=(1,2,-1)):
 return [job({1:'longcancel',2:'longcontrol',-1:'longboost'}[amp]+str(R),R,N,T,amp=amp,exe='selective') for amp in which]
if __name__=='__main__':run(selected(16,230,8000))
