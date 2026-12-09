from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.primitives import StatevectorSampler, BackendSamplerV2
from qiskit.visualization import plot_histogram
from qiskit_ibm_runtime.fake_provider import FakeHanoiV2
from qiskit_aer import AerSimulator

nqubits = 5

control = QuantumRegister(nqubits, 'control')
target = QuantumRegister(1, 'target')
meas = ClassicalRegister(nqubits, 'meas')
qc = QuantumCircuit(control, target, meas)


qc.h(control)

qc.x(target)
qc.h(target)
qc.barrier()

for i in range(nqubits) : 
    qc.cx(control[i], target)
qc.barrier()

qc.h(control)
qc.barrier()

qc.measure(control, meas)

display(qc.draw('mpl'))


sampler = StatevectorSampler()
counts = sampler.run([(qc,)], shots = 1024).result()[0].data.meas.get_counts()

display(plot_histogram(counts))


backend = FakeHanoiV2()
sim = AerSimulator.from_backend(backend)
sam = BackendSamplerV2(backend = sim)
qc_noise = transpile(qc, backend = sim)

counts = sam.run([(qc_noise,)], shots = 1024).result()[0].data.meas.get_counts()
display(plot_histogram(counts))