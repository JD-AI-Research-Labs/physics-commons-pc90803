# Work record

24 December 2026, Vienna time. [PC-90803, proposal #5824](https://github.com/OpenRSI-Foundation/physics-commons/issues/5824) asks about order at fixed weak exchange after the thermodynamic limit. It also asks for a proof of disorder at strong exchange. The catalogue calls for expert assessment. No separate submission was found in the issue search at 14:25. The two regimes allow different controlled arguments. The weak-exchange singularity makes the scale of the correlations accessible even without proving an atom at the antiferromagnetic wavevector.

## Development

* We split off the electron shell of width proportional to the exchange. A particle-hole pairing bound using operator coefficients must control a commutator when moving the quantum spins through one another. The extra cost is paid for with a small part of the electron excitation energy and the number of near-shell states.
* The continuum and grid comparisons are recorded in [the nesting log](log-nesting.md). A uniform estimate away from the peak and the block-spin cap remove the excess half unit of local spin mass from the leading energy. Applying the full logarithmic loss just to the innermost quarter unit then controls moments on growing squares.
* The sign argument after a partial particle-hole transformation locates the response at the nesting wavevector. For individual correlators the square of the norm change under a same-sublattice swap is four times the singlet probability. Inserting a third site converts an averaged deficit to a bound at a prescribed displacement.
* In parallel, a weighted expansion about a product of on-site singlets gave the explicit large-exchange interval and uniform response estimates. See [the strong-exchange log](log-strong.md) for the calculation and literature comparison.

## Internal review

During development a test overcounted an external spin in a commutator. It was corrected and the two commutator matrices were checked directly. Review clarified the norm inequality for compressed matrices, the requirement that the intermediate site be distinct and the finite-grid shell correction. A formatting issue in (W4) and the missing combined work record were addressed before the final pass.

The final pass covers (N1)–(N3), (W1)–(W8) and (S1)–(S13), the scope of the statements in the README and the three tests. The continuum estimate uses normalized measure and takes the volume limit first. The discrete maximum need not be at the nesting wavevector. The factor in the leading energy is $(1/2)(1/4)/(8\pi^2)$. The sign proof uses uniqueness and the singlet theorem. The strong-coupling interval includes its lower endpoint, while the asymptotic band result only applies for sufficiently large exchange. These results solve Beyond (b). They do not prove the conjecture at fixed small exchange.

With warnings treated as errors the exact two-site test gave $5/6,-11/18,-10/3$. The four-orbital commutator entry residual was zero, and the normal-order, Fourier and square residuals were below $3\cdot10^{-16}$. The density-of-states test gave 0.012665147955292137 at log scale 40 against 0.012665147955292222. The independent reading and the repeated complete check found no outstanding error. These are internal checks, pending external review.
