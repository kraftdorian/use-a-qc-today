from os import getenv
from dotenv import load_dotenv
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime.executor_sampler import Sampler

load_dotenv()

# https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program#helper-function-for-running-circuits
def run_circuit_and_get_counts(
        circuit,
        backend,
        shots=1000,
        initial_layout=None,
        seed_transpiler=None,
        classical_reg_key="c",
        job_tags=None):
    """
    Runs a quantum circuit on a specified backend and returns the measurement counts.

    Args:
        circuit (QuantumCircuit): The quantum circuit to run.
        backend: The Qiskit backend (real device or simulator).
        shots (int): The number of shots to run the circuit.
        initial_layout (list[int] | None): Initial physical qubit mapping.
        seed_transpiler (int | None): Random seed for the transpiler.
        classical_reg_key (str): Name of the classical register.
        job_tags (list[str] | None): Tags to pass to the Sampler job.

    Returns:
        dict: A dictionary of measurement counts.
    """
    pm = generate_preset_pass_manager(backend=backend, optimization_level=1, initial_layout=initial_layout, seed_transpiler=seed_transpiler)
    isa_circuit = pm.run(circuit)

    sampler = Sampler(mode=backend)

    origin = getenv("QPU_JOB_ORIGIN")
    tags = list(job_tags or [])

    if origin and origin not in tags:
        tags.append(origin)

    if tags:
        sampler.options.environment.job_tags = tags

    job = sampler.run([isa_circuit], shots=shots)
    result = job.result()

    return result[0].data[classical_reg_key].get_counts()
