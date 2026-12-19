# Reproduction

The scoring uses the Python standard library and the bundled forecast and trajectories.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
~~~

Run python3 prepare.py and python3 forecast.py in a separate copy to recreate the input matrix and forecasts. The latter uses C++17. The forecast rows give case ID, period, fourth-order energy change from linear times third-order terms, and the change from second-order times second-order terms. Sum the two terms. The matrix fields coeff and correction are intermediate values of the prepared comparison calculation. The actual unprepared predictions are the sums in forecast.txt. Minor floating-point differences across compilers can affect near cancellations.

An authorized fresh GPU run uses python3 acquire.py in a copy without raw.txt. The acquisition builds triad.cu in a temporary folder on cloudml and selects GPU 1. Each raw row gives trial ID, three signs, elapsed periods, total free energy per site and the uniform kinetic term already included in that total.

The initial acquisition encountered a disconnected SSH session after 15 complete cases. The first partial file was retained as part0.txt. The recovery script resume.py requested only cases without a complete 228-row measurement, starting from the beginning of the incomplete case, and combined complete records in schedule order. The interruption did not change the launch matrix, decision criteria or forecasts. Do not invoke this machine-specific recovery helper for ordinary replay.

For additional diagnostics and an optional graphic use the commands below. The plot requires rsvg-convert.

~~~sh
python3 review.py
python3 summarize.py
python3 parity.py
python3 figure.py
~~~
