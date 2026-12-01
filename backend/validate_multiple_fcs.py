"""Day 28 real-file checks; run with python -m backend.validate_multiple_fcs.

Uses installed fcsparser instrument fixtures by default, or supplied FCS paths.
Does not modify inputs. JSON observations go to stdout; diagnostics to stderr.
"""

import contextlib
import hashlib
import json
from pathlib import Path
import sys
import time

import flowkit
import numpy as np

from .analyzer import analyze_fcs
from .fcs_reader import apply_rectangular_gate, read_fcs, read_scatter_data


def validate_file(path):
    print(f"Checking {path}", file=sys.stderr, flush=True)
    report = {"file": str(path), "checks": [], "errors": []}
    try:
        report["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        sample = flowkit.Sample(str(path))
        raw = sample.get_events(source="raw")
        channels = list(sample.pnn_labels)
        info = read_fcs(str(path))
        assert info["events"] == len(raw)
        assert info["channels"] == channels
        report.update(events=len(raw), channels=channels)
    except Exception as error:
        report["errors"].append(f"load: {type(error).__name__}: {error}")
        return report
    combinations = [channels[:2], channels[-2:]]
    for selected in combinations:
        try:
            values = raw[:, [channels.index(c) for c in selected]]
            low, high = np.quantile(values, [.25, .75], axis=0)
            expected = ((values >= low) & (values <= high)).all(axis=1)
            gate = apply_rectangular_gate(str(path), *selected, low[0], high[0], low[1], high[1])
            assert gate["count"] == int(expected.sum())
            assert len(gate["selected_events"]) == gate["count"]
            np.testing.assert_allclose(
                np.asarray([[event[c] for c in channels] for event in gate["selected_events"]]).reshape(-1, len(channels)),
                raw[expected])
            assert gate["percentage"] == gate["count"] / len(raw) * 100
            scatter = read_scatter_data(str(path), *selected)
            assert len(scatter["points"]) == min(len(raw), 10000)
            report["checks"].append({"channels": selected, "gate_count": gate["count"],
                                     "scatter_count": len(scatter["points"])})
        except Exception as error:
            report["errors"].append(f"manual {selected}: {type(error).__name__}: {error}")
        for algorithm, options in [
            ("kmeans", {"n_clusters": 2}), ("kmeans", {"n_clusters": 3}),
            ("dbscan", {"eps": .05, "min_samples": 10}),
            ("dbscan", {"eps": .15, "min_samples": 20}),
            ("hdbscan", {"min_cluster_size": 20, "min_samples": 5}),
            ("hdbscan", {"min_cluster_size": 50, "min_samples": 10}),
        ]:
            print(f"  {selected}: {algorithm} {options}", file=sys.stderr, flush=True)
            start = time.perf_counter()
            try:
                result = analyze_fcs(str(path), selected, algorithm, options)
                prepared = result["preprocessing"]
                indices = prepared["event_indices"]
                labels = np.asarray(result["clustering"]["labels"])
                finite = np.isfinite(values).all(axis=1)
                assert indices == np.flatnonzero(finite).tolist()
                assert len(labels) == len(indices)
                populations = result["statistics"]["clusters"] + [result["statistics"]["noise"]]
                assert sum(p["count"] for p in populations) == len(indices)
                for population in populations:
                    members = values[indices][labels == population["label"]]
                    assert len(members) == population["count"]
                    for column, channel in enumerate(selected):
                        for name, operation in [("min", np.min), ("max", np.max),
                                                ("mean", np.mean), ("median", np.median)]:
                            actual = population["statistics"][channel][name]
                            if len(members):
                                np.testing.assert_allclose(actual, operation(members[:, column]))
                            else:
                                assert actual is None
                json.dumps(result, allow_nan=False)
                report["checks"].append({"channels": selected, "algorithm": algorithm,
                    "parameters": options, "retained": len(indices),
                    "clusters": result["clustering"]["n_clusters"],
                    "noise": result["clustering"]["noise_count"],
                    "seconds": round(time.perf_counter() - start, 3)})
            except Exception as error:
                report["errors"].append(f"{algorithm} {selected} {options}: {type(error).__name__}: {error}")
    return report


def main():
    paths = [Path(p) for p in sys.argv[1:]]
    if not paths:
        import fcsparser
        root = Path(fcsparser.__file__).parent / "tests/data/FlowCytometers"
        paths = [root / name for name in [
            "cyflow_cube_8/cyflow_cube_8.fcs",
            "FACSCaliburHTS/Sample_Well_A02.fcs", "FACS_Diva/facs_diva_test.fcs",
            "GuavaMuse/Guava Muse.fcs"]]
    with contextlib.redirect_stdout(sys.stderr):
        reports = [validate_file(path) for path in paths]
    print(json.dumps({"datasets": reports, "scope": "Python pipeline; no interactive Electron verification"},
                     indent=2, allow_nan=False))
    return int(any(report["errors"] for report in reports))


if __name__ == "__main__":
    sys.exit(main())
