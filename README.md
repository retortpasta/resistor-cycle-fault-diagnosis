# Optimal fault diagnosis in resistive cycles

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed research note.

A cycle is made of positive resistors with known values. One resistor has opened, and a test measures the exact effective resistance between two chosen vertices. How many tests are needed to locate the open resistor?

- **Tests chosen in advance:** exactly the ceiling of half the cycle length, except for specified cases on four or six vertices, which need one more. This holds for arbitrary positive resistor values.
- **Adaptive tests:** exactly the ceiling of the binary logarithm of the cycle length, except for a power-of-two size with a repeated half-period of resistor values. In that case exactly one extra test is necessary.
- Allowing a no-fault outcome costs no extra tests.

[English PDF](paper/main.pdf) · [Proof and LaTeX source](paper/main.tex) · [Exact checker](verify.py). Run **python3 verify.py**. The checker exhausts every possible balanced-chord pattern through size nine. An independent path-resistance calculation and adaptive dynamic program check all 504 cycles of sizes 3–8 with each resistor 1 or 2 ohms.

This applies Definition 1.2 of [Fiedorowicz and Basu](https://arxiv.org/abs/2512.23527) to the cycle family and addresses their adaptive direction on that family. [Harvey, Pătraşcu, Wen, Yekhanin and Chan](https://people.csail.mit.edu/mip/papers/nonadapt/nonadapt.pdf) previously solved optical ring testing with path probes; their optical probe can distinguish equal-resistance arcs, whereas here such a pair gives no location information. The ordinary endpoint bound and ring construction have this precedent. A targeted literature search on December 10, 2026 did not locate the same weighted resistance exceptions; global priority is not claimed. This is an ideal single-open-fault model, not a claim about noisy measurements, multiple faults, or all network classes.

OpenAI Codex assisted in research, proofs, implementation, checking and drafting. Code: [MIT](LICENSE). Manuscript and prose: [CC BY 4.0](LICENSE-docs).
