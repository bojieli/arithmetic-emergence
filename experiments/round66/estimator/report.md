# Sensitivity to the frequency estimator

Each record was analyzed 36 ways. We varied the starting index (60, 120, 180), crossing type (positive, negative, both), interpolation (linear, cubic) and period fit (least squares, endpoints). The same choice is used for motion and matched rest. All use the original linear fit to the speed. The first implementation omitted the last interval to simplify interpolation. A comparison with the primary estimator identified a discrepancy. We included the interval and used the last four samples for its cubic. The first of the 36 estimates now agrees with the original calculation within 10⁻¹² on every record.

With axial and time spacings both .05 all 75 cases met the 0.1% tolerance for every estimate. The largest absolute discrepancy was .03691% or less. The first two speed groups at .10 passed with every choice, and the fastest missed with every choice. At fixed .20 spatial mesh with step .05, every .25 launch could be made to pass or fail by changing the estimator. These are deterministic ranges over related estimators. They do not quantify independent sampling uncertainty or bound all measurement errors.

Run python3 run.py with the other R66 folders in place. Results are keyed by study, refinement index and nominal speed, with the loop order above within each record.
