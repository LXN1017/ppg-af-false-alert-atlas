# Code release checklist

The manuscript must not describe the repository as a complete implementation until
all required items below are present and independently runnable.

## Public repository status

- public repository: `https://github.com/LXN1017/ppg-af-false-alert-atlas`;
- the manuscript code URL has been updated to the public repository;

## Before the repository is cited as a complete implementation

- choose and add an approved open-source licence;
- freeze dataset manifests without redistributing restricted participant data;
- add participant-disjoint split generation and leakage checks;
- add alert-episode construction with registered gap and duration rules;
- add the two frozen AF detector definitions and their versioned checkpoints;
- add the multi-label attribution training, calibration, and abstention workflow;
- add every counterfactual transform with a transformation-fidelity test;
- add fixed-sensitivity policy selection using validation data only;
- add participant-clustered statistical inference and multiplicity correction;
- export the three verified result CSV files consumed by the figure script;
- record seeds, package lock file, hardware/software environment, and exact commands;
- create a versioned release and an archival DOI, then cite the manuscript commit.

## Release claim boundary

At present the public repository is a protocol, manuscript, result-schema, and
figure-code scaffold. It does not yet contain verified cohort results or a complete
trained model.
