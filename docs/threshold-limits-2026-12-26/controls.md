# When does the unchanged score locate a phase transition?

[Return to the review](README.md) · [Results](results.json) · [Verification](verify.py)

**ENT-MI-2026-12-26 · Mathematical controls**

These are applications of the historical formula to two known models. The equilibrium laws and their critical behavior come from statistical mechanics. The consequences for the ENT score are derived here. Neither example estimates a critical value from observations.

## A transition the score can locate

Consider the zero-field ferromagnetic Curie–Weiss model of $N\ge2$ spins $s_i=\pm1$. Use units in which the interaction strength is one. Set $M=\sum_i s_i$ and

$$
P_\beta(s)=Z_N^{-1}\exp\left(\frac{\beta M^2}{2N}\right),\qquad \beta\ge0.
$$

Keep the spin-flip symmetric finite-volume law before taking the limit. Selecting one phase or applying an external field changes the calculation. Here each spin is fair, the off-diagonal correlation is $r_N$, and

$$
r_N=\frac{\mathbb E_\beta M^2-N}{N(N-1)},\quad
H_N=\frac{\ln Z_N-\beta\mathbb E_\beta M^2/(2N)}{\ln2},\quad
\tau_N+1=\frac{N(N-1)I(r_N)}{H_N},
$$

where $I(r)=1-h_2((1-r)/2)$. The entropy counts all spin configurations within each magnetization class.

**Locate the physical transition independently.** Group states by the number $k$ of positive spins. Each class has multiplicity $\binom Nk$ and $M=2k-N$. The log of the sum differs from the log of its largest term by at most $\ln(N+1)$. Stirling's formula gives the limiting excess pressure

$$
\lim_{N\to\infty}\frac{1}{N}\ln(Z_N/2^N)=
\max_{|m|\le1}\left[\frac{\beta m^2}{2}-D(m)\right].
$$

$$
D(m)=\tfrac12[(1+m)\ln(1+m)+(1-m)\ln(1-m)].
$$

Here $m=M/N$. Since $D'(m)=\operatorname{arctanh} m$, the maximum is zero at $m=0$ for $\beta\le1$. For $\beta>1$ the origin loses maximality and two maximizers $\pm m_\beta$ appear, with $m_\beta=\tanh(\beta m_\beta)>0$ on the positive branch. The pressure is zero after subtracting $\ln 2$ up to 1 and strictly positive above it. It cannot be analytic through 1. This criterion uses no ENT score.

**Finite sizes.** Differentiation gives

$$
r_N'=\frac{\operatorname{Var}(M^2)}{2N^2(N-1)}>0,\qquad
H_N'=-\frac{\beta\operatorname{Var}(M^2)}{4N^2\ln2}\le0.
$$

Thus $\tau_N$ is smooth and strictly increasing for $\beta>0$. It starts at −1 and tends to $N(N-1)-1$ as $\beta\to\infty$. A unique finite crossing exists for every level strictly between these values.

**Large sizes.** The classical correlation asymptotics are given by [Kirsch, Theorem 9](https://arxiv.org/pdf/1909.05612) and the moment statements in [Theorem 7.1 of Sparse reconstruction in spin systems II](https://doi.org/10.1007/s00440-025-01395-4). The following argument explains how the score inherits them.

- For $0\le\beta<1$, write $F_N=\ln(Z_N/2^N)$. For $\beta<b<1$ and a standard normal $G$, Gaussian integration gives $\exp F_N(b)=\mathbb E[\cosh(\sqrt{b/N}G)^N]\le(1-b)^{-1/2}$. Convexity gives $0\le F_N'(\beta)\le F_N(b)/(b-\beta)$. Thus $\mathbb E M^2=O(N)$, $r_N=O(1/N)$ and $H_N/N\to1$, since $N\ge H_N\ge N-\beta\mathbb E M^2/(2N\ln2)$. Therefore $\tau_N\to-1$.
- For $\beta>1$ the binomial weights concentrate near the two maxima. Away from any fixed neighborhood the exponent has a strictly positive gap from its maximum. Hence $r_N\to m_\beta^2>0$. The bound $H_N\le N$ already implies $\tau_N\to+\infty$.
- At $\beta=1$ let $G$ be independent of the spins. In the density of $Y=(M+\sqrt N G)/N^{3/4}$ the Gaussian term in $M^2$ cancels the Gibbs weight. Summing over spins gives density proportional to $\exp[-N g(y/N^{1/4})]$ with $g(u)=u^2/2-\ln\cosh u$. Since $g(u)\sim u^4/12$ near zero, $g(u)\sim u^2/2$ at infinity and $g'(u)>0$ for $u>0$, some $a>0$ satisfies $g(u)\ge a\min(u^4,u^2)$. Dominated convergence applies to both the normalization and second moment. The limiting density is proportional to $\exp(-y^4/12)$. Integrating its second moment gives $A=\sqrt{12}\,\Gamma(3/4)/\Gamma(1/4)$. Since $\mathbb E Y^2=\mathbb E M^2/N^{3/2}+N^{-1/2}$, we have $\sqrt N r_N\to A$ and $H_N/N\to1$.

Using $I(r)\sim r^2/(2\ln2)$ at small $r$ gives the critical value

$$
\lim_{N\to\infty}\tau_N(1)=\frac{6\Gamma(3/4)^2}{\Gamma(1/4)^2\ln2}-1
\approx -0.0111481504.
$$

**What the crossing estimates.** For any fixed finite $c>-1$ and $0<\delta<1$, eventually $\tau_N(1-\delta)<c<\tau_N(1+\delta)$. The unique root $\beta_N(c)$ therefore tends to 1. This statement about the location of a crossing differs from the value of the score at criticality.

| Spins | $\beta_N(0.6)$ | $\beta_N(1.5)$ | $\beta_N(1.8)$ | $\tau_N(1)$ |
|---:|---:|---:|---:|---:|
| 16 | 1.16174 | 1.24506 | 1.26689 | −0.35693 |
| 64 | 1.05816 | 1.09585 | 1.10546 | −0.18636 |
| 256 | 1.02456 | 1.04283 | 1.04742 | −0.09786 |
| 1,024 | 1.01126 | 1.02029 | 1.02254 | −0.05386 |
| 4,096 | 1.00539 | 1.00988 | 1.01100 | −0.03223 |

The score can locate this transition in the specified limit. The model gives no reason to prefer the three displayed levels over other fixed levels above −1. At each fixed size both $r_N$ and $\tau_N$ increase strictly with $\beta$, so they rank equilibrium states in this family identically. There is no demonstrated ranking advantage over pair correlation alone. At low temperature the symmetric ensemble mixes two orientations. A pure phase can behave differently.

## A crossing without a transition, even at infinite size

Now use a one-dimensional zero-field ferromagnetic Ising chain with open ends and dimensionless coupling $K=\beta J\ge0$. The weight is $\exp(K\sum_{i=1}^{N-1}s_i s_{i+1})$. The first spin and the successive products $s_i s_{i+1}$ determine the configuration bijectively. The first spin is fair and the products are independent with mean $r=\tanh K$. Therefore

$$
Z_N=2(2\cosh K)^{N-1},\quad
H_N=1+(N-1)[1-I(r)],\quad
S_N=2\sum_{d=1}^{N-1}(N-d)I(r^d).
$$

The limiting pressure $\ln(2\cosh K)$ is analytic for every finite real $K$. Correlations $r^d$ decay at every finite $K$. For context see [Caltech, one-dimensional Ising model](https://www.its.caltech.edu/~mcc/Ph127/b/Lecture9.pdf).

Expanding the logarithms gives $I(u)=\sum_{k\ge1}u^{2k}/[(2k)(2k-1)\ln2]$. The coefficients are positive and sum to one, so $I(u)\le u^2$ for $|u|\le1$. This bounds the tail by a geometric series. At every finite $K$,

$$
\tau_\infty(K)+1=\frac{2\sum_{d\ge1}I(r^d)}{1-I(r)}.
$$

This expression is continuous and strictly increasing from zero to infinity as $K$ goes from zero towards infinity. Thus $\tau_\infty$ crosses **every** finite $c>-1$ without a finite-temperature ordering transition.

| Neighbor correlation $r$ | $K$ | Limiting score |
|---:|---:|---:|
| 0.6 | 0.69315 | 0.18179 |
| 0.7 | 0.86730 | 1.42601 |
| 0.8 | 1.09861 | 4.93412 |

For these rows the code sums 200 distances. The omitted sum before the factor of two is at most $0.8^{402}/(1-0.8^2)$. Both numerator and denominator grow linearly in $N$ in this chain for fixed $0<K<\infty$. Removing the quadratic growth problem would still leave the inference about transitions unresolved.

**Consequence for ENT.** A threshold needs an independently specified physical or behavioral event, a defined ensemble and a demonstrated relation between the event and score. If a claim equates crossing with a finite-temperature ordering transition for all such spin systems, the chain is a counterexample. Any narrower prediction has to stand on its own original scope.
