# High-distance variable-length Levenshtein codes

Two exact values follow from a coordinate-counting bound for variable-length codes:

| Alphabet size | Maximum length | Minimum distance | Published interval | Exact size |
| --- | --- | --- | --- | --- |
| 2 | 12 | 11 | 3–5 | **3** |
| 3 | 10 | 9 | 4–13 | **4** |

The published intervals appear in Sheridan Houghten's original [binary table](https://www.cosc.brocku.ca/~shoughten/binaryeditvar.html) and [ternary table](https://www.cosc.brocku.ca/~shoughten/ternaryeditvar.html), and in Abraham Yeung's [edit-metric code tables](https://abrahamyeung.com/edit-codes/) dated 16 November 2026. A literature search through 3 December 2026 found these intervals and no earlier exact determination of these two entries. The result concerns the precise finite parameters above. It provides a sharp packing limit when short messages must remain distinguishable despite insertions, deletions or substitutions.

## Theorem

Let $V_q(n,d)$ be the largest cardinality of a set of words over a $q$-symbol alphabet, allowing the empty word, with maximum word length $n$ and pairwise Levenshtein distance at least $d$. Each insertion, deletion or substitution of a single symbol costs one. Let $q\ge2$, $n\ge1$, $1\le d\le n$ and $B=\binom{q+1}{2}$. If

$$ (B+1)d > Bn, $$

then $V_q(n,d)=q+1$. Equivalently, the result applies for integer $d\ge \lfloor Bn/(B+1)\rfloor+1$.

## Proof

For any words $x,y$, their edit distance is at most $\max(|x|,|y|)$. Substitute on the common-length prefix and then append or delete the rest. Thus at most one codeword has length less than $d$.

If a code has at least $q+2$ words, choose $q+1$ of length at least $d$. Pad each on the right to length $n$ with a common extra symbol that is outside the code alphabet. For each pair, the Hamming distance of the padded words counts precisely the cost of the prefix-substitution and tail-edit script above. This Hamming distance is therefore at least the original edit distance, which is at least $d$.

Sum the padded Hamming distances over the $B$ pairs. In each of the first $d$ columns, the $q+1$ entries all belong to the original $q$-symbol alphabet. At least one pair agrees, so this column contributes at most $B-1$. Each remaining column contributes at most $B$. Consequently

$$ Bd\le d(B-1)+(n-d)B=Bn-d. $$

This contradicts $(B+1)d>Bn$. The empty word and the $q$ constant words of length $n$ attain $q+1$. Pairs involving the empty word have distance $n$. For two different constant words, every symbol of the target word must be introduced by an insertion or substitution, so their distance is also $n$.

For $(q,n,d)=(2,12,11)$, the contradiction is $44>36$. For $(3,10,9)$ it is $63>60$.

## Verification

Run `python verify.py` with Python 3. The script checks the two integer inequalities and computes all witness distances using the Levenshtein recurrence. The upper bounds follow from the counting proof above.

## 中文摘要

本文确定两项此前仍以区间列出的变长编辑码最优值。二元码允许长度至多 12、最小距离 11 时，最多有 **3** 个码字。三元码允许长度至多 10、最小距离 9 时，最多有 **4** 个码字。距离按单字符插入、删除或替换的最少次数计，允许空串。取空串及每种字符重复至最大长度的常值串，即达到上界。上界来自逐列统计，具体地说，若有 $q+1$ 个长度至少为 $d$ 的码字，前 $d$ 列各至少有一对字符相同，累计可区分的码字对数便不足以达到所需的最小距离。论文和代码均可独立复核。
