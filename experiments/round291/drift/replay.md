# Replay

Use Python 3 and its standard library in this folder.

~~~sh
set -e
shasum -a 256 -c estimate.sha256
shasum -a 256 -c data.sha256
python3 run.py
~~~

The bundled endpoints.txt contains the first and last 12 lines of each R290 file in order. For a direct check against the originals, use

~~~sh
for i in 0 1 2 3 4 5; do
  head -12 "../../round290/late/raw$i.txt"
  tail -12 "../../round290/late/raw$i.txt"
done | cmp - endpoints.txt
~~~

The signed score subtracts each trajectory's initial energy and combines differences in decimal arithmetic. The column named direct is the signed homogeneous energy contribution normalized to fixed-background primary response at matched amplitude. The column mean instead averages the unsigned uniform energy over eight launches with all three inputs.

The original endpoint estimates can be regenerated with python3 forecast.py in a copy. The correction.py variant includes the uniform energy prediction and permits intervention on the average force as in R292. The scorer fixes that factor to unity and checks that the two calculations agree. Small differences due to platform-dependent trigonometry may occur.
