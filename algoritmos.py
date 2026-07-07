def rev_k(a, k):
    """
    Invierte los k bits del entero a.
    """
    result = 0
    for _ in range(k):
        result = (result << 1) | (a & 1)
        a >>= 1
    return result


def bit_reversal_permutation(A, k):
    """
    Permutación Bit-Reversed utilizando rev_k().
    Complejidad: O(n log n)
    """
    n = 1 << k

    for i in range(n):
        r = rev_k(i, k)
        if i < r:
            A[i], A[r] = A[r], A[i]


def bit_reversed_increment(r, k):
    """
    Incremento Bit-Reversed.
    Costo amortizado O(1).
    """
    bit = 1 << (k - 1)

    while bit > 0:
        r ^= bit

        if r & bit:
            break

        bit >>= 1

    return r


def bit_reversal_permutation_fast(A, k):
    """
    Permutación Bit-Reversed usando contador Bit-Reversed.
    Complejidad: O(n)
    """
    n = 1 << k

    r = 0

    for i in range(n):
        if i < r:
            A[i], A[r] = A[r], A[i]

        r = bit_reversed_increment(r, k)