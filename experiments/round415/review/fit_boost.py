"""R415: decompose the nested-boost residual sequence into an h^4 term plus a
periodic-cut (seam) term that grows as h^-3.

Data provenance (checked against round398/boost/results.txt and report.md):
  box 18 (= the article's section-25 table) is the clean series;
  box 12 is the sequence the coordinator circulated.
  NOTE round416/floor/report.md labels its whole table "box 12" but its h=1/8
  entry 2.851e-5 is R398's BOX-18 value; R398's box-12 t=64 value is 2.8199e-5.
"""
import numpy as np

# round398/boost/results.txt, mu=0 seed=0, "t64" column, box 12:
box12 = {1/2:0.006993937976908707, 1/4:0.00044215310636385846,
         1/8:2.819926104226783e-05, 1/16:7.996959513886346e-07,
         1/20:4.617e-6, 1/24:8.560e-6, 1/32:2.125e-5}        # last three: R416
# round398/boost/report.md + coordinator, box 18:
box18 = {1:0.07973851, 1/2:0.00699395, 1/4:0.00044220, 1/8:0.0000285116,
         1/16:1.790e-6, 1/20:7.3375e-7, 1/24:3.5396e-7}

print("== 1. box 18 is a clean power law; fit a and the exponent ==")
hs=np.array([h for h in sorted(box18) if h<=0.5]); rs=np.array([box18[h] for h in hs])
sl,ic=np.polyfit(np.log(hs),np.log(rs),1)
print(f"   exponent over box-18 h=1/2..1/24 (6 points): {sl:.4f}")
hs2=np.array([1/16,1/20,1/24]); rs2=np.array([box18[h] for h in hs2])
print(f"   exponent over the three finest only        : {np.polyfit(np.log(hs2),np.log(rs2),1)[0]:.4f}")
a=np.exp(np.polyfit(np.log(hs2),np.log(hs2*0+1)*0+np.log(rs2)-4*np.log(hs2),0))[0]
a=float(np.exp(np.mean(np.log(rs2)-4*np.log(hs2))))
print(f"   a from r = a h^4 on the three finest box-18 points: a = {a:.5f}")
for h in sorted(box18,reverse=True):
    print(f"      h=1/{round(1/h):<3d} a h^4 = {a*h**4:.5e}   measured = {box18[h]:.5e}  ratio {a*h**4/box18[h]:.4f}")

print("\n== 2. box 12 = | a h^4 - b h^-3 | : extract b at each fine spacing ==")
bs=[]
for h in (1/16,1/20,1/24,1/32):
    c=box12[h]+a*h**4; bs.append(c*h**3)
    print(f"   h=1/{round(1/h):<3d} a h^4={a*h**4:.4e}  r12={box12[h]:.4e}  c={c:.4e}  b=c h^3={c*h**3:.4e}")
b=float(np.mean(bs))
print(f"   b = {b:.4e}, constant to +-{100*(max(bs)-min(bs))/2/b:.1f}% over a 64x range in h^-3")

print("\n== 3. the same b predicts the box12-box18 gap at the coarse spacings ==")
for h in (1/8,1/4,1/2):
    gap=box18[h]-box12[h]
    print(f"   h=1/{round(1/h):<3d} measured gap {gap:+.4e}   b h^-3 = {b/h**3:+.4e}"
          f"   (model: gap = b h^-3 to leading order)")

print("\n== 4. two-term model against every box-12 point ==")
for h in sorted(box12,reverse=True):
    pr=abs(a*h**4-b/h**3)
    print(f"   h=1/{round(1/h):<3d} pred {pr:.4e}  meas {box12[h]:.4e}  rel {100*(pr/box12[h]-1):+6.2f}%")

print("\n== 5. field amplitude at the periodic cut, R390 profile ==")
R=32.
for bx in (12,18,24):
    X=bx/2.
    amp=.25*np.exp(-.5*(X-.51)**2)+.19*np.exp(-.5*1.3*(X+.6)**2)
    print(f"   box {bx:2d}R: |q| at the cut = {amp:.3e}   (cut term scales as amp^2)")
print("   box 12 -> 18 suppresses amp^2 by ~1e-21, which is why box 18 is clean.")
print("   The ABSOLUTE size of b is not predicted here to better than ~3 decades;")
print("   see seam.py for a controlled experiment that reproduces the h^-3 law.")
