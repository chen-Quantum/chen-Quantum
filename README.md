# Chen Gadi

[Research](https://chengadi.science/research/) · **[Project videos and interactive demos](https://chengadi.science/projects/)** · [Teaching](https://chengadi.science/teaching/)

**Which information is worth keeping?** I study this question in quantum error correction and machine learning. A syndrome measurement can destroy coherence that would help a decoder. A symmetry can make a classifier ignore the one feature that distinguishes two labels.

[![An adaptive measurement tree, a weighted graph cut and the eight symmetries of a square acting on a single shape.](figures/research.svg)](https://chengadi.science/projects/)

## Three experiments

### [Adaptive Stabilizer Readout](https://chengadi.science/projects/adaptive-stabilizer-readout/)

In an ideal five-qubit code simulation, the first two measurement outcomes can guide the choice of a third stabilizer. At 19% independent amplitude damping, this reduced entanglement infidelity by **6.73%** relative to the best fixed triple. The restriction to stabilizer products matters. A fixed measurement with nonlinear syndrome grouping does better here.

[Trace a measurement](https://chengadi.science/projects/adaptive-stabilizer-readout/#lab) · [Verify the bounds](https://github.com/chen-Quantum/adaptive-stabilizer-readout/blob/main/docs/certificate.md) · [Code](https://github.com/chen-Quantum/adaptive-stabilizer-readout)

### [Second Cut](https://chengadi.science/projects/second-cut/)

In a QAOA simulation, repairing noisy samples appeared to improve a graph partitioning algorithm. But each repair also evaluated more candidate solutions. When I matched the number of objective evaluations, clean samples won on **all 80 test graphs**.

[Compare the two controls](https://chengadi.science/projects/second-cut/#lab) · [Inspect the data](https://github.com/chen-Quantum/second-cut/blob/main/results.csv) · [Code](https://github.com/chen-Quantum/second-cut)

### [QEGK Vision](https://chengadi.science/projects/qegk-vision/)

Averaging over the eight symmetries of a square let both a Gaussian kernel and a quantum fidelity kernel classify **317 of 320** synthetic shapes correctly. On paired horizontal and vertical bars, invariance forces identical predictions for opposite labels. Accuracy falls to exactly **50%**.

[Switch the task](https://chengadi.science/projects/qegk-vision/#lab) · [Read the protocol](https://github.com/chen-Quantum/qegk-vision/blob/main/docs/controlled.md) · [Code](https://github.com/chen-Quantum/qegk-vision)

## More experiments

- [CRISP Memory](https://chengadi.science/projects/crisp-memory-preview/) · When a fact changes, how often does memory return the old answer?
- [After the Click](https://chengadi.science/projects/after-the-click/) · Can a detector make more physical errors and still protect a logical qubit better?
- [Coupler Atlas](https://chengadi.science/projects/coupler-atlas/) · How does recalibration change which gate pulse tolerates more drift?

[Browse all 14 projects and their interactive demos →](https://chengadi.science/projects/)
