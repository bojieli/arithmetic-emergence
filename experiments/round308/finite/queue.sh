set -eu
test "$GPU" = 5
while ! test -s ../../round306/beam/d2.bin;do sleep 4;done
for key in 1-37 2-37 3-36 2-43 1-79;do
 if ! test -s "$key.dat";then sh launch.sh "${key%-*}" "${key#*-}";fi
 python3 check.py "$key"
done
