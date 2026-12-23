"""Quantum Coin Simulator: a simple Hadamard-based quantum circuit.

Runs 1,000 shots on Qiskit's Aer simulator, prints measurement counts,
and plots the observed probabilities for outcomes 0 and 1.
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

SHOTS = 1000

# Prepare a single qubit, put it into superposition, and measure it.
circuit = QuantumCircuit(1, 1)
circuit.h(0)
circuit.measure(0, 0)

print("Quantum Coin Circuit:")
print(circuit.draw())

simulator = AerSimulator()
compiled_circuit = transpile(circuit, simulator)
result = simulator.run(compiled_circuit, shots=SHOTS).result()
counts = result.get_counts()

print(f"Measurement counts ({SHOTS} shots):", counts)

# Convert counts into probabilities, including an outcome if it wasn't observed.
probability_0 = counts.get("0", 0) / SHOTS
probability_1 = counts.get("1", 0) / SHOTS

outcomes = ["0", "1"]
probabilities = [probability_0, probability_1]

plt.bar(outcomes, probabilities)
plt.title("Quantum Coin Simulator: Measurement Probabilities")
plt.xlabel("Measured Outcome")
plt.ylabel("Observed Probability")
plt.ylim(0, 1)
plt.show()
