# Open problem notes in discrete mathematics

Research release, 3 December 2026. This repository contains complete proofs and reproducible verification where a result depends on a computation.

## Network localization in the hypercube

The logarithm of the minimum number of landmarks needed to resolve all edges of a $d$-dimensional hypercube by unordered distance reports grows as $\Theta(d^{1/3})$. The same order holds for vertex resolution. One sparse set can do both. This determines the order in the exponent in Allikvere's Open Problem 2 and gives the sparse random construction asked for in Problem 4.

[Proof](hypercube-multiset-dimensions.md) · [Original open problems](https://arxiv.org/html/2608.09983v1#S10)

## High-distance variable-length codes

The maximum code size is 3 for binary words of length at most 12 and minimum Levenshtein distance 11. For ternary words, the maximum sizes are 4, 8, and 7 at the respective pairs of maximum length and minimum distance $(10,9)$, $(8,6)$, and $(9,7)$. The first two results follow from a coordinate-counting bound. The remaining results have explicit constructions and independently reproducible exhaustive proofs of optimality.

[Proofs and reproducibility instructions](variable-length-edit-codes.md)

## Binary deletion-correcting codes

A 12-bit code that must recover uniquely after three deletions can contain exactly 12 codewords at most. Table 2 of the 2026 reference gives the interval 12–16. The verifier checks an explicit 12-codeword construction and exhaustively rules out 13 using exact integer arithmetic. It also certifies four further finite cases.

[Proof and codeword list](binary-deletion-codes.md) · [Exact verifier](verify_deletion_optima.py) · [Original table](https://arxiv.org/html/2504.00613v2#S5.T2)

## About this release

These are AI-assisted research notes produced with Codex and independently checked within the session. The public literature searches found the cited open questions and bounds and did not locate earlier proofs of the stated results. The notes are available for external review.

## 中文概览

- **网络定位。** 超立方体的距离报告如果只保留分布，区分全部顶点或全部边需要的最少地标数均为 $\exp(\Theta(d^{1/3}))$ 量级。一组稀疏地标即可同时完成两种识别任务。
- **变长编辑码。** 四项公开基准的最优码字数分别确定为 3、4、8 和 7。码允许空串，单字符的插入、删除和替换等权计费。
- **二元删除纠错码。** 确定了五项有限参数的精确最优值。其中，12 位码字在至多 3 次删除后仍能唯一译码时，最多可用 12 个码字。
