exec(open('scan.py').read().split("start=float")[0])
w=.335 if mode=='mass' else .3338
check(w)
print('y1',low(w,1,0))
