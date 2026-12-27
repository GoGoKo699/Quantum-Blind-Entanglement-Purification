"""Exact PPT certificates for both three-pair conditional fidelity bounds.

All arithmetic is rational. Matrix coordinates and the signs of W are derived
in science/three-pair-optimum.md. Indices are zero based, output first.
"""
from itertools import product
from math import comb, factorial

from sympy import Matrix, Rational, eye, kronecker_product as kron, ones, symbols, zeros

I = eye(2)
Z = Matrix.diag(1, -1)
X = Matrix([[0, 1], [1, 0]])
PAULI = (I, Z, X, Z*X)
STRINGS = list(product(range(4), repeat=4))
DIMS = (2, 3, 1)
LOWER = sum((kron(*([I]*i + [Matrix([[0, 0], [1, 0]])] + [I]*(3-i)))
             for i in range(4)), zeros(16))
t = symbols("t")


def require(truth, message):
    if not truth:
        raise AssertionError(message)


def singlet(i, j):
    column = zeros(16, 1)
    column[8 >> i], column[8 >> j] = 1, -1
    return column


def paired(i, j, k):
    column = zeros(16, 1)
    for a, sign_a in ((0, 1), (i, -1)):
        for b, sign_b in ((j, 1), (k, -1)):
            column[(8 >> a) + (8 >> b)] = sign_a * sign_b
    return column


B = (Matrix.hstack(paired(1, 2, 3), paired(2, 3, 1)),
     Matrix.hstack(*(singlet(0, i) for i in (1, 2, 3))),
     eye(16)[:, 0])


def sectors(j):
    v = B[j]
    require(LOWER.T*v == zeros(*v.shape), "highest weight")
    require(v.rank() == DIMS[j], "multiplicity")
    for h in range(2*j+1):
        norm2 = factorial(h)**2 * comb(2*j, h)
        require(v.T*v == norm2 * B[j].T*B[j], "ladder normalization")
        yield v, (2*j+1) * norm2
        v = LOWER*v
    require(v == zeros(*v.shape), "lowest weight")


def coordinates(j):
    rows = list(sectors(j))
    result = []
    for string in STRINGS:
        word = kron(*(PAULI[i] for i in string))
        result.append(sum((v.T*word*v / divisor for v, divisor in rows),
                          zeros(DIMS[j])))
    return result


def transpose_b(matrix, m, n):
    return Matrix(m*n, m*n, lambda i, j: matrix[(i//n)*n+j%n, (j//n)*n+i%n])


def psd_rank(matrix):
    require(matrix == matrix.T, "asymmetric certificate")
    # A negative eigenvalue would give det(xI + matrix) a positive root.
    require(min((-matrix).charpoly().all_coeffs()) >= 0, "indefinite certificate")
    return matrix.rank()


def split_01():
    block = Matrix([[210, 78, 78, -78], [78, 120, -78, -120],
                    [78, -78, 210, 78], [-78, -120, 78, 120]])
    embedding = eye(6)[:, [1, 2, 3, 5]]
    return embedding * block * embedding.T


def split_11():
    result = zeros(9)
    for i, j, k, l in product(range(3), repeat=4):
        if i == j or k == l:
            continue
        if (i, j) == (k, l):
            value = 98
        elif (i, j) == (l, k):
            value = -77
        else:
            value = 40 if i == k or j == l else -43
        result[3*i+j, 3*k+l] = value
    return result


def wedge():
    e, result = ones(3, 1), zeros(9)
    for i in range(3):
        v = kron(e, eye(3)[:, i]) - kron(eye(3)[:, i], e)
        result += v*v.T
    return result * Rational(4, 3)


def y_part(a, b, heterogeneous, power, coefficient):
    if power == 0 or a == b == 0:
        return transpose_b(coefficient, DIMS[a], DIMS[b])
    if (a, b) == (0, 1) and heterogeneous and power in (1, 2):
        return split_01() * Rational(64, 9)
    if a == b == 1:
        if heterogeneous and power <= 4:
            weights = [0, 1, Rational(3, 2), 1, Rational(1, 4)]
            return split_11() * Rational(64, 9) * weights[power]
        weights = [0, 0, 0, 0, 0, 8, 0] if heterogeneous else [0, 288, 224, 80, 8, 0]
        return wedge() * weights[power]
    return zeros(coefficient.rows)


def certify(a, b, heterogeneous, coords):
    m, n = DIMS[a], DIMS[b]
    grouped = [[zeros(m*n) for _ in range(4)] for _ in range(2)]
    for index, code in enumerate(STRINGS):
        k = sum(j != 0 and (not heterogeneous or i+1 != j) for i, j in enumerate(code[1:]))
        word = kron(coords[a][index], coords[b][index])
        grouped[1][k] += word
        if code[0] == 0:
            grouped[0][k] += word
    if heterogeneous:
        z, y = 2+t, t
        A = 3*(t+1)**3+1
        D = A+(t+1)**2+3*(t+1)
    else:
        z, y = 3+t, 1+t
        A, D = (z*z+7*y*y)/4, z*z-z*y+2*y*y
    W = sum((z**(3-k)*y**k*(4*A*grouped[0][k]-D*grouped[1][k])
             for k in range(4)), zeros(m*n)).expand()
    residual = W.copy()
    ranks = []
    for power in range(6+int(heterogeneous)):
        coefficient = W.applyfunc(lambda entry: entry.coeff(t, power))
        residual -= coefficient * t**power
        Y = y_part(a, b, heterogeneous, power, coefficient)
        U = coefficient - transpose_b(Y, m, n)
        ranks.append((psd_rank(U), psd_rank(Y)))
        if power == 2:
            if (a, b) == (0, 0):
                kernel = Matrix([[1, -1], [1, 0], [1, 0], [0, 1]])
                require(Y.rank() == 2 and Y*kernel == zeros(4, 2), "equality rays")
            else:
                require(U.rank() == m*n, "strict sector")
    require(residual.expand() == zeros(m*n), "missing polynomial coefficients")
    return len(ranks)


if __name__ == "__main__":
    require(B[0].T*B[0] == Matrix([[4, -2], [-2, 4]]), "singlet Gram matrix")
    coords = list(map(coordinates, range(3)))
    total = sum(certify(a, b, het, coords) for het in (False, True)
                for a in range(3) for b in range(a, 3))
    require(total == 78, "incomplete certificate")
    print("PASS: 78 exact PPT splits, strict sectors and both equality kernels.")
