# BSPC figure contract and QA record

## Global contract

- Backend: Python only (`matplotlib`, `numpy`, `pandas`).
- Target: BSPC/Elsevier, double-column width (approximately 183 mm).
- Exports: editable SVG, PDF, 600 dpi TIFF, and 300 dpi PNG.
- Typography: sans-serif, 5--7 pt at final size; lowercase bold panel labels.
- Palette: blue for the frozen screening pipeline, teal for attribution/control,
  orange for candidate mechanisms, red for safety or incomplete evidence.
- No rainbow map and no red/green-only comparison.
- Quantitative panels are traceable to CSV files; no demonstration-data path exists.

## Figure 1: framework

- Core conclusion: synchronized signals are converted into event-level alerts,
  non-exclusive mechanism probabilities, paired pathway evidence, and a mitigation
  decision constrained by AF sensitivity and coverage.
- Archetype: schematic-led 2 x 2 composite.
- Evidence logic: acquisition/reference -> attribution -> controls -> mitigation.
- Review risks addressed: ECG is reference-only; multi-label overlap is explicit;
  counterfactual response is not labelled as physiological causality; PPG remains a
  screening signal.
- Source: `scripts/make_bspc_figures.py`; no quantitative source table.

## Figure 2: attribution

- Intended conclusion after data exist: false alerts comprise overlapping mechanisms,
  and a supported pathway shows a stronger candidate-mechanism response than its
  pre-specified negative control.
- Source data: `results/mechanism_attribution.csv`.
- Required legend additions: participant and episode counts per mechanism, outer
  split, seeds/folds, average-precision and macro-F1 definitions, 95% interval method,
  paired test, and multiplicity correction.
- Current state: layout only; no synthetic value is plotted.

## Figure 3: mitigation

- Intended conclusion after data exist: the mechanism-aware policy reduces false
  alerts per 24 h at a matched AF event sensitivity without concealing loss through
  rejection or reduced coverage.
- Source data: `results/mitigation.csv`.
- Required legend additions: wear-time denominator, sensitivity target/tolerance,
  participants, folds/seeds, interval method, baseline definition, rejected-AF rule,
  and harmed-participant definition.
- Current state: layout only; no synthetic value is plotted.

## Figure 4: robustness

- Intended conclusion after data exist: the mitigation effect is evaluated separately
  across datasets and at least two frozen AF detectors; heterogeneity is retained.
- Source data: `results/robustness.csv`.
- Required legend additions: dataset versions, detector commits, participant counts,
  folds/seeds, interval method, and aggregation rule.
- Current state: layout only; no synthetic value is plotted.

## Completed visual checks

- SVG text remains editable and PDF text is selectable.
- No panel-title collision, clipped label, repeated legend, or rainbow colour map.
- Framework arrows and colour roles remain distinguishable in grayscale by position
  and outline, not colour alone.
- LaTeX manuscript was compiled after export and every page was rendered to PNG for
  inspection.
