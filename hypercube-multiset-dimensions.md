# The growth of multiset resolving dimensions in hypercubes

Preprint, 3 December 2026.

## Abstract

We prove that the vertex multiset dimension and the edge multiset dimension of the $d$-dimensional hypercube both have order $\exp(\Theta(d^{1/3}))$. The same sparse landmark set can resolve all vertices and also resolve all edges. The lower bound counts the distance histograms supported on a central binomial window. For the upper bound, we select many disjoint sets of potential landmarks whose contributions to the difference between two histograms are linearly independent. With sufficiently sparse independent sampling, each set still has enough expected landmarks for binomial anti-concentration.

## 1. Setup and result

Write $Q_d$ for the graph on $\{0,1\}^d$ in which edges join strings differing in one coordinate. The distance from a vertex $u$ to a landmark $s$ is their Hamming distance. The distance from an edge $uv$ to $s$ is $\min\{d(u,s),d(v,s)\}$. Thus an edge can be represented by a binary string with one free coordinate, and its distance to a landmark counts disagreements on the fixed coordinates.

For $S\subseteq V(Q_d)$, the distance histogram of a vertex or edge $x$ has bin $j$ equal to the number of $s\in S$ at distance $j$ from $x$. Let $\operatorname{mdim}(Q_d)$ and $\operatorname{edim}_{\mathrm m}(Q_d)$ denote the smallest cardinality of a landmark set that gives distinct histograms to all vertices and all edges, respectively. A minimum over an empty family is infinite.

**Theorem.** There are positive constants $c,C$ such that for all sufficiently large $d$,

$$
\exp(c d^{1/3})\le
\min\{\operatorname{mdim}(Q_d),\operatorname{edim}_{\mathrm m}(Q_d)\}
\le \max\{\operatorname{mdim}(Q_d),\operatorname{edim}_{\mathrm m}(Q_d)\}
\le \exp(C d^{1/3}).
$$

In the upper bound, a single set of at most $\exp(C d^{1/3})$ landmarks distinguishes every pair of vertices and every pair of edges. The pairs considered in this claim are two vertices or two edges.

Allikvere's paper [1] proves the finite–infinite transition for the edge parameter and asks for its growth rate in §10, Problem 2. It also asks whether sparse random landmarks improve on density $1/2$ in §10, Problem 4. The theorem determines the growth rate up to constants in the exponent and answers the sparse-sampling question affirmatively. It also gives asymptotic information on the vertex parameter asked for in [2, Problem 7]. The bounds leave the leading constants in the logarithms and the exact finite values open.

In an interconnection network with hypercube topology, a landmark report that omits the identities of the reporting landmarks is a distance histogram. The theorem gives the asymptotic number of fixed landmarks needed to identify a single vertex or a single link from exact reports of this kind. For comparison, if reports retain their landmark identities, the origin and the $d$ unit vectors suffice for either task. The difference between the distance to the $i$th unit vector and the distance to the origin is $+1$ or $-1$ at a fixed coordinate, according to its bit, and is $0$ at an edge's free coordinate.

## 2. Lower bound

Let $S$ be any landmark set of size $m\ge 1$. Work with either all vertices or all edges as the objects to be resolved. For a fixed landmark, the distance to a uniformly chosen object has distribution $\operatorname{Bin}(D,1/2)$ with $D=d$ for vertices and $D=d-1$ for edges. In the edge case, condition on the free coordinate to see this.

Set $t=\lceil\sqrt{(d/2)\log(4m)}\rceil$. By Hoeffding's inequality,

$$
\Pr\bigl(\lvert\operatorname{Bin}(D,1/2)-D/2\rvert>t\bigr)
\le 2\exp(-2t^2/D)\le \frac{1}{2m}.
$$

By a union bound over the landmarks, at least half the objects have every landmark distance within $t$ of $D/2$. There are at most $2t+1$ integer bins in this interval, each with count at most $m$. For $d\ge 2$ each object family has size at least $2^d$. A resolving set must therefore satisfy

$$
 (m+1)^{2t+1}\ge 2^{d-1}.
$$

If $L=\log(m+1)$, then $\log(4m)\le 3L$ and $2t+1\le\sqrt{6dL}+3$. Thus $(d-1)\log 2\le (\sqrt{6dL}+3)L=O(\sqrt d\,L^{3/2})$, where the last bound uses $L\ge\log 2$. It follows that $L=\Omega(d^{1/3})$. Since $\log m\ge L-\log 2$, this proves both lower bounds.

## 3. An estimate for selected landmark cells

Choose each cube vertex independently with probability $p$. For two distinct objects $x,y$ of the same type, a landmark with distances $a,b$ to $x,y$ contributes $\mathbf e_a-\mathbf e_b$ to the difference of their histograms. Here $\mathbf e_j$ is the vector with a $1$ in bin $j$ and $0$ in every other bin.

Suppose $T_1,\ldots,T_w$ are disjoint sets of potential landmarks, with constant distance pair $(a_i,b_i)$ throughout $T_i$, $a_i\ne b_i$. Suppose also that the unordered level pairs $\{a_i,b_i\}$ are distinct edges in a forest on the distance levels. Condition on the selection indicators of every landmark outside $\bigcup_i T_i$. The remaining counts $X_i$ of selected landmarks in $T_i$ are independent and distributed as $\operatorname{Bin}(|T_i|,p)$. The vectors $\mathbf e_{a_i}-\mathbf e_{b_i}$ are linearly independent by repeatedly examining a leaf in a nonempty component of the forest. Equality of the two histograms therefore prescribes at most one tuple of values of the $X_i$. This is the conditional forest argument of [1, Lemma 11], applied here to an arbitrary sampling density and to specified disjoint cells.

For $X\sim\operatorname{Bin}(N,p)$, $N\ge 1$ and $0<p<1$, we use

$$
\max_{k\in\mathbb Z}\Pr(X=k)\le \frac{1}{\sqrt{Np(1-p)}}.
$$

Indeed, Fourier inversion bounds any atom by the integral of $|1-p+pe^{it}|^N$ on $[-\pi,\pi]$ with factor $1/(2\pi)$. Since $|1-p+pe^{it}|^2=1-4p(1-p)\sin^2(t/2)$ and $\lvert\sin(t/2)\rvert\ge |t|/\pi$ on this interval, the integrand is at most $\exp(-2Np(1-p)t^2/\pi^2)$. Extending that integral to the real line gives the claimed bound. Consequently, the probability of equality of the two histograms is at most

$$
 \prod_{i=1}^w \bigl(|T_i|p(1-p)\bigr)^{-1/2}.
$$

## 4. Building many large cells

We describe the distance pairs of potential landmarks for three kinds of object pairs. In the coordinates that are fixed for both objects, let $h$ be the number where the two fixed bits differ and let $q$ be the number where they agree. Let $a$ be the number of disagreements with the first object among those $h$ coordinates and $b$ the number of disagreements among the $q$ coordinates. There are $\binom ha\binom qb$ assignments of those shared coordinates.

| Pair | $h+q$ | Distance pair on the cells we use |
| --- | ---: | --- |
| Two distinct vertices | $d$ | $(a+b,\ h-a+b)$ |
| Two distinct edges with the same free coordinate | $d-1$ | $(a+b,\ h-a+b)$ |
| Two edges with different free coordinates | $d-2$ | $(a+b,\ h-a+b+1)$ |

For parallel edges the free coordinate can be assigned either value, so the cell size is at least $\binom ha\binom qb$. In the last row, independently fix the landmark's bit on each of the two nonshared coordinates. On the coordinate fixed by the first edge, make the bit agree with that edge. On the coordinate fixed by the second edge, make the bit disagree with that edge. This gives exactly the stated offset. In the first two rows, $h\ge 1$ because the objects are distinct.

Write $\epsilon=0$ in the first two rows and $\epsilon=1$ in the last. Put $w=\lfloor d^{2/3}\rfloor$. For all sufficiently large $d$, choose $w$ cells as follows.

- If $q\ge h$, fix $a=\lfloor(h-1)/2\rfloor$ when $\epsilon=0$, and $a=\lfloor h/2\rfloor$ when $\epsilon=1$. Vary $b$ over $w$ successive values downwards from $\lfloor q/2\rfloor$. Each level pair has the same positive difference $h-2a+\epsilon$. The lower endpoints are distinct. Edges between integer levels at a fixed positive difference form a disjoint union of paths, one in each residue class modulo the difference.
- If $h>q$, fix $b=\lfloor q/2\rfloor$. Vary $a$ over $w$ successive values downwards from $\lfloor(h-1)/2\rfloor$ when $\epsilon=0$, or from $\lfloor h/2\rfloor$ when $\epsilon=1$. In every pair the first level is strictly below the second, and the sums of the two levels are all $h+2b+\epsilon$. Distinct first levels give distinct second levels, and none of the first levels can equal a second level. The level pairs form a matching.

In each case the varied coordinate-block size is at least $(d-2)/2$, and the varied index is at most $w$ below its central index. The fixed index is central or one below center for an even positive block size, in which case its coefficient is at least half the central coefficient. All selected cells are disjoint because their pairs of counts $(a,b)$ differ.

For an integer $n\ge 1$, write $c_n=\lfloor n/2\rfloor$. If $0\le k\le n/8$, then

$$
\binom n{c_n-k}
=\binom n{c_n}\prod_{i=1}^k\frac{c_n-i+1}{n-c_n+i}
\ge \frac{2^n}{n+1}\exp\bigl(-4k(k+1)/n\bigr).
$$

The central coefficient is at least $2^n/(n+1)$. Each factor in the product is at least $1-4i/n$, and $\log(1-u)\ge-2u$ for $0\le u\le 1/2$. These facts give the inequality. For the varied block, $n\ge(d-2)/2$ and $k\le w$, so the exponential loss is $\exp(-O(d^{1/3}))$, uniformly over all pairs. The fixed block contributes at least $2^n/[2(n+1)]$ with its own block size $n$, including size zero. Using $h+q\ge d-2$, we conclude that there is an absolute constant $B>0$ such that every selected cell has size at least

$$
 2^d\exp(-B d^{1/3})
$$

for all sufficiently large $d$. The constant $B$ absorbs the factors of order $(d+1)^2$ since $\log(d+1)=o(d^{1/3})$.

## 5. Sparse simultaneous resolution

Take $\displaystyle p=2^{-d}\exp((B+20)d^{1/3})$. For sufficiently large $d$ this is below $1/2$. For each selected cell,

$$
 |T_i|p(1-p)\ge \tfrac12\exp(20d^{1/3}).
$$

The collision probability for any fixed pair of like type is at most

$$
 \left(\sqrt{2}\exp(-10d^{1/3})\right)^{\lfloor d^{2/3}\rfloor}
 \le \exp(-4d)
$$

for sufficiently large $d$. The two families combined contain at most $(d+1)^2 4^d$ pairs of objects of like type. By a union bound, the probability of a collision in either family is eventually below $1/2$. Markov's inequality gives $\Pr(|S|>2\mathbb E|S|)\le 1/2$. Hence some outcome resolves both families and has $|S|\le 2\exp((B+20)d^{1/3})$. This proves the upper bound.

## References

1. Jaan Allikvere, *The edge multiset dimension of hypercubes*, arXiv:2608.09983v1, 2026. [Versioned paper](https://arxiv.org/abs/2608.09983v1).
2. Mohammad Farhan, Sandi Klavžar, Dorota Kuziak and Ismael G. Yero, *Multiset resolvability parameters in graphs: A survey with new results and open problems*, arXiv:2607.10311v1, 2026. [Versioned paper](https://arxiv.org/abs/2607.10311v1).
