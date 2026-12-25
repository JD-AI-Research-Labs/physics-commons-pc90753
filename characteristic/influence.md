# A critical power for the spread of influences

Use the conventions in [proof.md](proof.md). This argument is independent of the localized exponential estimate. The statement concerns the stationary input model alone. All observations and perturbations involve finite intervals.

Work on sites $1,\ldots,n$ with input at zero and terminal time $t=n/v$. Couple by identical clocks of both signs. The following probabilities refer to changes in the characteristic increment $Z_n$.

* Let $g_i$ be the probability that setting the initial spin at $i$ to plus instead of minus increases $Z_n$ by one, holding the rest fixed.
* For $0\le r\le n$, let $h_\pm(r)$ be the probability that adding one input of that sign at time $r/v$ changes $Z_n$ by one in absolute value.

These are the only possible nonzero changes. A single initial difference stays ordered and is either retained as one differing spin or exits, after which all spins agree. In fact it moves only to the right by autonomy of prefixes and conservation. For an extra input, the difference either passes through immediately or starts as a single discrepancy at the first opposite spin. The increment changes by minus the added sign exactly when the difference exits by the terminal time. These facts follow as well from the two count formulas for $Z_n$.

Write $g(r)=g_{\lceil r\rceil}$ on $(0,n]$. This is nonincreasing. Relative to site $i$ the initial discrepancy has the same environment in law for every $i$, since the incoming stream from $i-1$ is a stationary Poisson pair independent of this site and those to its right. In a common copy of that experiment, survival through the suffix becomes less likely as the suffix shortens. Likewise $h_\pm(r)$ are nonincreasing since the environment seen at the deterministic insertion time is stationary and later insertion leaves less time to exit. Thus the following formula defines the tail of a random variable $D_n\in[0,n]$, allowing a mass at zero,

$$
 \Pr(D_n\ge r)=\tfrac12 g(r)+\tfrac14(h_+(r)+h_-(r)),\qquad 0<r\le n.
$$

Here $g$ is left continuous and $h_\pm$ are continuous by finite rates. Concretely, the first component is the available length $n$ minus the displacement of an initial discrepancy, cut off at zero. The other components measure the latest insertion distance $n-v\tau$ cut off at zero, with $\tau$ the corresponding exit time after insertion.

We derive the mean of this variable and a score identity for proving [the lower bound](spread.md).

Center the initial and terminal counts at $np$ and call them $X,U$. Call the signed input and output totals $Y,V$, both centered since the two rates are equal. Each of the four variables has variance $\chi n$ and

$$
 Z_n=X-V=U-Y.
$$

The first representation gives $\operatorname{Cov}(Z_n,X)=\operatorname{Var}(Z_n)/2$ and the second gives $\operatorname{Cov}(Z_n,-Y)=\operatorname{Var}(Z_n)/2$. For the initial count use the Bernoulli covariance identity. For the input use Poisson integration by parts. With $s/v=\chi/2$ this gives

$$
 \tfrac12\operatorname{Var}(Z_n)=\chi\sum_i g_i
   =\frac{s}{v}\int_0^n(h_+(r)+h_-(r))\,dr .
$$

Thus $2\chi E D_n=\operatorname{Var} Z_n$. Poisson integration by parts here and below just means replacing a sum over points in an expectation by an integral against the rate times the expectation with a point inserted. It follows by conditioning on the Poisson number of points and using the independent uniform locations.

Now simultaneously tilt both the initial spins and the input to parameter $a$ as in the main argument. The likelihood ratio is $\exp\{a(X+Y)-n(F(a)-pa)-tG(a)\}$. The mean of the same centered observable $Z_n$ becomes $n(p_a-p)-t\,2s\sinh(a)$ by stationarity. Differentiating twice at zero is justified by finite exponential moments. Thus, with $S=X+Y$,

$$
 E[Z_n(S^2-E S^2)]=n\chi(1-2p). \tag{II}
$$

Order the independent driving data of this score by distance $r$ from the corner. Write $S_r$ for the partial score up to distance $r$, adding $\xi_i=\eta_i(0)-p$ at each integer $i$ and the signed input up to time $r/v$. Write $\Pi_\pm$ for the two input point measures in these coordinates, each of intensity $s/v$. Expand the square by jumps,

$$
 S^2-E S^2
 =2\int_{(0,n]} S_{r-}\,dS_r
 +(1-2p)\sum_i \xi_i
 +\sum_\pm\int_0^n(d\Pi_\pm-(s/v)\,dr).
$$

This uses $\xi_i^2-\chi=(1-2p)\xi_i$. After multiplication by $Z_n$ and expectation the last two terms in absolute value cost at most $\operatorname{Var}(Z_n)$ by the preceding covariance calculation, taking absolute values separately for the two input signs.

In the first term the factor $S_{r-}$ is unaffected by changing the initial occupation at $r=i$ or by inserting a point at $r$. Consequently its contribution in absolute value is at most

$$
 2\chi\sum_i E[|S_{i-}|\mathbf1_{A_i}]
 +\frac{2s}{v}\sum_\pm\int_0^n E[|S_{r-}|\mathbf1_{A_{\pm,r}}]\,dr ,
$$

where $A_i,A_{\pm,r}$ are the response events with probabilities $g_i,h_\pm(r)$. For the Poisson terms the contributions without insertion cancel between the two signs.
