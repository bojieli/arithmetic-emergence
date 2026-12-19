from journey import halfdelays
dip=halfdelays([312,394])
allm=halfdelays([312,394,732,1778,184,290])
plans=[]
def compare(S,v,d,x,key,L=500,dt=.05):
    span=int(max(x)+d)
    plans.extend([(L,dt,S,v,d,x,key),(L,dt,S,v,span,[0],key+'wide'),(L,dt,S,v,d,[max(x)],[key+'raw'][0])])
compare(700,.02,160,dip,'dip')
compare(2100,.008,160,allm,'all')
