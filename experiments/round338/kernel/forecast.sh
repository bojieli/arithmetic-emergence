set -eu
work=$(mktemp -d)
c++ -std=c++17 -O3 predictor.cpp -o "$work/predict"
"$work/predict" < inputs.txt > forecast.txt
