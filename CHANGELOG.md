CHANGELOG

All notable changes to Código Viajer will be documented in this file.

This changelog follows the principles of Keep a Changelog and Semantic Versioning.

[Unreleased]

Planned

- Extend reproducible benchmark scenarios.
- Revalidate benchmark compatibility with strict timestamp validation.
- Document numerical tolerances and operational limits.
- Strengthen integration protocols for autonomous agents.
- Improve traceability of validation decisions.
- Extend adversarial and numerical stability tests.
- Conduct independent technical review.
- Complete specification-to-implementation consistency review.

[1.2.1] — 2026-11-30

Fixed

- Added explicit validation of state coordinates.
- Rejected NaN and infinite state values.
- Rejected coordinates outside the normalized state domain.
- Rejected invalid velocity and acceleration normalization parameters.
- Rejected invalid weights and decision thresholds.
- Rejected invalid history capacity.
- Enforced strictly increasing timestamps.
- Protected recorded states against external mutation.

Added

- RT01 regression test suite.
- 52 additional targeted test cases.
- Python syntax verification in continuous integration.
- Automated testing across Python 3.10, 3.11, 3.12 and 3.13.

Changed

- Invalid inputs now raise ValueError.
- Legacy test inputs with repeated timestamps were corrected.
- The permanent test workflow now executes all three validator test suites.
- The continuous integration test dependency was pinned to pytest 8.3.5.

Preserved

- Original four-dimensional state representation.
- Constitutional reference attractor.
- Default constitutional thresholds.
- Default helical distance weights.
- Original helical distance formula.
- ALLOW, THROTTLE and REJECT decision categories.
- Existing extended test requirements.

Verification

RT01 — Validator repair: completed.

RT02 — Continuous integration verification: completed.

Python version| Passed| Failed
3.10| 225| 0
3.11| 225| 0
3.12| 225| 0
3.13| 225| 0
Total executions| 900| 0

Verified GitHub Actions execution:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019

The 900 successful executions correspond to 225 test cases across four Python versions.

Compatibility

Version 1.2.1 is a corrective release.

The stricter input contract intentionally changes behavior for previously accepted invalid states, invalid parameters and non-increasing timestamps.

Integrations depending on such behavior must be adapted.

Exhaustive behavioral equivalence for all valid inputs has not yet been established.

Scientific Scope

This release improves software robustness and reproducibility.

It does not establish universal safety, general mathematical stability, physical validity or production readiness.

No original mathematical certificate or frozen experimental episode is superseded by this release.

[1.2.0]

Features

- Dynamic constitutional validation framework.
- Four-dimensional normalized state representation (L, S, I, B).
- Constitutional reference attractor.
- Evaluation of position, velocity and acceleration.
- Weighted dynamic assessment.
- Constitutional invariants and priority constraints.
- Three-level decision mechanism:
  - ALLOW
  - THROTTLE
  - REJECT

Implementation

- Python reference validator.
- Validator test suite.
- Stochastic benchmark framework.
- Multi-regime benchmark framework.
- Parameter sensitivity analysis.

Documentation

- Core specification.
- Constitutional principles.
- Integration guidelines.
- Experimental case studies.

Known Limitations

- Experimental validation remains limited in scope.
- General stability guarantees have not been established.
- Performance in real-world autonomous systems requires further evaluation.
- Independent technical validation remains to be documented.

Versioning Policy

- MAJOR: incompatible changes to the specification or public interface.
- MINOR: backward-compatible functionality and extensions.
- PATCH: corrections, documentation improvements and compatible fixes.

Changes affecting constitutional invariants, input contracts or decision semantics must be explicitly documented.

Historical Record

Version 1.2.0 remains the initial documented baseline.

Version 1.2.1 records the RT01 and RT02 technical restoration milestones.

Earlier development history remains available through the repository commit history.

References

- "Project specification" (./README.md)
- "Project status" (./STATUS.md)
- "Reference implementation" (./validator.py)
- "Integration guidelines" (./INTEGRATION.md)
- "Continuous integration" (./.github/workflows/tests.yml)
- "Joint convergence research" (https://github.com/javier-viajer/trgc-codigo-viajer-spec)
 
