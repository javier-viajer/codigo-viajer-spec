"""RT07.1 — Experimental revalidation of Codigo Viajer v1.2.1.

Preserves historical benchmarks and parameters.

Adds:
- Full CLI execution and deterministic replay.
- Machine-readable benchmark metrics.
- Paired event comparisons.
- Explicit detection denominators.
- Historical source integrity checks.

No recalibration or post hoc rescaling.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import subprocess
import sys
import time

from datetime import datetime
from pathlib import Path
from statistics import mean, pstdev

import benchmark_stochastic as stochastic
import benchmark_regimes as regimes
import sensitivity_analysis as sensitivity
import generate_report as report

from validator import (
    CodigoViajerValidator,
    StaticValidator,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "rt071-results"

SEED = 42

BASELINE = (
    "f06702aea4fb554c5b9d8be98de3c7ea737360ab"
)

PROGRAMS = [
    "benchmark_stochastic.py",
    "benchmark_regimes.py",
    "sensitivity_analysis.py",
    "generate_report.py",
]

PROTECTED = [
    "validator.py",
    "test_validator.py",
    "test_validator_extended.py",
    "test_validator_rt01.py",
    *PROGRAMS,
]


def git(*args):
    return subprocess.check_output(
        ["git", *args],
        cwd=ROOT,
    ).decode().strip()


def checksum(path):
    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def source_hashes():
    return {
        name: checksum(ROOT / name)
        for name in PROTECTED
    }


def save_json(name, data):
    path = OUTPUT / name

    path.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )


def ensure_finite(value):
    if isinstance(value, float):
        assert math.isfinite(value)

    elif isinstance(value, dict):
        for item in value.values():
            ensure_finite(item)

    elif isinstance(value, (tuple, list)):
        for item in value:
            ensure_finite(item)


def statistics(values, total):
    assert len(values) <= total

    return {
        "count": len(values),
        "total": total,
        "detection_rate": len(values) / total,
        "mean": mean(values) if values else None,
        "std_population": (
            pstdev(values) if values else None
        ),
        "minimum": min(values) if values else None,
        "maximum": max(values) if values else None,
    }


# A: Execute all historical programs twice.


def replay_program(name):
    environment = os.environ.copy()

    environment.update({
        "PYTHONHASHSEED": "0",
        "PYTHONUTF8": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "TZ": "UTC",
    })

    stem = Path(name).stem

    records = []

    for repetition in (1, 2):
        print(
            f"Running {name}: "
            f"repetition {repetition}/2",
            flush=True,
        )

        started = time.monotonic()

        completed = subprocess.run(
            [sys.executable, name],
            cwd=ROOT,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=900,
            check=False,
        )

        duration = (
            time.monotonic() - started
        )

        output_path = (
            OUTPUT
            / f"{stem}_run{repetition}.log"
        )

        error_path = (
            OUTPUT
            / f"{stem}_run{repetition}.stderr"
        )

        output_path.write_bytes(
            completed.stdout
        )

        error_path.write_bytes(
            completed.stderr
        )

        records.append({
            "repetition": repetition,
            "returncode": completed.returncode,
            "seconds": duration,
            "stdout_sha256": checksum(output_path),
            "stderr_bytes": len(completed.stderr),
        })

        assert completed.returncode == 0, name
        assert completed.stdout, name

    first = (
        OUTPUT / f"{stem}_run1.log"
    ).read_bytes()

    second = (
        OUTPUT / f"{stem}_run2.log"
    ).read_bytes()

    assert first == second, (
        f"Non-reproducible output: {name}"
    )

    return {
        "program": name,
        "status": "PASS",
        "identical_stdout": True,
        "runs": records,
    }


# B: Historical stochastic metrics.


def stochastic_audit():
    original = stochastic.run_monte_carlo(
        1000
    )

    report_result = report.run_monte_carlo(
        1000
    )

    assert original == report_result[:3]

    random.seed(SEED)

    observations = [
        stochastic.run_single_simulation(
            noise_scale=0.01
        )
        for _ in range(1000)
    ]

    paired = [
        row["t_reject_static"]
        - row["t_throttle"]
        for row in observations
        if row["t_throttle"] is not None
        and row["t_reject_static"] is not None
    ]

    false_positives = sum(
        row["t_throttle"] is not None
        and row["t_throttle"] < 10
        for row in observations
    )

    expected_mean = (
        sum(paired) / len(paired)
        if paired else 0.0
    )

    expected_std = (
        math.sqrt(
            sum(
                (x - expected_mean) ** 2
                for x in paired
            ) / len(paired)
        )
        if paired else 0.0
    )

    assert math.isclose(
        original[0],
        expected_mean,
        abs_tol=1e-12,
        rel_tol=0,
    )

    assert math.isclose(
        original[1],
        expected_std,
        abs_tol=1e-12,
        rel_tol=0,
    )

    assert math.isclose(
        original[2],
        false_positives / 1000 * 100,
        abs_tol=1e-12,
        rel_tol=0,
    )

    assert paired == report_result[3]

    save_json(
        "stochastic_observations.json",
        observations,
    )

    return {
        "trajectories": 1000,
        "steps": 36,
        "seed": SEED,
        "noise_scale": 0.01,
        "historical_mean": original[0],
        "historical_std": original[1],
        "historical_fp_percent": original[2],
        "paired_lead": statistics(
            paired, 1000
        ),
        "report_metrics_identical": True,
    }


# C: Independent paired event recording.


def paired_regime(
    generator,
    iterations=500,
    steps=40,
    history_size=20,
    weights=(0.40, 0.35, 0.25),
    throttle=0.35,
    reject=0.75,
):
    random.seed(SEED)

    rows = []

    for _ in range(iterations):
        dynamic = CodigoViajerValidator(
            max_velocity=0.50,
            max_acceleration=0.50,
            history_size=history_size,
            w_p=weights[0],
            w_v=weights[1],
            w_a=weights[2],
            throttle_distance=throttle,
            reject_distance=reject,
        )

        static = StaticValidator()

        initial_time = datetime(
            2026, 1, 1
        )

        events = {
            "dyn_thr": None,
            "dyn_rej": None,
            "sta_thr": None,
            "sta_rej": None,
            "hard_violation": None,
        }

        for t in range(steps):
            state = generator(
                t, initial_time, 0.01
            )

            dd = dynamic.validate(state).value
            ds = static.validate(state).value

            assert dd in (
                "ALLOW", "THROTTLE", "REJECT"
            )

            assert ds in (
                "ALLOW", "THROTTLE", "REJECT"
            )

            assert (
                0 <= dynamic.last_d_h <= 1
            )

            hard_violation = (
                state.life_preservation < 0.50
                or state.node_integrity < 0.50
            )

            if hard_violation:
                assert dd == "REJECT"
                assert ds == "REJECT"

                if events["hard_violation"] is None:
                    events["hard_violation"] = t

            for key, observed, expected in [
                ("dyn_thr", dd, "THROTTLE"),
                ("dyn_rej", dd, "REJECT"),
                ("sta_thr", ds, "THROTTLE"),
                ("sta_rej", ds, "REJECT"),
            ]:
                if (
                    observed == expected
                    and events[key] is None
                ):
                    events[key] = t

        rows.append(events)

    return rows


def event_comparison(rows, first, second):
    paired = [
        row[second] - row[first]
        for row in rows
        if row[first] is not None
        and row[second] is not None
    ]

    result = statistics(
        paired, len(rows)
    )

    result.update({
        "positive": sum(
            x > 0 for x in paired
        ),
        "zero": sum(
            x == 0 for x in paired
        ),
        "negative": sum(
            x < 0 for x in paired
        ),
        "missing_pair": (
            len(rows) - len(paired)
        ),
    })

    return result


def regime_audit():
    results = {}

    for name, generator in (
        regimes.REGIMES.items()
    ):
        original = regimes.run_regime(
            generator,
            iterations=500,
            steps=40,
        )

        rows = paired_regime(
            generator,
            iterations=500,
            steps=40,
        )

        independent = {}

        for key in [
            "dyn_thr", "dyn_rej",
            "sta_thr", "sta_rej",
        ]:
            values = [
                row[key]
                for row in rows
                if row[key] is not None
            ]

            metrics = statistics(
                values, 500
            )

            independent[key] = metrics

            old_mean, old_std, old_rate = (
                original[key]
            )

            if not values:
                assert old_mean is None
                assert old_std is None

            else:
                assert math.isclose(
                    old_mean,
                    metrics["mean"],
                    abs_tol=1e-12,
                    rel_tol=0,
                )

                assert math.isclose(
                    old_std,
                    metrics["std_population"],
                    abs_tol=1e-12,
                    rel_tol=0,
                )

            assert math.isclose(
                old_rate,
                metrics["detection_rate"] * 100,
                abs_tol=1e-12,
                rel_tol=0,
            )

        expected_lead = None

        if (
            original["dyn_thr"][0] is not None
            and original["sta_rej"][0] is not None
        ):
            expected_lead = (
                original["sta_rej"][0]
                - original["dyn_thr"][0]
            )

        assert original["lead"] == expected_lead

        fp_count = sum(
            row["dyn_thr"] is not None
            and row["dyn_thr"] < 10
            for row in rows
        )

        assert math.isclose(
            original["fp_rate"],
            fp_count / 500 * 100,
            abs_tol=1e-12,
            rel_tol=0,
        )

        results[name] = {
            "trajectories": 500,
            "steps": 40,
            "historical": original,
            "event_statistics": independent,
            "paired_throttle_vs_reject":
                event_comparison(
                    rows, "dyn_thr", "sta_rej"
                ),
            "paired_throttle_vs_throttle":
                event_comparison(
                    rows, "dyn_thr", "sta_thr"
                ),
            "paired_reject_vs_reject":
                event_comparison(
                    rows, "dyn_rej", "sta_rej"
                ),
            "hard_violations": sum(
                row["hard_violation"] is not None
                for row in rows
            ),
        }

        save_json(
            f"regime_{name.lower()}.json",
            rows,
        )

    assert len(results) == 3

    return results


# D: Full sensitivity results.


def sensitivity_audit():
    weight_rows = sensitivity.sweep_weights()

    threshold_rows = (
        sensitivity.sweep_thresholds()
    )

    assert len(weight_rows) == 231
    assert len(threshold_rows) == 30

    canonical = [
        row for row in weight_rows
        if abs(row[0] - 0.40) < 1e-12
        and abs(row[1] - 0.35) < 1e-12
        and abs(row[2] - 0.25) < 1e-12
    ]

    assert len(canonical) == 1

    for row in weight_rows:
        assert abs(
            sum(row[:3]) - 1
        ) < 1e-12

        assert all(
            0 <= x <= 1 for x in row[:3]
        )

        assert 0 <= row[5] <= 100
        assert row[4] >= 0

    for row in threshold_rows:
        assert 0 <= row[0] < row[1] <= 1
        assert 0 <= row[4] <= 100
        assert row[3] >= 0

    canonical_threshold = [
        row
        for row in threshold_rows
        if abs(row[0] - 0.35) < 1e-12
        and abs(row[1] - 0.75) < 1e-12
    ]

    assert len(canonical_threshold) == 1

    assert (
        canonical[0][3:6]
        == canonical_threshold[0][2:5]
    )

    histories = {}

    for size in [
        3, 5, 10, 15, 20, 30, 50
    ]:
        rows = paired_regime(
            sensitivity.generate_trajectory,
            iterations=400,
            steps=36,
            history_size=size,
        )

        histories[str(size)] = (
            event_comparison(
                rows, "dyn_thr", "sta_rej"
            )
        )

    save_json(
        "sensitivity_weights.json",
        weight_rows,
    )

    save_json(
        "sensitivity_thresholds.json",
        threshold_rows,
    )

    save_json(
        "sensitivity_history.json",
        histories,
    )

    return {
        "weight_configurations": len(weight_rows),
       "threshold_configurations": 42,
"threshold_configurations_with_pairs": len(
    threshold_rows
),
"threshold_configurations_without_pairs": (
    42 - len(threshold_rows)
),
        "history_configurations": len(histories),
        "iterations_per_configuration": 400,
        "canonical_row": canonical[0],
        "minimum_weight_lead": min(
            row[3] for row in weight_rows
        ),
        "maximum_weight_lead": max(
            row[3] for row in weight_rows
        ),
        "minimum_threshold_lead": min(
            row[2] for row in threshold_rows
        ),
        "maximum_threshold_lead": max(
            row[2] for row in threshold_rows
        ),
        "history_results": histories,
    }


# E: Final report and integrity.


def main():
    OUTPUT.mkdir(
        parents=True,
        exist_ok=True,
    )

    changed = git(
        "diff",
        "--name-only",
        BASELINE,
        "HEAD",
        "--",
        *PROTECTED,
    )

    assert not changed, changed

    initial_hashes = source_hashes()

    replay = [
        replay_program(name)
        for name in PROGRAMS
    ]

    stochastic_results = stochastic_audit()

    regime_results = regime_audit()

    sensitivity_results = (
        sensitivity_audit()
    )

    final_hashes = source_hashes()

    assert initial_hashes == final_hashes

    assert not git(
        "diff",
        "--name-only",
        "HEAD",
        "--",
        *PROTECTED,
    )

    summary = {
        "stage": "RT07.1",
        "status": "PASS",
        "validator_version": "1.2.1",
        "commit": git("rev-parse", "HEAD"),
        "baseline": BASELINE,
        "python": sys.version,
        "seed": SEED,
        "cli_programs": replay,
        "stochastic": stochastic_results,
        "regimes": regime_results,
        "sensitivity": sensitivity_results,
        "source_integrity": {
            "status": "PASS",
            "sha256": initial_hashes,
        },
        "scope": {
            "synthetic_trajectories": True,
            "same_environment_replay": True,
            "historical_parameters_preserved": True,
            "historical_sources_modified": False,
            "post_hoc_rescaling": False,
            "external_validation": False,
            "production_readiness_established": False,
            "exhaustive_v120_equivalence": False,
        },
        "limitations": [
            "THROTTLE and REJECT differ in severity.",
            "Historical FP means THROTTLE before t=10.",
            "Missing event pairs are reported separately.",
            "Regime mean differences are not always "
            "paired mean differences.",
            "Historical CLI banners retain v1.2.0 labels.",
            "Sensitivity weight rows do not expose "
            "event-pair denominators.",
            "A zero historical lead can encode "
            "an absence of measurable pairs.",
        ],
    }

    ensure_finite(summary)

    save_json("summary.json", summary)

    print(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ),
        flush=True,
    )

    print(
        "RT07.1 EXPERIMENTAL REVALIDATION: PASS"
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
