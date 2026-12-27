import numpy as np
from scipy.linalg import expm
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate
from qiskit.quantum_info import Statevector, DensityMatrix
from qiskit_aer import AerSimulator

# =====================================================================
# A. M_sim(t) = |<psi_0 | e^{iHt} U_sim(t) | psi_0>|^2
#    (Đo đồng thời sai số thuật toán + nhiễu phần cứng)
# =====================================================================
def m_sim_ideal(qc_prep: QuantumCircuit, qc_u_sim: QuantumCircuit, H_mat: np.ndarray, t: float) -> float:

    psi0 = Statevector.from_instruction(qc_prep).data
    psi_exact = expm(-1j * t * H_mat) @ psi0
    psi_sim = Statevector.from_instruction(qc_prep.compose(qc_u_sim)).data
    return float(abs(np.vdot(psi_exact, psi_sim)) ** 2)

def m_sim_noisy_dm(
    qc_prep: QuantumCircuit,
    qc_u_sim: QuantumCircuit,
    H_mat: np.ndarray,
    t: float,
    noise_model=None,
    opt_level: int = 1,
    seed: int = 42,
) -> float:

    psi0 = Statevector.from_instruction(qc_prep).data
    psi_exact = expm(-1j * t * H_mat) @ psi0

    qc = qc_prep.compose(qc_u_sim)
    qc.save_density_matrix()

    sim = AerSimulator(method="density_matrix", noise_model=noise_model)
    tqc = transpile(qc, sim, optimization_level=opt_level, seed_transpiler=seed)
    res = sim.run(tqc, seed_simulator=seed).result()
    rho_sim = np.asarray(res.data(0)["density_matrix"].data, dtype=complex)
    return float(np.real(psi_exact.conj().T @ rho_sim @ psi_exact))

def m_sim_shots(
    qc_prep: QuantumCircuit,
    qc_u_sim: QuantumCircuit,
    H_mat: np.ndarray,
    t: float,
    sim: AerSimulator,
    backend=None,
    shots: int = 4000,
    opt_level: int = 3,
    seed: int = 42,
) -> float:
    
    n = qc_u_sim.num_qubits
    U_exact_inv = expm(1j * t * H_mat)

    qc = qc_prep.compose(qc_u_sim)
    qc.barrier()
    qc.append(UnitaryGate(U_exact_inv, label="exp(+iHt)"), range(n))
    qc.compose(qc_prep.inverse(), inplace=True)
    qc.measure_all()

    tqc = transpile(qc, backend=backend, optimization_level=opt_level, seed_transpiler=seed) if backend else \
          transpile(qc, sim, optimization_level=opt_level, seed_transpiler=seed)
    counts = sim.run(tqc, shots=shots, seed_simulator=seed).result().get_counts()
    return counts.get("0" * n, 0) / shots

# =====================================================================
# B. M_echo(t) = |<psi_0 | U_sim^†(t) U_sim(t) | psi_0>|^2
#    (Cô lập nhiễu phần cứng; bằng 1 nếu không có nhiễu không kết hợp)
# =====================================================================
def m_echo_dm(
    qc_prep: QuantumCircuit,
    qc_u_sim: QuantumCircuit,
    noise_model=None,
    opt_level: int = 1,
    seed: int = 42,
) -> float:
    
    qc = qc_prep.compose(qc_u_sim)
    qc.barrier()  
    qc.compose(qc_u_sim.inverse(), inplace=True)
    qc.compose(qc_prep.inverse(), inplace=True)
    qc.save_density_matrix()

    sim = AerSimulator(method="density_matrix", noise_model=noise_model)
    tqc = transpile(qc, sim, optimization_level=opt_level, seed_transpiler=seed)
    res = sim.run(tqc, seed_simulator=seed).result()
    rho_echo = np.asarray(res.data(0)["density_matrix"].data, dtype=complex)
    return float(np.real(rho_echo[0, 0]))

def m_echo_shots(
    qc_prep: QuantumCircuit,
    qc_u_sim: QuantumCircuit,
    sim: AerSimulator,
    backend=None,
    shots: int = 4000,
    opt_level: int = 3,
    seed: int = 42,
) -> float:
    
    n = qc_u_sim.num_qubits
    qc = qc_prep.compose(qc_u_sim)
    qc.barrier() 
    qc.compose(qc_u_sim.inverse(), inplace=True)
    qc.compose(qc_prep.inverse(), inplace=True)
    qc.measure_all()

    tqc = transpile(qc, backend=backend, optimization_level=opt_level, seed_transpiler=seed) if backend else \
          transpile(qc, sim, optimization_level=opt_level, seed_transpiler=seed)
    counts = sim.run(tqc, shots=shots, seed_simulator=seed).result().get_counts()
    return counts.get("0" * n, 0) / shots