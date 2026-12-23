# Use a Quantum Computer Today - My Journey

Documenting my journey through IBM Quantum's [Use a Quantum Computer Today](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today) course.\
I'm primarily using Jupyter Notebooks, Python, Qiskit and OpenQASM 3.

Alongside the course material, I'm exploring quantum circuit design, simulation, transpilation and execution on real IBM Quantum hardware.

This repository also includes my own experiments inspired by the concepts covered throughout the course.

## Lessons

### Build and run your first quantum program

* [Creating my first program - the Φ⁺ state](lessons/01-build-and-run-your-first-quantum-program/bell.ipynb)

#### Objectives

* [Preparing three additional Bell states](lessons/01-build-and-run-your-first-quantum-program/objectives/bell-basis.ipynb)

#### My further exploration

* [Running an OpenQASM circuit in Qiskit](lessons/01-build-and-run-your-first-quantum-program/running_qasm.ipynb)
* [Retrieving results from an IBM Quantum job](lessons/01-build-and-run-your-first-quantum-program/results_retrieval.ipynb)
* [Comparing histograms with different shot counts](lessons/01-build-and-run-your-first-quantum-program/shots_count_histogram.ipynb)

### Quantum mechanics basics

#### Objectives

* [Exploring the linear algebra behind the Ψ⁻ state preparation circuit](lessons/02-quantum-mechanics-basics/psi_minus.ipynb)

## My experiments

### GHZ⁺ Parity

#### Objectives

* [Exploring how the RZ rotation angle affects GHZ⁺ parity](experiments/ghz-parity/ghz.ipynb)

#### My further exploration

* [Understanding hardware and transpilation optimization levels](experiments/ghz-parity/transpilation.ipynb)
* [Investigating how physical qubit layouts affect measurement outcomes](experiments/ghz-parity/fez.ipynb)
