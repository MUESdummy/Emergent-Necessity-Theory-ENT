# What carries over to relativistic fields?

[Return to the review](README.md) · [Equilibrium controls](controls.md) · [Reproduction code](verify.py)

**ENT-MI-2026-12-26 · Field theory and vacuum stability**

A finite information measurement is possible in a relativistic field theory. The stronger proposition that the measurement determines whether a cosmological vacuum persists requires an independent physical derivation. The sources examined below do not supply one.

## 1. What was actually simulated?

The [earlier paper, §3.1](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Universal%20coherence%20threshold%20for%20structured%20reality.pdf) reports 18% of 100 sampled scores. It specifies a normal law for the scores directly. Under an independent sampling interpretation with its printed mean 1.6 and variance 0.25, the probability of reaching 1.8 is $u=1-\Phi(0.4)\approx0.34458$. The lower binomial tail $\sum_{j=0}^{18}\binom{100}{j}u^j(1-u)^{100-j}\approx0.00021444$ makes the reported count unusual under those assumptions. This is a retrospective check. The original draws and sampling protocol would be needed to diagnose it.

[K84, §§4.5, 5.4 and 7.4](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Manuscript%20ENT%20_final%20%285%2984.%20.docx) and the [associated Python source, lines 14–20](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/ENT_Py.Code%20for%20Complete%20Simulations.py#L14-L20) use another construction. The latter draws independent quantities

$$
T=|\mathcal N(1,0.3^2)|,\quad D=|\mathcal N(0.5,0.2^2)|,\quad
V=T/\sqrt D,\quad L=\mathbf 1\{V\ge1.8\}.
$$

At seed 42 the script selects 2,642 of 10,000. This reproduces the rounded 26.4% of §7.4. Section 4.5 also mentions a preliminary 20%. That figure has not been reproduced by this run. Since the same test defines $L$, comparison with that label cannot establish physical stability. Neither demonstration computes a vacuum's pairwise mutual information from field degrees of freedom. Consequently, fixing ultraviolet behavior in a proposed information measure would still leave a separate problem of identifying the simulated variable.

### A conditional test of the trace and determinant interpretation

Suppose $T$ and $D$ were the trace and determinant of the same Hermitian matrix $A$. K84 does not provide such a Hessian ensemble. The following tests concern that possible interpretation only.

- In two dimensions $T^2-4D=(\lambda_1-\lambda_2)^2\ge0$. For a positive definite matrix $V\ge2$ by arithmetic–geometric mean. A cutoff of 1.8 would accept every such matrix. In the synthetic sample **8,210 of 10,000** draws, including **852 of the 2,642 selected**, have $T^2<4D$. They cannot be these two-dimensional invariants.
- In three dimensions $\operatorname{diag}(1,3,3)$ and $\operatorname{diag}(-1,-1,9)$ both give $T=7,D=9,V=7/3$. Only the first is positive definite. No classifier using only these two invariants separates them. This is a test of local curvature at a stationary point in an ordinary unconstrained potential. It makes no general assertion that positive definiteness characterizes stability in every spacetime.
- In dimension $d$ a positive rescaling $A\mapsto aA$ multiplies $V$ by $a^{1-d/2}$. An invariant physical interpretation needs a fixed dimension, units and normalization. Calling the inputs trace and determinant does not supply them.

Even a strict local minimum can decay by tunneling. A field theory must specify whether the endpoint is linear mode stability or survival over a stated spacetime volume. [Coleman and De Luccia](https://doi.org/10.1103/PhysRevD.21.3305) address semiclassical false-vacuum decay including gravity. A relation to such a rate would require new work.

## 2. Why the direct continuum substitution fails

There are three different entropy questions.

1. For a **global pure state** described by a rank-one density operator, the global von Neumann entropy is zero. A ratio using this denominator is undefined even if subsystem mutual information is positive.
2. For a **sharp subregion** in standard relativistic continuum theories the local observable algebra is typically type III. The ordinary finite-subsystem density-matrix trace is unavailable intrinsically. A regulator can produce divergent boundary terms. See [Witten, §§6.5 and 7](https://arxiv.org/pdf/1803.04993).
3. For **separated regions**, mutual information can still be finite. Where the normal product of the two marginal states exists, for example under suitable split assumptions, one may consider the relative entropy of the joint state with respect to that product. Finiteness needs justification for the specified theory, state and regions. [Longo and Xu](https://arxiv.org/abs/1712.07283) establish results for free fermions and related conformal theories. This does not give a finite joint entropy denominator.

**Worked example.** Use the vacuum of a free massless Dirac field in 1+1 dimensions, both chiralities, on two equal spatial intervals of length $L>0$ separated by $d>0$. Use natural logs throughout this example. From [Casini and Huerta, Eq. 63 and the text below it](https://arxiv.org/pdf/0903.5284), the endpoint-distance formula gives

$$
S_\epsilon(A)=\tfrac13\ln(L/\epsilon)+O(1),\qquad
I(A:B)=\tfrac13\ln\frac{(L+d)^2}{d(2L+d)}.
$$

At fixed gap, the endpoint divergences cancel from $I$, while $S_\epsilon(A\cup B)=\tfrac23\ln(L/\epsilon)+O(1)$. Consequently the ordered two-region substitution gives

$$
\frac{2I_\epsilon(A:B)}{S_\epsilon(A\cup B)}-1\longrightarrow-1
\quad(\epsilon\downarrow0,\ d>0\text{ fixed}).
$$

The limit discards all variation in the finite mutual information. It does not diagnose disorder in this vacuum. Taking the gap to zero after the continuum limit makes $I$ grow logarithmically. The recorded numerical illustration uses the indicated cutoff formula at $L=d=1$ with the additive constant set to zero. It is not a lattice simulation. This counterexample concerns a specific substitution. A renormalized or relative-entropy denominator would define another instrument, and the subtraction prescription could affect a crossing.

## 3. A finite relativistic realization of the three-bit law

This construction preserves the discrete score by specifying what is measured. It does not identify a detector's Shannon entropy with the entropy of an entire field.

Consider a free real scalar field in a centered quasifree Hadamard state. Choose three real, smooth, compactly supported test functions $f_i$ with mutually spacelike separated supports. Write $Y_i=\phi(f_i)$ with positive finite variances. Spacelike commutativity of the Weyl operators permits a joint law. The quasifree characteristic function gives

$$
\omega\left(\exp(i\sum_i t_iY_i)\right)
=\exp(-t^\top C t/2),\qquad C_{ij}=\operatorname{Re}\omega(Y_iY_j).
$$

See [Tjoa and Gallock-Yoshimura, §II, especially Eq. 14](https://arxiv.org/pdf/2202.12301). Transforming the state, geometry and test functions together preserves the joint predictions under the applicable spacetime symmetries. The detector profiles and separation remain physical inputs.

Record the signs $s_i=\operatorname{sgn}Y_i$. Suppose all three standardized pair correlations equal $\rho\in[0,1)$. Two correlated unit Gaussians can be written as projections of an isotropic planar normal along axes at angle $\arccos\rho$. Opposite signs occupy two wedges of that angle, so their probability is $\arccos(\rho)/\pi$. The sign correlation is therefore $p=2\arcsin(\rho)/\pi$. Global sign inversion kills all odd moments. Expanding the three sign indicators gives

$$
P(s_1,s_2,s_3)=\tfrac18[1+p(s_1s_2+s_2s_3+s_1s_3)].
$$

The two constant strings have mass $(1+3p)/8$ each. The others have mass $(1-p)/8$. This is exactly the three-bit law in the [review](README.md).

One realization of equal positive correlations uses the 3+1 dimensional massless Minkowski vacuum. Translate the same nonnegative, spatially radial spacetime smearing to three simultaneous centers on an equilateral triangle with spacelike separated supports. The spacelike two-point kernel is $1/[4\pi^2(|\Delta\mathbf x|^2-\Delta t^2)]$ in natural units, by [Anastopoulos and Savvidou, Eq. 22](https://arxiv.org/pdf/1403.0884). Symmetry makes all three covariances equal and positivity of the kernel makes them positive. This does not show that every tabulated $p$ is realizable by varying that geometry.

**Limits of this result.** At four sites the fourth sign moment also enters. For instance, abstract Gaussians $Y_i=(Z+Z_i)/\sqrt2$ for independent standard normals have $\rho=1/2$ and $p=1/3$. Conditional on $Z$, sign probabilities are $\Phi(Z)$, uniform on $[0,1]$ as $Z$ varies. The four-sign probability of unanimity is $2\int_0^1 u^4\,du=2/5$, versus $1/3+(2/3)/8=5/12$ for the shared-bit law. Neither the extrapolation to ten sites nor a critical level follows from three signs.

### A field example with bounded growth

Repeat the Minkowski measurement on a spatial cubic lattice with **fixed** spacing sufficiently large for distinct supports to remain spacelike. Increase the box size. This is a large-volume limit with finite resolution. It does not remove the spacing or shrink the supports.

For lattice displacement $n$, the smeared two-point kernel gives $\rho_n=O(|n|^{-2})$. The sign formula and small-correlation expansion of the binary information imply $I_n=O(|n|^{-4})$. Since $\sum_{n\in\mathbb Z^3\setminus\{0\}}|n|^{-4}<\infty$, the ordered sum is $O(N)$. To control the ratio one must also bound the entropy from below.

Choose a local conjugate $P_i=\phi(g_i)$, translated with its cell, with $[Y_i,P_i]=iD_0\mathbf1$ for $D_0\ne0$ and finite variance $V_P$. Such a choice is available for the free field here. For example, take the time derivative of the smearing with nonzero positive-frequency restriction. In the massless mode expansion the absolute commutator is proportional to the integral of $|\widehat f(|k|,k)|^2$ over spatial momenta, positive for this choice. All other cells commute with $P_i$.

For any real coefficients $b_j$, the variance uncertainty relation, obtained by Cauchy–Schwarz on centered observables, gives

$$
\operatorname{Var}\left(Y_i-\sum_{j<i}b_jY_j\right)
\ge\frac{D_0^2}{4V_P}=v>0.
$$

The minimum of the left side is the conditional variance of a jointly Gaussian variable given earlier fields. Its conditional mean $m_i$ has second moment at most $V=\operatorname{Var}(Y_i)$. With probability at least $1/2$, $|m_i|\le\sqrt{2V}$. On that event both sign probabilities are at least $\Phi(-\sqrt{2V/v})>0$, where $\Phi$ is the standard normal cumulative distribution. Conditioning on earlier signs gives at least as much entropy as conditioning on the earlier field values. The chain rule yields

$$
N\ge H_N\ge \frac N2\,h_2\left(\Phi(-\sqrt{2V/v})\right).
$$

Thus $\tau_{\mathrm{MI}}$ remains bounded as the volume grows. This is a concrete exception to an assertion that every large field measurement must show quadratic pair accumulation. The mean information per pair vanishes here. The fixed-positive-mean bound in the main review still holds.

## 4. A separate relativistic consistency check

K84 §§5.4 and 7.5 discuss $\Delta G_{\mu\nu}=-\chi\nabla_\mu\nabla_\nu\tau$. A tensorial expression alone does not specify dynamics. Test the reading in which this is the entire linearized Einstein tensor on flat spacetime, or an independently conserved correction with constant nonzero $\chi$. The [contracted Bianchi identity](https://vo.ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll3.html) requires zero divergence in that setting. Instead,

$$
\partial^\mu\Delta G_{\mu\nu}=-\chi\,\partial_\nu\Box\tau .
$$

For the static one-coordinate Gaussian $\tau=2e^{-u^2/2}$ with $u=(x-5)/1.5$, the third spatial derivative is $2(3u-u^3)e^{-u^2/2}/1.5^3$. It is nonzero at $u=1$. The standalone interpretation therefore fails this test. A component of a larger model need not be separately conserved. Such a model would have to supply the other terms and show conservation of the complete equations. A plotted second derivative alone supplies no detector prediction.

## 5. What would justify a vacuum claim?

Specify a spacetime, field content, action, state, physical observables, units and treatment of gauge constraints. Fix any time slicing or detector worldlines and give their transformation law. Distinguish increasing volume from improving resolution. For a continuum observable show that regulator removal and any counterterms leave an unambiguous result, or state the physical resolution at which the instrument is defined. Derive the relation between the chosen ENT observable and that model without matching a desired threshold.

Then test against independently computed physical outcomes, such as mode growth or a semiclassical decay rate with a fixed horizon. Include matched cases that share the score and differ in outcome. A failure of the mapping, divergence under the required limit, or a qualifying wrong classification counts against the corresponding claim. Any replacement measurement needs a new identity and a new test. The present calculations give no cosmological calibration of 1.8, supersymmetry scale or gravitational detector bound.
