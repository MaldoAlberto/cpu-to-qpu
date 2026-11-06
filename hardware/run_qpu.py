"""Run the benchmark circuit (L layers of RY(theta) on every qubit + a CZ chain) on a real IBM QPU
for several qubit counts, and save counts plus timing to qpu_results.json.

Usage:
    python hardware/run_qpu.py --apikey-file path/to/apikey.json --dry-run
    python hardware/run_qpu.py --apikey-file path/to/apikey.json
The key is read from the file and never stored.
"""
import argparse, json, os, time
from datetime import datetime, timezone

from qiskit import QuantumCircuit
from qiskit.transpiler import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

THETA, LAYERS = 0.3, 3
NS = [4, 8, 12, 16, 20, 24, 32, 48, 64]
SHOTS = 4_000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "qpu_results.json")


def benchmark_circuit(n, layers=LAYERS, theta=THETA):
    qc = QuantumCircuit(n)
    for _ in range(layers):
        for q in range(n):
            qc.ry(theta, q)
        for q in range(n - 1):
            qc.cz(q, q + 1)
    qc.measure_all()
    return qc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apikey-file", required=True)
    ap.add_argument("--backend", default="ibm_marrakesh")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    key = json.load(open(os.path.expanduser(args.apikey_file)))["apikey"]
    service = QiskitRuntimeService(channel="ibm_quantum_platform", token=key)
    backend = service.backend(args.backend)
    pm = generate_preset_pass_manager(optimization_level=1, backend=backend, seed_transpiler=7)

    pubs, meta = [], []
    for n in NS:
        isa = pm.run(benchmark_circuit(n))
        ops = isa.count_ops()
        layout = isa.layout.final_index_layout()[:n]
        pubs.append((isa, None, SHOTS))
        meta.append({"n": n, "layout": layout, "cz": ops.get("cz", 0), "swaps_free": ops.get("cz", 0) == LAYERS * (n - 1),
                     "depth": isa.depth()})
        print(f"n={n:3d} cz={ops.get('cz', 0):4d} (ideal {LAYERS * (n - 1)}) depth={isa.depth()}")
    usage = service.usage()
    print("QPU seconds used / remaining:", usage.get("usage_consumed_seconds"), usage.get("usage_remaining_seconds"),
          "| pending jobs:", backend.status().pending_jobs)
    if args.dry_run:
        return

    t0 = time.time()
    job = SamplerV2(mode=backend).run(pubs)
    print("submitted", job.job_id())
    result = job.result()
    wall = time.time() - t0
    spans = []
    try:
        for span in result.metadata["execution"]["execution_spans"]:
            spans.append({"start": span.start.isoformat(), "stop": span.stop.isoformat(),
                          "duration_s": (span.stop - span.start).total_seconds(),
                          "pubs": sorted(span.pub_idxs) if hasattr(span, "pub_idxs") else None})
    except Exception as e:                                   # metadata layout differs between versions
        spans = [{"error": repr(e)}]
    data = {
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "backend": backend.name, "job_id": job.job_id(), "theta": THETA, "layers": LAYERS, "shots": SHOTS,
        "wall_time_s": wall,
        "qpu_seconds": job.metrics().get("usage", {}).get("qpu_charge_time_seconds") or job.usage(),
        "execution_spans": spans,
        "runs": [{**m, "counts": pub.data.meas.get_counts()} for m, pub in zip(meta, result)],
    }
    with open(OUT, "w") as f:
        json.dump(data, f)
    print("wrote", os.path.relpath(OUT), "| wall", round(wall, 1), "s | QPU", data["qpu_seconds"], "s")


if __name__ == "__main__":
    main()
