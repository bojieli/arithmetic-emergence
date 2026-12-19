set -eu
k=$1;h=$2;dt=$3;tag=$4
for st in rest boost; do
  ./evolve "$k" "$h" "$dt" "${tag}_$st" >"${tag}_$st.dat"
done
if [ "$h" = ".08" ] && [ "$dt" = ".008" ];then
 ./evolve "$k" "$h" "$dt" "${tag}_rest" naive >"${tag}_naive.dat"
 ./evolve "$k" "$h" "$dt" "${tag}_boost" noscalar >"${tag}_noscalar.dat"
fi
