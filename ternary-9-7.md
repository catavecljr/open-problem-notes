# Exact ternary variable-length edit code at maximum length 9

The largest ternary variable-length code of maximum length 9 and minimum unit-cost Levenshtein distance 7 has size **7**. The published interval is **7–13**. [Sheridan Houghten's table](https://www.cosc.brocku.ca/~shoughten/ternaryeditvar.html) · [Abraham Yeung's table](https://abrahamyeung.com/edit-codes/#ternary-variable-length)

The empty word and the six words below attain 7.

```text
000000001
222222000
201211111
122001122
111110020
011022212
```

## Upper bound

At most one codeword can have length below 7. To exclude size 8, it suffices to exclude any seven words of lengths 7 through 9 at the required pairwise distance.

Seven words all of length 9 are impossible. Edit distance between equal-length words is at most their Hamming distance. Each column of seven ternary words contributes at most 16 to their total pairwise Hamming distance. The maximum occurs when the three multiplicities are 3, 2, 2. Indeed, if two multiplicities differ by at least 2, moving one entry from the larger to the smaller reduces the number of agreeing pairs. Nine columns can contribute at most 144, while twenty-one pairs at distance at least 7 would require 147.

For seven words that include one of length 7 or 8, construct the compatibility graph as in the [length-8 analysis](ternary-8-6.md), now taking all ternary words of lengths 7 through 9 and using distance threshold 7. It suffices to look for a six-clique in the neighborhood of every length-7 or length-8 orbit representative. The search excludes all such six-cliques across the 770 distinct representatives. The calculation can be repeated with `python verify_9_7.py` using NumPy and Numba. The graph has 28,431 vertices, 37,713,852 edges, and packed adjacency SHA-256 `d183c623e935bd770853446ea74a946b1c30edd0065e086ca4245d1ab0628cb4` under the same ordering and packing convention.

三元变长编辑码在最大长度 9、最小编辑距离 7 时最多有 **7** 个码字。对等长码字，上界来自逐列统计。对包含较短码字的情况，核验脚本穷尽其在相容图中的所有对称类型。空串和上述六个码字达到上界。
