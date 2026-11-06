# Glossary

Terms used in [`cpu_to_qpu.ipynb`](cpu_to_qpu.ipynb), in plain words.

| Term | Meaning |
|---|---|
| **Amplitude** | One complex number in the statevector. Its squared size is the probability of one bitstring. |
| **ASIC** | A chip designed for one fixed job. Faster and more efficient than an FPGA, but it cannot be rewired. |
| **Bandwidth (memory)** | How many bytes per second can move between memory and the processor. The limit for statevector simulation. |
| **Calibration** | The regular measurement of each qubit's quality (lifetimes, gate and readout errors). It changes during the day. |
| **Clifford circuit** | A circuit made only of H, S, CNOT and similar gates. A classical computer simulates it efficiently (Gottesman–Knill theorem). |
| **Compiled code** | Code translated to machine instructions before it runs. Much faster than interpreted Python. Numba compiles Python functions. |
| **Core** | One independent processing unit inside a CPU. This laptop has 8. |
| **CPU** | The general-purpose processor. Good at any task, with a few powerful cores. |
| **CUDA** | NVIDIA's platform for programming its GPUs. Apple GPUs use Metal instead. |
| **CZ gate** | A two-qubit gate that flips the sign of the amplitude when both qubits are 1. |
| **Decoder (QEC)** | Classical software or hardware that reads error-correction measurements and decides which correction to apply. |
| **Error mitigation (QEM)** | Classical post-processing and extra runs that reduce the effect of noise on averages, without extra qubits. |
| **Error correction (QEC)** | Encoding one logical qubit in many physical qubits so errors can be detected and corrected while the computation runs. |
| **FPGA** | Field-programmable gate array: a chip whose logic is rewired for one task. Very low, fixed latency. |
| **GPU** | Graphics processing unit: thousands of simple cores and fast memory, good at uniform operations on large arrays. |
| **HPC** | High-performance computing: supercomputers and the software that runs on them. |
| **Interpreted code** | Code read and executed line by line by another program (the Python interpreter). Flexible but slow in loops. |
| **Kernel (GPU)** | A small program launched on all GPU cores at once. Each launch has a fixed overhead. |
| **Latency** | The delay before a result arrives. For a cloud QPU, mostly queue and network time. |
| **Light cone** | The set of qubits that can influence a given qubit after a few layers of gates. In shallow circuits it is small. |
| **Memory-bound** | A program whose speed is set by memory bandwidth, not by arithmetic. |
| **Metal (MPS)** | Apple's GPU programming platform. PyTorch calls the Apple GPU device `mps`. |
| **Parallel code** | Code that splits work across several cores at the same time. |
| **QPU** | Quantum processing unit: the chip of physical qubits, with its control electronics. |
| **Qubit (physical)** | One real qubit on the chip. The compiler maps circuit qubits onto physical qubits (the layout). |
| **Roofline model** | A simple model: a program runs at the lower of the processor's arithmetic peak and what memory bandwidth allows. |
| **RY gate** | A one-qubit rotation by an angle θ around the Y axis. |
| **Shot** | One run of a circuit ending in one measured bitstring. Averages need many shots. |
| **Shot noise** | The statistical error from using a finite number of shots. It shrinks as 1/√shots. |
| **SIMD** | Single instruction, multiple data: CPU instructions that process several numbers at once. Used by vectorized code. |
| **Slurm** | A common job scheduler on supercomputers. |
| **Statevector** | The list of all 2^n amplitudes of an n-qubit state. Simulating it exactly needs 8·2^n bytes in single precision. |
| **T1** | The energy lifetime of a qubit: how long it keeps a 1 before decaying to 0. |
| **Tensor network** | A classical method that stores a quantum state as many small connected tensors. Efficient when entanglement is low. |
| **Unified memory** | Memory shared by CPU and GPU on the same chip (Apple M-series). No copying, but also no separate faster GPU memory. |
| **Vectorized code** | Code written as whole-array operations instead of explicit loops, so a library runs the loop in compiled, SIMD code. |
| **⟨Z⟩ (expectation of Z)** | The average of +1 (measured 0) and −1 (measured 1) over many shots for one qubit. |
