"""Run with Python 3 and NumPy. All arrays use the real computational basis."""

from itertools import combinations, product
from math import exp, pi, sqrt, tanh

import numpy as np

TOL = 2e-12


def check(actual, expected, label, tolerance=TOL):
    error = np.linalg.norm(np.asarray(actual) - expected)
    if not error <= tolerance:
        raise AssertionError(f"{label}: error {error:.5g} exceeds {tolerance:.5g}")


def projectors(d):
    # Index order is reference R, receiver A, receiver B.
    bell = np.eye(d).ravel() / sqrt(d)
    left = np.kron(np.outer(bell, bell), np.eye(d))
    right = left.reshape((d,) * 6).transpose(0, 2, 1, 3, 5, 4)
    return left, right.reshape(left.shape)


def scores(d, projectors_ab, p, vacuum, left_mode, right_mode):
    left, right = projectors_ab
    observable = p * left + (1 - p) * right
    upper = np.linalg.eigvalsh(observable)[-1]
    prediction = (1 + sqrt(1 - 4 * p * (1 - p) * (1 - d**-2))) / 2
    check(upper, prediction, "weighted Bell eigenvalue")

    # The last index retains the common branch label after local alignment.
    state = np.zeros((d, d, d, d))
    for x, j in product(range(d), repeat=2):
        if x == j:
            state[x, j, j, j] = vacuum / d
        else:
            state[x, x, j, j] = left_mode / d
            state[x, j, x, j] = right_mode / d
    ref = state.reshape(d, -1)
    check(ref @ ref.T, np.eye(d) / d, "reference marginal")

    columns = state.reshape(d**3, d)
    fa = np.vdot(columns, left @ columns)
    fb = np.vdot(columns, right @ columns)
    check(fa, ((vacuum + (d - 1) * left_mode) / d) ** 2, "left overlap")
    check(fb, ((vacuum + (d - 1) * right_mode) / d) ** 2, "right overlap")
    lower = p * fa + (1 - p) * fb
    if lower > upper + TOL:
        raise AssertionError("paired fidelity exceeds the Bell norm")
    return lower, upper


def check_shell(d, ab):
    # Normalize a,b with b/a taken from the two-dimensional eigenproblem.
    for p in (0.5, 0.57, 0.75, 0.99, 1.0):
        t = d * (2 * p - 1)
        ratio = 2 * (1 - p) / (t + sqrt(t**2 + 4 * p * (1 - p)))
        a = 1 / sqrt(1 + ratio**2 + 2 * ratio / d)
        b = a * ratio
        overlap, cap = scores(d, ab, p, a + b, a, b)
        check(overlap, cap, "shell saturation")
    print(f"d={d}  Bell and shell checks passed")


def check_curvature(d, ab):
    # Pair densities at z and -z. Integrate over z in [0,10].
    nodes, weights = np.polynomial.legendre.leggauss(80)
    baseline = (1 + 1 / d) / 2
    scale = sqrt(d / (d + 1))
    target = (d**2 - 1) / d
    estimates = []
    for c in (0.002, 0.001):
        mass = 0.0
        delta = np.zeros(2)
        for z, w in zip(5 * (nodes + 1), 5 * weights):
            pos = exp(-0.5 * (z - 2 * c) ** 2)
            neg = exp(-0.5 * (z + 2 * c) ** 2)
            weight = w * (pos + neg) / sqrt(2 * pi)
            mass += weight
            u = (1 + tanh(2 * (d + 1) * c * z)) / 2
            pair = scores(d, ab, pos / (pos + neg), sqrt(2) * scale,
                          scale * sqrt(u), scale * sqrt(1 - u))
            delta += weight * (np.asarray(pair) - baseline)
        check(mass, 1, "integrated probability")
        estimates.append(delta / c**2)
        lo, hi = estimates[-1]
        print(f"d={d}  c={c:.3f}  lower={lo:.9f}  upper={hi:.9f}")
    # Cancel the leading c^2 bias in the two difference quotients.
    extrapolated = (4 * estimates[1] - estimates[0]) / 3
    for estimate in extrapolated:
        check(estimate, target, "quadratic coefficient", 2e-7)
    print(f"d={d}  extrapolated={extrapolated}  target={target:.9f}")


def pauli(key):
    # X^x Z^z with key = 2z+x.
    return np.roll(np.diag([1, (-1) ** (key >> 1)]), key & 1, axis=0)


def check_mask():
    # Two Bell inputs. Both physical data qubits happen to land on the low side.
    # Axes: prefix reference, prefix data, hidden reference, hidden data, L, H.
    state = np.zeros((2, 2, 2, 2, 16, 64))
    decoder = np.zeros((64, 64))
    for s, r, u in product(range(4), repeat=3):
        high = 16 * (s ^ r) + 4 * (r ^ u) + u
        v = s ^ u ^ r ^ (r >> 1)
        low = 4 * s + v
        state[..., low, high] = np.einsum("ai,bj->iajb", pauli(s), pauli(r)) / 16
        # Invert H, change u to v, then Hadamard on z and CNOT z -> x.
        x, z = r & 1, r >> 1
        for y in (0, 1):
            out = 16 * s + 4 * (2 * y + (x ^ y)) + v
            decoder[out, high] = (-1) ** (y * z) / sqrt(2)
    check(np.linalg.norm(state), 1, "mask isometry on Bell input")
    check(decoder.T @ decoder, np.eye(64), "local decoder unitarity")

    # Undo the prefix solely from the low label. Trace out all high coordinates.
    for low in range(16):
        inverse = pauli(low >> 2).T
        block = state[..., low, :]
        state[..., low, :] = np.einsum("ab,ibjqh->iajqh", inverse, block)
    matrix = state.reshape(256, 64)
    bell = np.eye(2).ravel() / sqrt(2)
    desired = np.kron(np.outer(bell, bell), np.eye(64) / 64)
    residual = matrix @ matrix.T - desired
    check(residual, 0, "hidden reference decoupling and prefix fidelity")

    # Compare amplitudes, including the entangled junk, after high recovery.
    recovered = (matrix @ decoder.T).reshape(state.shape)
    expected = np.zeros_like(recovered)
    for i, j, q in product(range(2), repeat=3):
        for s, v in product(range(4), repeat=2):
            high = 16 * s + 4 * (2 * j + q) + v
            expected[i, i, j, q, 4 * s + v, high] = 1 / sqrt(128)
    check(recovered, expected, "coherent recovery")
    print(f"mask  reduced-state error={np.linalg.norm(residual):.2e}  "
          f"recovery error={np.linalg.norm(recovered - expected):.2e}")


def check_ranks():
    # All subspaces of F_2^4. Distinct generating bases get one vote per span.
    for k, count in enumerate((1, 15, 35, 15, 1)):
        spaces = set()
        for basis in combinations(range(1, 16), k):
            span = {0}
            for b in basis:
                span |= {x ^ b for x in span}
            if len(span) == 2**k:
                spaces.add(frozenset(span))
        if len(spaces) != count:
            raise AssertionError("incomplete subspace enumeration")
        for r in range(5):
            projected = [len({x & (2**r - 1) for x in space}) for space in spaces]
            deficits = [min(k, r) - (size.bit_length() - 1) for size in projected]
            moment = sum(2**gap - 1 for gap in deficits)
            numerator = (2**min(k, r) - 1) * (2**(4 - max(k, r)) - 1)
            if 15 * moment != count * numerator or moment > count:
                raise AssertionError(f"kernel count at k={k}, r={r}")
            if sum(gap**2 for gap in deficits) > 2 * count:
                raise AssertionError(f"deficit second moment at k={k}, r={r}")
    print("rank  67 subspaces and 5 projection dimensions passed")


if __name__ == "__main__":
    for dimension in (2, 3):
        operators = projectors(dimension)
        check_shell(dimension, operators)
        check_curvature(dimension, operators)
    check_mask()
    check_ranks()
