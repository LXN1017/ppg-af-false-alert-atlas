# Verified result interface

The figure script reads only analyst-supplied result tables. It never simulates or
imputes manuscript results. Copy the three schemas from `results_templates/` into
this directory after the participant-disjoint analysis is complete:

- `mechanism_attribution.csv`: overlapping mechanism prevalence and paired
  positive-control/negative-control effects;
- `mitigation.csv`: operating-point results for baselines and the proposed policy;
- `robustness.csv`: false-alert-rate reduction by dataset and frozen AF detector.

All intervals must be calculated with the true participant as the clustering unit.
The manuscript and captions must state the number of participants, alert episodes,
folds or seeds, interval definition, and multiplicity correction used to create the
tables.
