from main import execute
def jobs(d):
 j={f'gentle{d}-rest':(d,0,4,.6,240,24,.8,30,20,44,1)}
 for w,f in [(30,.8),(30,1.6),(10,1.6)]:
    j[f'gentle{d}-{w}-{int(f*10)}']=(d,.9*(10/w)**.5*.8/f,4,.6,240,24,f,w,20,w+14,1)
 return j
if __name__=='__main__':execute(jobs(4))
