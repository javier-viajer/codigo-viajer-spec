PROJECT STATUS — CÓDIGO VIAJER

1. General Information

- Project: Código Viajer
- Reference version: 1.2.1
- Last update: 2026-11-30
- Development status: Experimental
- Implementation language: Python
- Supported and tested Python versions: 3.10, 3.11, 3.12 and 3.13
- Scope: Dynamic constitutional validation and preventive governance.
- Continuous integration: Operational and verified.

2. Project Purpose

Código Viajer is a dynamic validation framework designed to evaluate the evolution of autonomous system states against predefined constitutional constraints.

Its purpose is to provide a preventive decision layer capable of identifying deviations and limiting potentially undesirable state transitions.

The framework is intended to complement existing safety and governance mechanisms, not replace them.

3. Architecture

The framework is organized around five functional elements:

1. State representation.
2. Constitutional reference attractor.
3. Dynamic evaluation.
4. Constitutional invariants.
5. Decision mechanism.

The decision mechanism produces three possible outputs:

- ALLOW: operation permitted.
- THROTTLE: operation restricted.
- REJECT: operation rejected.

Invalid inputs are handled separately through explicit validation errors.

4. Implementation Status

Component| Status
Core specification| Available
Constitutional framework| Defined
State representation| Defined
Dynamic evaluation| Implemented
Constitutional invariants| Specified
Decision mechanism| Implemented
Python validator| v1.2.1
Input validation| Implemented and tested
Temporal consistency| Implemented and tested
History protection against external state mutation| Implemented and tested
Original unit tests| Passed
Extended unit tests| Passed
RT01 regression tests| Passed
Stochastic benchmarks| Available; revalidation pending
Multi-regime benchmarks| Available; revalidation pending
Sensitivity analysis| Available
Integration guidelines| Available
Continuous integration| Operational and verified
Independent technical audit| Pending
Production readiness| Not established

5. Technical Restoration

RT01 — Validator repair

Status: COMPLETED.

The reference implementation was corrected to address:

- Non-finite state values.
- State coordinates outside the admissible interval.
- Invalid derivative normalization parameters.
- Invalid weights and thresholds.
- Invalid history capacity.
- Non-increasing timestamps.
- External mutation of submitted states.

The original default weights, constitutional thresholds and helical distance formula were preserved.

Legacy test inputs containing repeated timestamps were adapted to the strictly increasing temporal contract.

Invalid inputs now raise ValueError. Integrations relying on previously accepted invalid inputs must be reviewed.

RT02 — Continuous integration verification

Status: COMPLETED.

The complete test suite was executed successfully on four Python versions.

Python version| Passed| Failed
3.10| 225| 0
3.11| 225| 0
3.12| 225| 0
3.13| 225| 0
Total executions| 900| 0

These results represent 225 test cases executed in four Python environments, not 900 distinct test cases.

Execution date: 2026-11-30.

Verified GitHub Actions run:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019

Test files:

- test_validator.py
- test_validator_extended.py
- test_validator_rt01.py

Permanent workflow:

.github/workflows/tests.yml

Test dependency: pytest 8.3.5.

The workflow runs automatically on pushes and pull requests and supports manual execution.

6. Validation Scope

Successful execution of the available tests establishes compliance with the tested software requirements.

It does not establish:

- Universal safety.
- General mathematical stability.
- Guaranteed alignment.
- Exhaustive correctness.
- Production readiness.
- Physical validation of the underlying theoretical framework.

Validation claims must remain traceable to repository versions, execution environments, input parameters, expected results and observed limitations.

7. Known Limitations

- Validation quality depends on state representation.
- Parameter selection may influence decisions.
- Constitutional constraints require explicit definition.
- Numerical experiments do not constitute general mathematical proofs.
- Adversarial robustness requires further investigation.
- Exhaustive behavioral equivalence with v1.2.0 has not been established.
- Benchmark compatibility with strict timestamp validation requires review.
- Independent scientific and technical evaluation remains pending.
- Production deployment requires additional engineering and safety evaluation.

8. Development Roadmap

Phase 1 — Consolidation

- [x] Repair validator input handling.
- [x] Establish reproducible automated test execution.
- [ ] Complete specification-to-implementation review.
- [ ] Document all numerical tolerances.
- [ ] Complete constitutional invariant verification.

Phase 2 — Verification

- [x] Extend unit test coverage.
- [x] Test selected boundary conditions.
- [x] Automate tests through continuous integration.
- [x] Verify Python 3.10 through 3.13.
- [ ] Complete numerical stability evaluation.
- [ ] Evaluate adversarial scenarios.
- [ ] Revalidate and publish benchmark results.

Phase 3 — Integration

- [ ] Formalize the external validation interface.
- [ ] Define integration requirements for autonomous agents.
- [ ] Evaluate computational overhead.
- [ ] Document failure handling.
- [ ] Develop practical integration examples.

Phase 4 — Independent Evaluation

- [ ] Conduct independent code review.
- [ ] Review mathematical assumptions.
- [ ] Validate performance in representative environments.
- [ ] Document external findings.
- [ ] Establish criteria for a stable release.

9. Release Criteria

A stable release requires:

- Consistency between specification and implementation.
- Successful execution of documented tests.
- Reproducible benchmark results.
- Explicit operational limitations.
- Documented failure handling.
- Traceable constitutional decisions.
- Independent review where applicable.

10. Scientific Governance

Código Viajer remains an experimental validation framework.

The joint convergence research programme maintains:

- Level II retained.
- Level III open.
- Lambda reserved for fourth-factor research.
- Episode 44 frozen.
- Experimental versions v1.6 and v1.7 isolated.
- No post hoc rescaling.

The validator repair does not modify or supersede the mathematical certificates of the joint research repository.

11. Maintenance Policy

Significant changes affecting the specification, implementation, decision mechanism, validation results, operational limitations or release readiness must be recorded in this document and in CHANGELOG.md.

12. Related Documents

- "README" (./README.md)
- "CHANGELOG" (./CHANGELOG.md)
- "Reference validator" (./validator.py)
- "Original tests" (./test_validator.py)
- "Extended tests" (./test_validator_extended.py)
- "RT01 tests" (./test_validator_rt01.py)
- "Integration guidelines" (./INTEGRATION.md)
- "Continuous integration" (./.github/workflows/tests.yml)
- "Joint convergence research" (https://github.com/javier-viajer/trgc-codigo-viajer-spec)
