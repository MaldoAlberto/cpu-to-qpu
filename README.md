# From CPU to QPU

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MaldoAlberto/cpu-to-qpu/blob/main/cpu_to_qpu.ipynb)

**How a quantum computer fits into high-performance computing, measured on one workload.**

The notebook [`cpu_to_qpu.ipynb`](cpu_to_qpu.ipynb) simulates the same quantum circuit with:

1. a plain Python loop (CPU, interpreted),
2. NumPy (vectorized, SIMD),
3. Numba on one core (compiled),
4. Numba on all cores (parallel),
5. a GPU (CUDA on NVIDIA, Metal on Apple),

explains the **FPGA** (control electronics and real-time error-correction decoding), and compares all of them with a **real QPU** run on IBM's `ibm_marrakesh` for 4 to 64 qubits.

It closes with how HPC changes when QPUs become accelerators, and the hard problems: latency, shots, noise, real-time decoding, scheduling and calibration drift.

## What you will see

- Simulation is **memory-bound**: compiled code is ~330× faster than a Python loop, but 8 cores give only ~2× over one, and the M1's integrated GPU does not win.
- The statevector doubles per qubit; the QPU's time per shot (0.30 ms) does not depend on the qubit count.
- The QPU's error on ⟨Z⟩ stays near 0.03 from 16 to 48 qubits without mitigation; one bad physical qubit can dominate a run.
- This circuit is still classically easy at 64 qubits (light cone), a reminder that "more qubits" does not mean "beyond classical".

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook cpu_to_qpu.ipynb
```

Or click **Open In Colab** above: nothing to install. For the GPU section, choose *Runtime > Change runtime type > T4 GPU* to see CUDA. Free Colab has 2 CPU cores, so the speed-ups differ from the M1 numbers in the notebook. No IBM Quantum account is needed: the QPU results are in [`qpu_results.json`](qpu_results.json).

To repeat the hardware run (free IBM Quantum Open Plan, about 12 s of QPU time):

```bash
pip install qiskit==2.6.2 qiskit-ibm-runtime==0.51.0
python hardware/run_qpu.py --apikey-file path/to/apikey.json --dry-run
python hardware/run_qpu.py --apikey-file path/to/apikey.json
```

Never commit your API key.

## Files

| File | Content |
|---|---|
| `cpu_to_qpu.ipynb` | The tutorial, executed (Apple M1, 8 cores, 8 GB) |
| `GLOSSARY.md` | Every term in plain words |
| `qpu_results.json` | Counts, layout and timing from job `dbml7hl8mdtc73d86bpg` on `ibm_marrakesh` |
| `hardware/run_qpu.py` | The script that produced it |

Companion tutorial: [dqc-qem-qec-tutorial](https://github.com/MaldoAlberto/dqc-qem-qec-tutorial), one algorithm through noise, error mitigation and error correction on the same processor.

Author: Alberto Maldonado Romo
