from launch import *
jobs=[('fine',w,4,1,.05,200,15000) for w in [.394591845,.407,.4089,.412,.414]]
jobs+=[('fine',w,4,1,.025,200,5000) for w in [.394591845,.407,.4089,.412,.414]]
jobs+=[('fine',w,4,.5,.05,200,2500) for w in [.394591845,.407,.4089,.412,.414]]
jobs+=[(tag,w,N,1,.05,cut,1600) for tag,N,cut in [('near',4,200),('wide',4,200),('near',5,200),('fine',4,100),('fine',4,300)] for w in [.394591845,.407,.4089,.412,.414]]
with ThreadPoolExecutor(5) as p:list(p.map(task,jobs))
