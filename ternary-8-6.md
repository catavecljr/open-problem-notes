# Exact ternary variable-length edit code at maximum length 8

The largest ternary variable-length code of maximum length 8 and minimum unit-cost Levenshtein distance 6 has size **8**. The interval in the published tables is **8–13**. [Sheridan Houghten's table](https://www.cosc.brocku.ca/~shoughten/ternaryeditvar.html) · [Abraham Yeung's table](https://abrahamyeung.com/edit-codes/#ternary-variable-length)

## Explicit code

The empty word together with the following seven words forms a code with minimum distance 6.

```text
12201102
11121220
20111111
20022000
00010222
11000011
02222211
```

## Exhaustive upper bound

Two words of length at most 5 have edit distance at most 5, by substitutions on the shared prefix followed by inserting or deleting the tail. Therefore, a code of size 9 or larger contains eight words of lengths 6 through 8.

Make a graph on the 9,477 ternary words of lengths 6 through 8. Join two vertices if the Wagner–Fischer distance is at least 6. A set of eight such codewords is precisely a clique of size eight. Alphabet permutations and simultaneous reversal are graph automorphisms, since they preserve the cost of edit scripts. Normalize a word by renaming the first new letter to `0`, the next new letter to `1`, and the third to `2`. The smaller of the normal forms of the word and its reversal represents its orbit. Every clique can be transformed to contain a representative, so it suffices to exclude a clique of size seven in the open neighborhood of each representative.

The verifier branches through candidate vertices in reverse greedy-color order. For any prefix of that order, its last color is an upper bound on its clique size, since each color is an independent set. When a vertex is selected, the verifier recurses on its still-available neighbors with the target size reduced by one. When a vertex is rejected, it is removed before the next branch. Each recursive call therefore checks all still-feasible cliques, and pruning uses only valid coloring bounds or counts of available vertices.

Run `python verify_8_6.py` with NumPy and Numba installed. It builds the graph from the words, checks the witness independently with a pure Python edit-distance recurrence, and checks all 840 orbit representatives. The graph contains 8,158,530 edges. With vertices in increasing length and lexicographic order, adjacency rows packed from the least-significant bit, the matrix has SHA-256 `8d4128061f626662684a62b4df0c7d860eb7718343c12aaadef12c0bea7a4713`.

三元变长编辑码在最大长度 8、最小编辑距离 6 时，最优码字数为 **8**。上界通过精确搜索排除相容图中的 8 团，下界由空串和上述七个码字达到。核验脚本从全部候选码字重建图，并逐对核算构造的编辑距离。
