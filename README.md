# Quantum Coin Simulator

A beginner-friendly Qiskit project that simulates a quantum coin toss using
a single qubit. A Hadamard gate puts the qubit into an equal superposition
of computational-basis states, and measurement produces a probabilistic
result. Repeated shots let us visualize the observed distribution.

## Features
- Builds a one-qubit, one-classical-bit circuit
- Applies a Hadamard gate and measures the qubit
- Runs 1,000 shots using Qiskit's Aer simulator
- Prints measurement counts and plots observed probabilities

## Setup
Use a Python environment compatible with your installed Qiskit versions.

```bash
python -m pip install -r requirements.txt
python quantum_coin_simulator.py
```

## Concepts demonstrated
- Qubit and computational basis
- Superposition via the Hadamard gate
- Quantum measurement
- Repeated sampling and empirical probability

## Resume description
Built a Qiskit-based single-qubit simulator using a Hadamard gate to
demonstrate superposition; ran repeated measurements and visualized
outcome probabilities with Matplotlib.

## Note
This is a reconstructed, clean version based on the project details
discussed in ChatGPT. Verify it against your original notebook before
claiming it is the exact original source.
