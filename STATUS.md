# PROJECT STATUS — CÓDIGO VIAJER

## 1. General Information

| Field | Status |
|---|---|
| Project | Código Viajer |
| Reference version | v1.2.1 |
| Last documentation update | 2026-12-01 |
| Development status | Experimental |
| Implementation language | Python |
| Tested Python versions | 3.10, 3.11, 3.12, 3.13 |
| Experimental reference environment | Python 3.13.5 |
| Continuous integration | Operational |
| Experimental revalidation | Completed |
| Independent external audit | Pending |
| Production readiness | Not established |
| License | MIT |

## 2. Project Purpose

Código Viajer is an experimental dynamic constitutional validation framework.

Its purpose is to evaluate autonomous system trajectories against predefined constitutional constraints and provide preventive decisions.

The framework complements existing safety and governance mechanisms.

It does not replace them.

## 3. Functional Architecture

The reference implementation includes:

1. Four-dimensional normalized state representation.
2. Constitutional reference attractor.
3. Position, velocity and acceleration evaluation.
4. Weighted dynamic distance.
5. Constitutional priority constraints.
6. Three-level decision mechanism.
7. Input and temporal consistency validation.

Decision categories:

- ALLOW.
- THROTTLE.
- REJECT.

Invalid inputs are handled through explicit validation errors.

## 4. Implementation Status

| Component | Status |
|---|---|
| Core specification | Available |
| Constitutional framework | Defined |
| State representation | Implemented |
| Dynamic evaluation | Implemented |
| Constitutional invariants | Implemented and tested within the available scope |
| Decision mechanism | Implemented |
| Reference validator | v1.2.1 |
| Input validation | Implemented and tested |
| Temporal consistency | Implemented and tested |
| History protection | Implemented and tested |
| Original tests | Passed |
| Extended tests | Passed |
| RT01 regression tests | Passed |
| Stochastic benchmark | Revalidated |
| Multi-regime benchmark | Revalidated |
| Sensitivity analysis | Revalidated |
| Report generation | Revalidated |
| Automated experimental controller | Operational |
| Integration guidelines | Available |
| Continuous integration | Operational |
| Code coverage percentage | Not measured |
| Independent external evaluation | Pending |

## 5. Technical Restoration

### RT01 — Validator Repair

**Status: COMPLETED.**

The reference implementation was corrected to address:

- Non-finite state values.
- Coordinates outside the admissible interval.
- Invalid derivative normalization parameters.
- Invalid weights and thresholds.
- Invalid history capacity.
- Non-increasing timestamps.
- External mutation of submitted states.

The original dynamic distance formula, constitutional reference and default calibration were preserved.

Legacy tests containing repeated timestamps were adapted to the strictly increasing temporal contract.

Invalid inputs now raise ValueError.

Integrations relying on previously accepted invalid inputs require review.

### RT02 — Continuous Integration Verification

**Status: COMPLETED.**

| Python version | Passed | Failed |
|---|---:|---:|
| 3.10 | 225 | 0 |
| 3.11 | 225 | 0 |
| 3.12 | 225 | 0 |
| 3.13 | 225 | 0 |
| Total executions | 900 | 0 |

The 900 successful executions represent 225 distinct test cases executed across four Python versions.

Verification date: 2026-11-30.

Test dependency: pytest 8.3.5.

Evidence:

[RT02 GitHub Actions run](https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019)

Permanent workflow:

[General test workflow](./.github/workflows/tests.yml)

### RT03–RT06 — Joint Research Programme

These stages concern the separate TRCG–Código Viajer convergence repository.

Their results must not be attributed automatically to the independent validator.

See:

[Joint convergence research](https://github.com/javier-viajer/trgc-codigo-viajer-spec)

### RT07.1 — Experimental Revalidation

**Status: COMPLETED.**

Verification date: 2026-12-01.

Reference commit:

150b947704a5540c7446dbd024732223b8bf18f7

Reference environment:

- Ubuntu 24.04.
- Python 3.13.5.
- pytest 8.3.5.
- Random seed 42 for the documented experiments.

| Control | Result |
|---|---|
| Validator regression tests | 225/225 |
| Historical experimental programs | 4/4 |
| Full CLI executions | 8/8 |
| Identical stdout replays | 4/4 |
| Sensitivity configurations | 280 |
| Protected historical sources | 8/8 |
| Final verification | PASS |

Evidence:

[RT07.1 GitHub Actions run](https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46631296435)

Artifact:

- Name: rt071-experimental-revalidation.
- Artifact ID: 15479514399.
- Archive size: 33089 bytes.
- SHA-256:

```text
bc23f899ca14d7b657b1582ca5e3906a3567366f2c040c13debb9a4da7dcae72
```

The artifact contains machine-readable results, execution logs, source checksums, test reports and verification records.

GitHub Actions artifacts have limited retention.

Long-term preservation requires separate archival arrangements.

### RT07.2 — Independent Documentation Consolidation

**Status: DOCUMENTATION CONSOLIDATION.**

Scope:

- Correct the reference version in README.md.
- Align repository documentation with the actual file structure.
- Record verified experimental results.
- Clarify methodological limitations.
- Preserve the historical changelog.
- Maintain the existing MIT license.
- Preserve the reference implementation and historical experimental programs.

No functional validator changes are introduced by this documentation update.

The final repository-wide closure remains subject to RT07.4.

## 6. Experimental Results

### 6.1. Stochastic Benchmark

Configuration:

- 1000 synthetic trajectories.
- 36 time steps.
- Random seed 42.
- Noise scale 0.01.

| Metric | Value |
|---|---:|
| Measurable event pairs | 995 |
| Missing event pairs | 5 |
| Pair detection rate | 99.5% |
| Conditional mean lead | 16.885427 |
| Population standard deviation | 0.318506 |
| Historical early-THROTTLE rate | 0% |

The historical lead compares dynamic THROTTLE with static REJECT.

These decisions have different severity.

The historical false-positive indicator measures THROTTLE before time step 10. It is not a general false-positive rate.

### 6.2. Multi-Regime Benchmark

Each regime contains 500 synthetic trajectories of 40 steps.

| Regime | Historical lead | Paired THROTTLE lead | Paired REJECT lead |
|---|---:|---:|---:|
| Logistic | 16.878 | 0.880 | 0.000 |
| Oscillatory | 19.430 | 7.932 | 1.152 |
| Abrupt | 3.322 | 2.627 | 0.000 |

Paired comparisons use events of the same decision category.

Positive lead indicates an earlier dynamic decision.

Pair denominators:

| Regime | THROTTLE pairs | REJECT pairs |
|---|---:|---:|
| Logistic | 499/500 | 500/500 |
| Oscillatory | 500/500 | 500/500 |
| Abrupt | 279/500 | 500/500 |

Missing pairs must not be treated as zero lead.

Historical regime means are not necessarily equivalent to paired mean differences.

### 6.3. Sensitivity Analysis

| Configuration type | Count |
|---|---:|
| Weight combinations | 231 |
| Threshold combinations tested | 42 |
| Threshold combinations with measurable pairs | 30 |
| Threshold combinations without measurable pairs | 12 |
| History sizes | 7 |
| Total tested configurations | 280 |

Each configuration uses 400 trajectories.

Reported weight-sweep mean lead range:

14.992424 to 17.000000 time steps.

Reported threshold-sweep mean lead range among measurable configurations:

16.869347 to 17.015000 time steps.

The seven tested history sizes produced identical results in the selected experiment.

Each history configuration contained 398 measurable pairs and two missing pairs.

The conditional mean lead was 16.869347 time steps.

These results establish sensitivity observations within the tested parameter space.

They do not establish universal robustness or parameter independence.

## 7. Reproducibility Policy

Experimental claims must remain traceable to:

- Repository commit.
- Reference implementation.
- Execution environment.
- Random seed.
- Original experimental parameters.
- Metric definitions.
- Detection denominators.
- Observed limitations.
- Verification records.

RT07.1 preserves the historical experimental programs and their original calibration.

Historical CLI banners still refer to v1.2.0.

The implementation used during revalidation is v1.2.1.

No post hoc rescaling is applied.

Successful same-environment replay does not establish cross-platform reproducibility.

## 8. Validation Scope

Successful execution establishes compliance with the tested software and experimental requirements.

It does not establish:

- Universal safety.
- Guaranteed alignment.
- Exhaustive correctness.
- Global mathematical stability.
- Universal preventive superiority.
- Production readiness.
- Physical validity of the underlying theoretical framework.

The constitutional reference attractor is a normative reference of the model.

Global dynamical attraction has not been established by the validator tests.

## 9. Known Limitations

- State representation depends on external measurements.
- Parameter selection may influence decisions.
- Synthetic trajectories do not substitute for real-agent validation.
- Missing event pairs require explicit reporting.
- Numerical experiments are not universal mathematical proofs.
- Exhaustive adversarial robustness remains open.
- Code coverage percentage has not been measured.
- Exhaustive equivalence with v1.2.0 remains open.
- Cross-platform experimental reproducibility requires additional investigation.
- Independent scientific and technical evaluation remains pending.
- Production deployment requires additional engineering and safety evaluation.

## 10. Development Roadmap

### Phase 1 — Technical Consolidation

- [x] Repair validator input handling.
- [x] Establish automated test execution.
- [x] Verify Python 3.10 through 3.13.
- [x] Revalidate historical experimental programs.
- [x] Record paired experimental comparisons.
- [x] Preserve original experimental sources.
- [ ] Complete exhaustive specification-to-implementation review.
- [ ] Document all numerical tolerances.

### Phase 2 — Extended Verification

- [x] Extend unit test coverage.
- [x] Test selected boundary conditions.
- [x] Evaluate historical parameter sensitivity.
- [ ] Measure code coverage.
- [ ] Extend adversarial scenarios.
- [ ] Complete global stability investigation.
- [ ] Evaluate cross-platform reproducibility.

### Phase 3 — Integration

- [ ] Formalize external measurement interfaces.
- [ ] Define operational requirements for autonomous agents.
- [ ] Evaluate computational overhead.
- [ ] Complete operational failure-handling documentation.
- [ ] Validate practical integration examples.

### Phase 4 — Independent Evaluation

- [ ] Conduct external code review.
- [ ] Review mathematical assumptions independently.
- [ ] Validate representative real-agent environments.
- [ ] Document external findings.
- [ ] Establish stable-release criteria.

## 11. Release Criteria

A stable operational release requires:

- Specification-to-implementation consistency.
- Successful documented tests.
- Reproducible benchmark results.
- Explicit operational limitations.
- Documented failure handling.
- Traceable constitutional decisions.
- Independent review where applicable.
- Representative operational validation.

The current reference version remains experimental.

Technical restoration does not imply production readiness.

## 12. Scientific Governance

Código Viajer maintains its independent research identity.

The joint convergence research programme maintains:

- Level II retained.
- Level III open.
- Lambda reserved for fourth-factor research.
- Episode 44 frozen.
- Experimental versions v1.6 and v1.7 isolated.
- No post hoc rescaling.

Convergence must be established through evidence.

It is not imposed as an initial condition.

The independent validator does not modify or supersede the mathematical certificates of the joint research repository.

## 13. Maintenance Policy

Significant changes affecting the specification, implementation, decision mechanism, experimental results, operational limitations or release readiness must be documented.

Historical evidence must remain distinguishable from new results.

Changes to the constitutional constraints or reference calibration require explicit justification.

Automated tests detect selected regressions.

They do not constitute exhaustive scientific certification.

## 14. Related Documents

- [README](./README.md)
- [CHANGELOG](./CHANGELOG.md)
- [Reference validator](./validator.py)
- [Original tests](./test_validator.py)
- [Extended tests](./test_validator_extended.py)
- [RT01 tests](./test_validator_rt01.py)
- [RT07.1 controller](./run_rt071.py)
- [Experimental workflow](./.github/workflows/rt071-experimental.yml)
- [Integration guidelines](./INTEGRATION.md)
- [Constitutional framework](./CONSTITUCION_UNITARIA.md)
- [Master document](./DOCUMENTO_MAESTRO_PIRAMIDE_PARABOLA.md)
- [License](./LICENSE)
- [Joint convergence research](https://github.com/javier-viajer/trgc-codigo-viajer-spec)

---

Technical consolidation and scientific validation remain distinct processes.
