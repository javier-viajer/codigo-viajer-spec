 # CHANGELOG — CÓDIGO VIAJER

All notable changes to Código Viajer are documented in this file.

This changelog follows the principles of Keep a Changelog and Semantic Versioning.

## [Unreleased]

Reference implementation: v1.2.1.

### Added

- RT07.1 experimental revalidation controller.
- Dedicated experimental GitHub Actions workflow.
- Automated execution of all four historical experimental programs.
- Same-environment deterministic replay verification.
- Machine-readable experimental results.
- Paired event comparisons between dynamic and static validators.
- Explicit event-pair detection denominators.
- Source integrity verification against a historical Git reference.
- SHA-256 manifests for experimental evidence.
- Automated experimental verification reports.

### Changed

- README aligned with reference implementation v1.2.1.
- Repository structure documented according to the actual independent repository.
- STATUS updated with completed experimental revalidation.
- Historical and paired lead metrics explicitly distinguished.
- Historical early-THROTTLE indicator distinguished from general false-positive rates.
- Independent and joint research scopes explicitly separated.
- Markdown headings, tables and document links normalized.

### Fixed

During RT07.1 verification:

- Corrected the distinction between 42 tested threshold configurations and 30 configurations with measurable event pairs.
- Explicitly recorded the 12 threshold configurations without measurable event pairs.
- Corrected an indentation error in the experimental verification workflow.

These corrections affected the verification controller and workflow.

The historical validator and experimental programs were not modified.

### Verification — RT07.1

Date: 2026-12-01.

Status: PASS.

| Control | Result |
|---|---|
| Validator tests | 225/225 |
| Historical programs | 4/4 |
| Complete CLI executions | 8/8 |
| Identical stdout replays | 4/4 |
| Weight configurations | 231 |
| Threshold configurations tested | 42 |
| Threshold configurations with pairs | 30 |
| Threshold configurations without pairs | 12 |
| History configurations | 7 |
| Total sensitivity configurations | 280 |
| Protected historical sources | 8/8 |
| Final verification | PASS |

Verified GitHub Actions execution:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46631296435

Reference commit:

150b947704a5540c7446dbd024732223b8bf18f7

Artifact:

rt071-experimental-revalidation

Artifact ID: 15479514399.

SHA-256:

```text
bc23f899ca14d7b657b1582ca5e3906a3567366f2c040c13debb9a4da7dcae72
```

### Experimental Findings

Stochastic benchmark:

- 1000 synthetic trajectories.
- 995 measurable event pairs.
- 5 missing event pairs.
- Conditional mean historical lead: 16.885427.
- Population standard deviation: 0.318506.
- Historical early-THROTTLE rate: 0%.

Multi-regime results:

| Regime | Historical lead | Paired THROTTLE lead | Paired REJECT lead |
|---|---:|---:|---:|
| Logistic | 16.878 | 0.880 | 0.000 |
| Oscillatory | 19.430 | 7.932 | 1.152 |
| Abrupt | 3.322 | 2.627 | 0.000 |

The historical lead compares decisions of different severity.

Paired comparisons are conditional on measurable event pairs.

The complete denominators and methodological limitations are documented in README.md and STATUS.md.

### RT07.2 — Documentation Consolidation

Scope:

- Reference version corrected.
- Repository architecture clarified.
- Experimental evidence incorporated.
- Scientific limitations preserved.
- Historical changelog retained.
- Existing MIT license preserved.
- No functional validator changes.

The reference implementation remains v1.2.1.

No new software release is claimed.

### Planned

- Extend reproducible benchmark scenarios.
- Document numerical tolerances and operational limits.
- Strengthen autonomous-agent integration protocols.
- Improve traceability of validation decisions.
- Measure code coverage.
- Extend adversarial and numerical stability tests.
- Evaluate cross-platform experimental reproducibility.
- Conduct independent external technical review.
- Complete specification-to-implementation consistency review.
- Establish long-term preservation of experimental evidence.
- Complete final restoration audit RT07.4.

## [1.2.1] — 2026-11-30

### Fixed

- Added explicit validation of state coordinates.
- Rejected NaN and infinite state values.
- Rejected coordinates outside the normalized state domain.
- Rejected invalid velocity and acceleration normalization parameters.
- Rejected invalid weights and decision thresholds.
- Rejected invalid history capacity.
- Enforced strictly increasing timestamps.
- Protected recorded states against external mutation.

### Added

- RT01 regression test suite.
- 52 additional targeted test cases.
- Python syntax verification in continuous integration.
- Automated testing across Python 3.10, 3.11, 3.12 and 3.13.

### Changed

- Invalid inputs now raise ValueError.
- Legacy test inputs with repeated timestamps were corrected.
- The permanent test workflow executes all three validator test suites.
- The continuous integration test dependency was pinned to pytest 8.3.5.

### Preserved

- Original four-dimensional state representation.
- Constitutional reference attractor.
- Default constitutional thresholds.
- Default helical distance weights.
- Original helical distance formula.
- ALLOW, THROTTLE and REJECT decision categories.
- Existing extended test requirements.

### Verification

RT01 — Validator repair: completed.

RT02 — Continuous integration verification: completed.

| Python version | Passed | Failed |
|---|---:|---:|
| 3.10 | 225 | 0 |
| 3.11 | 225 | 0 |
| 3.12 | 225 | 0 |
| 3.13 | 225 | 0 |
| Total executions | 900 | 0 |

Verified GitHub Actions execution:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019

The 900 successful executions correspond to 225 distinct test cases across four Python versions.

### Compatibility

Version 1.2.1 is a corrective release.

The stricter input contract intentionally changes behavior for previously accepted invalid states, invalid parameters and non-increasing timestamps.

Integrations depending on such behavior must be adapted.

Exhaustive behavioral equivalence for all valid inputs has not yet been established.

### Scientific Scope

This release improves software robustness and reproducibility.

It does not establish universal safety, general mathematical stability, physical validity or production readiness.

No original mathematical certificate or frozen experimental episode is superseded by this release.

## [1.2.0]

### Features

- Dynamic constitutional validation framework.
- Four-dimensional normalized state representation (L, S, I, B).
- Constitutional reference attractor.
- Evaluation of position, velocity and acceleration.
- Weighted dynamic assessment.
- Constitutional invariants and priority constraints.
- Three-level decision mechanism:
  - ALLOW.
  - THROTTLE.
  - REJECT.

### Implementation

- Python reference validator.
- Validator test suite.
- Stochastic benchmark framework.
- Multi-regime benchmark framework.
- Parameter sensitivity analysis.

### Documentation

- Core specification.
- Constitutional principles.
- Integration guidelines.
- Experimental case studies.

### Known Limitations

- Experimental validation remains limited in scope.
- General stability guarantees have not been established.
- Performance in real-world autonomous systems requires further evaluation.
- Independent technical validation remains to be documented.

## Versioning Policy

- MAJOR: incompatible changes to the specification or public interface.
- MINOR: backward-compatible functionality and extensions.
- PATCH: corrections, documentation improvements and compatible fixes.

Changes affecting constitutional invariants, input contracts or decision semantics must be explicitly documented.

Documentation changes do not automatically constitute a new published release.

## Scientific Governance

The independent Código Viajer research remains distinct from the joint convergence programme.

The joint programme maintains:

- Level II retained.
- Level III open.
- Lambda reserved for fourth-factor research.
- Episode 44 frozen.
- Experimental versions v1.6 and v1.7 isolated.
- No post hoc rescaling.

Technical verification must not be interpreted as physical validation or universal scientific certification.

## Historical Record

Version 1.2.0 remains the initial documented baseline.

Version 1.2.1 records the RT01 and RT02 technical restoration milestones.

Subsequent RT07.1 and RT07.2 changes extend experimental verification and documentation without modifying the reference validator.

Earlier development history remains available through the repository commit history.

## References

- [Project specification](./README.md)
- [Project status](./STATUS.md)
- [Reference implementation](./validator.py)
- [Integration guidelines](./INTEGRATION.md)
- [General continuous integration](./.github/workflows/tests.yml)
- [Experimental revalidation](./.github/workflows/rt071-experimental.yml)
- [Experimental controller](./run_rt071.py)
- [License](./LICENSE)
- [Joint convergence research](https://github.com/javier-viajer/trgc-codigo-viajer-spec)

