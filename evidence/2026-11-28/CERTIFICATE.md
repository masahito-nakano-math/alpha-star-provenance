# Direct scalar certificate (r5)

Run `python3 numeric_certificate.py` (standard library only; Python 3). It overwrites `results.json`; a second execution produced identical bytes. The assertions check the manuscript's Hessian/gradient bounds, value bounds and the 30-place rounding. The old certificate is kept in `legacy_numeric/` for provenance only. No old result, numerical root solver, floating-point approximation or coordinate change is used by the new certificate. The rational trial center was proposed by a noncertified mpmath calculation and then fixed as decimal input; correctness is independent of that proposal.

## Analytic verification of formulas

Let H = mathcal H, A = mathcal A, b = sqrt((1+r²)/2), w = sqrt(1+r²-v²), B = W(b)=2b-p-r, J = integral from r to b of (v-r)/W². The involution v↔w preserves v dv in absolute value and W. Therefore H = integral v/W over [r,b], H_p = integral v/W². Pairing the two halves of the full H_r formula gives H_r = J-r/(2B), because (1-v/w)/W² = -(1/W)' and W(r)=1-p. Differentiation under the integral is justified on the certified square (r>0, W>0, w>0).

With b'=r/(2b), the derivatives evaluated in the script are

- H_pp = integral 2v/W³;
- H_pr = integral 2(v-r)/W³ - r/(2B²);
- H_rr = integral [-1/W²+2(v-r)(1-r/w)/W³] + (b-r)b'/B² - 1/(2B) + r(2b'-1)/(2B²).

All displayed integrals here run from r to b. The moving lower boundary gives zero in J derivatives because its integrand vanishes there. From A=(1-p²)(1+2pH),

- A_p = -2p+2(1-3p²)H+2p(1-p²)H_p;
- A_r = 2p(1-p²)H_r;
- A_pp = -2-12pH+4(1-3p²)H_p+2p(1-p²)H_pp;
- A_pr = 2(1-3p²)H_r+2p(1-p²)H_pr;
- A_rr = 2p(1-p²)H_rr.

## Interval algorithm

Use integer multiples of 2^-160 as interval endpoints. Multiplication and division take min/max of the four exact corner values rounded outwards. Division excludes zero; square-root bounds use integer square roots with an upward correction. All assertions use integers or exact fractions. For a rectangle of parameters, substitute v=r+(b-r)t; enclose the integrands (including derivative integrands) on each of 128 equal t cells, multiply their sum by (b-r)/128. This is an integral enclosure, not an approximation without a remainder.

For the three high-accuracy integrals at the rational center, use 32 equal cells in t. The interval jet represents normalized derivatives up to order 16. The product recurrence is convolution; reciprocal and square-root recurrences follow from f*(1/f)=1 and sqrt(f)^2=f. Interval evaluation on the whole cell encloses the order-16 normalized derivative at every point in that cell. Integrate the degree-15 midpoint Taylor polynomial: the odd powers cancel, and each even coefficient is multiplied by 2h^(j+1)/(j+1), where h=1/64. The integrated absolute remainder is at most 2h^17/17 times the absolute bound on the order-16 coefficient. Then multiply by b-r.

## Local-to-global proof

On the square centered at c with radius R=10^-12 in the infinity norm, the computed bounds A_pp<=-1.55, |A_pr|<=0.102 and A_rr<=-0.526 imply Hessian <= -I/4 as quadratic forms. On the Euclidean ball contained in the square, Taylor along the line from c gives A(x)<=A(c)+g||x-c||-||x-c||²/8, where g=2.22e-25 bounds the gradient norm at c. Because g<R/8, the boundary values are strictly smaller than A(c). By compactness the ball has an interior maximum. By Lemma 1 of the manuscript it is the unique scalar maximum. Completing the square gives 0<=alpha_*-A(c)<=g²/(2m), m=1/4; the script uses the tighter exact dyadic upper bound on the L1 gradient norm in this correction. The exact intervals in results.json are authoritative; the decimal endpoints are outward rounded.

This method certifies the scalar maximum conditional on Lemma 1, and the original polygonal constant conditional on the analytic reduction. It does not constitute an independent proof review or Lean validation of the manuscript.
