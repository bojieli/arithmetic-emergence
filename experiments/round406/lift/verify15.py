import ast
found=ast.literal_eval(open('fifteen.txt').readline().split(' ',1)[1])
n=15
def canon(f):
 return min(tuple((s*(f[(i+k*d)%n]-f[i]))%n for k in range(n)) for i in range(n) for d in [-1,1] for s in [-1,1])
for f in found:print(canon(f))
exec(open("size.py").read().split('for n in [')[0])
np.set_printoptions(precision=15)
print(test(15,np.array(found)))
