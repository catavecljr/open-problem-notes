"""Prove the variable-length ternary edit-code optimum V_3(9, 7) = 7."""

from math import comb

from verify_8_6 import check_upper_bound, check_witness


def main():
    witness = ('', '000000001', '222222000', '201211111',
               '122001122', '111110020', '011022212')
    check_witness(witness, 7, 9, 7)

    # Seven length-nine words have at most 16 disagreements per column,
    # attained by an alphabet multiplicity pattern of (3, 2, 2).
    disagreements = comb(7, 2) - (comb(3, 2) + 2 * comb(2, 2))
    if 9 * disagreements >= comb(7, 2) * 7:
        raise ValueError('The fixed-length counting bound is inconclusive')
    print(f'Excluded all-length-nine seven-cliques: {9 * disagreements} < {comb(7, 2) * 7}.')

    check_upper_bound(9, 7, 7, shorter_anchors_only=True)


if __name__ == '__main__':
    main()
