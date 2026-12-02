"""Check the numerical hypotheses and witnesses for the two table entries."""

from itertools import combinations
from math import comb


def edit_distance(first, second):
    previous = list(range(len(second) + 1))
    for i, symbol in enumerate(first, start=1):
        current = [i]
        for j, other in enumerate(second, start=1):
            current.append(min(
                previous[j] + 1,
                current[j - 1] + 1,
                previous[j - 1] + (symbol != other),
            ))
        previous = current
    return previous[-1]


def check_instance(alphabet_size, maximum_length, minimum_distance):
    pair_count = comb(alphabet_size + 1, 2)
    required = pair_count * minimum_distance
    available = pair_count * maximum_length - minimum_distance
    if required <= available:
        raise ValueError("The counting proof does not certify this instance")

    words = [""] + [str(i) * maximum_length for i in range(alphabet_size)]
    if len(set(words)) != alphabet_size + 1 or max(map(len, words)) != maximum_length:
        raise ValueError("The witness has the wrong size or maximum length")
    distances = [edit_distance(x, y) for x, y in combinations(words, 2)]
    if min(distances) < minimum_distance:
        raise ValueError("The witness fails the required minimum distance")
    print(f"V_{alphabet_size}({maximum_length},{minimum_distance}) = {len(words)}. "
          f"Upper-bound contradiction: {required} > {available}. "
          f"Witness minimum distance: {min(distances)}.")


if __name__ == "__main__":
    check_instance(2, 12, 11)
    check_instance(3, 10, 9)
