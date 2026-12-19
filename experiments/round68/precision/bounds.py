"""Analytic per-cell threshold margins and independent convex checks."""
import math,json
from pathlib import Path
A=.01*math.exp(-5)
tau=math.sqrt(1e-9);M=A/math.sqrt(2)
L=A*(1+math.sqrt(5))/5
eps=(L-math.sqrt(L*L-.96*(M*M-tau*tau)))/.96
false=tau*5/(2*math.sqrt(6))
v=[A*math.cos(j*math.tau/5) for j in range(5)]
def scale(z):
 avg=sum(z)/5
 return math.sqrt(sum((x-avg)**2 for x in z)/5)
def worst(e):
 # Minimize the squared distance from a common scalar to the five intervals.
 lo=min(v)-e;hi=max(v)+e
 for _ in range(100):
  c=.5*(lo+hi)
  z=[min(max(c,x-e),x+e) for x in v]
  if sum(z)>5*c:lo=c
  else:hi=c
 return scale(z)
def false_signal(e):
 return max(scale([e if (j>>i)&1 else -e for i in range(5)]) for j in range(32))
assert eps<min(x for x in v if x>0)/.8
assert abs(worst(eps)-tau)<1e-17
assert abs(false_signal(false)-tau)<1e-17
assert worst(eps*.999)>tau>worst(eps*1.001)
assert false_signal(false*.999)<tau<false_signal(false*1.001)
r=dict(amplitude=A,threshold=tau,edge_rms=M,rms_margin=M-tau,rms_optimal=M/2,
      max_component_false_threshold=false,max_component_miss_threshold=eps,
      max_component_ambiguity=(max(v)-min(v))/4,minimum_source_amplitude=math.exp(5)*math.sqrt(2)*tau,
      half_amplitude_effective_radius=math.sqrt(10*math.log(.005**2/(2*tau*tau))),
      levels=[dict(bits=k,step=2.**-k,component=2.**(-k-1),minimum=worst(2.**(-k-1)),maximum_false=false_signal(2.**(-k-1))) for k in (15,14,13)])
print(r)
Path('bounds.json').write_text(json.dumps(r,indent=1)+'\n')
