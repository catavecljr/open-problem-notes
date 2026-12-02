"""Prove the variable-length ternary edit-code optimum V_3(8, 6) = 8."""

from hashlib import sha256
from itertools import combinations, product

import numpy as np
from numba import njit

from verify_edit_codes import edit_distance


def alphabet_normal_form(word):
    renamed = {}
    return tuple(renamed.setdefault(symbol, len(renamed)) for symbol in word)


@njit(cache=True)
def compatibility_matrix(words, lengths, threshold):
    """Compute compatibility using the Wagner–Fischer recurrence."""
    count = len(words)
    matrix = np.zeros((count, (count + 7) // 8), dtype=np.uint8)
    row = np.empty(words.shape[1] + 1, dtype=np.int32)
    for x in range(count):
        x_length = lengths[x]
        for y in range(x):
            y_length = lengths[y]
            direct_cost = x_length - y_length
            for j in range(y_length):
                direct_cost += words[x, j] != words[y, j]
            if direct_cost < threshold:
                continue

            for j in range(y_length + 1):
                row[j] = j
            for i in range(1, x_length + 1):
                diagonal = row[0]
                row[0] = i
                for j in range(1, y_length + 1):
                    above = row[j]
                    row[j] = min(above + 1, row[j - 1] + 1,
                                 diagonal + (words[x, i - 1] != words[y, j - 1]))
                    diagonal = above

            if row[y_length] >= threshold:
                matrix[x, y // 8] |= 1 << (y % 8)
                matrix[y, x // 8] |= 1 << (x % 8)
    return matrix


def has_clique(adjacency, remaining, size):
    if size <= 1:
        return size == 0 or bool(remaining)
    if remaining.bit_count() < size:
        return False

    # A greedy partition of candidates into independent sets gives a
    # clique upper bound. The first i colors also bound every prefix
    # of the candidate list ending in color i.
    schedule = []
    uncolored = remaining
    color = 0
    while uncolored:
        color += 1
        independent = uncolored
        while independent:
            bit = independent & -independent
            vertex = bit.bit_length() - 1
            schedule.append((bit, vertex, color))
            uncolored ^= bit
            independent &= ~(bit | adjacency[vertex])

    for bit, vertex, bound in reversed(schedule):
        if bound < size:
            return False
        if has_clique(adjacency, remaining & adjacency[vertex], size - 1):
            return True
        remaining ^= bit
    return False


def check_witness(witness, size, length, threshold):
    if len(witness) != size or len(set(witness)) != size or max(map(len, witness)) != length:
        raise ValueError('Invalid witness size or word length')
    if any(set(word) - set('012') for word in witness):
        raise ValueError('Invalid witness alphabet')
    minimum = min(edit_distance(x, y) for x, y in combinations(witness, 2))
    if minimum < threshold:
        raise ValueError('Invalid witness minimum distance')
    print(f'Witness has {len(witness)} codewords and minimum distance {minimum}.')


def check_upper_bound(maximum_length, threshold, forbidden_clique_size, shorter_anchors_only=False):
    words = [word for length in range(threshold, maximum_length + 1)
             for word in product(range(3), repeat=length)]
    representatives = [i for i, word in enumerate(words)
                       if (not shorter_anchors_only or len(word) < maximum_length)
                       and min(alphabet_normal_form(word), alphabet_normal_form(word[::-1])) == word]
    padded = np.zeros((len(words), maximum_length), dtype=np.uint8)
    for i, word in enumerate(words):
        padded[i, :len(word)] = word
    lengths = np.array([len(word) for word in words], dtype=np.int32)
    matrix = compatibility_matrix(padded, lengths, threshold)
    original_adjacency = [int.from_bytes(row, 'little') for row in matrix]
    print(f"{len(words)} long words, {sum(a.bit_count() for a in original_adjacency) // 2} edges")
    print(f"Packed adjacency SHA-256 {sha256(matrix.tobytes()).hexdigest()}")

    # Put high-degree vertices first within each neighborhood to improve
    # the greedy coloring. This is only a permutation of the candidates.
    order = np.argsort(-np.array([a.bit_count() for a in original_adjacency]), kind='stable')
    for i in representatives:
        connected = np.unpackbits(matrix[i], bitorder='little')
        neighbors = order[connected[order] != 0]
        local = np.unpackbits(matrix[neighbors], axis=1, bitorder='little')[:, neighbors]
        packed = np.packbits(local, axis=1, bitorder='little')
        adjacency = [int.from_bytes(row, 'little') for row in packed]
        if has_clique(adjacency, (1 << len(adjacency)) - 1, forbidden_clique_size - 1):
            raise ValueError(f"Found a clique of size {forbidden_clique_size} through anchor {words[i]}")
    print(f"Checked all {len(representatives)} anchors for cliques of size {forbidden_clique_size}.")


def main():
    witness = ('', '12201102', '11121220', '20111111',
               '20022000', '00010222', '11000011', '02222211')
    check_witness(witness, 8, 8, 6)
    check_upper_bound(8, 6, 8)


if __name__ == '__main__':
    main()
