# The photon cost just above one critical cell

[22-page analytical proof](proof.pdf) · [Question and formulation](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) · [Research record](log.md) · [First diagnostics](check_output.txt) · [Finite part checks](finite_output.txt)

**New result, pp. 11–22:** [The finite term selects triangular shape](sharp.md). Every sequence of lattices within o(1) photons of the global minimum converges to triangular modulo rotations, and conversely. The square minus triangular gap tends to 0.005292251258264198… photons. We do not prove exact selection at each positive excess area. This extends the [original bounded-error result](https://github.com/DelicateNorman/pc-90240-critical/tree/7499b9369a666e589da29af514c5392ab52acd0c).

For a single oscillator and an infinite displacement alphabet, let the cell area be π(1+ε). Our proposed partial result for PC-90240 is a sharp logarithmic law with bounded additive error:

* For every fixed shape the least mean photon number is **¼ log(1/ε) + O(1)** as ε decreases to zero. The same holds for optimization over all shapes. A positive excess can be irrational.
* More precisely the lower bound is uniform with the extra penalty π²/(24 times the squared shortest displacement length). The upper error is bounded uniformly on compact families. Thus optimized costs within bounded additive loss of the best shape are equivalent to shapes staying away from degeneration.
* For near-optimal inputs, a smoothed critical section has one unit of net winding at scale √ε and a quantitative number-tail restriction. This statement concerns clusters of zeros, not individual zeros.

Our [earlier solution submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/2490) is about area 2π; the proof here does not assume it.

## Proof guide

[Statement and literature](theorem.md) → [critical geometry](torus.md) → [auxiliary oscillator](lift.md) → [energy estimates](budget.md) → [uniform lower bound](winding.md) → [Gaussian symbol](symbol.md) → [Gram trace and commutator](gram.md) → [upper bound and compactness](probe.md) → [near-optimal structure](structure.md).

## Numerical diagnostics

Part II: [plane extraction](planes.md), [one-dimensional deficit](isometry.md), [shift comparison](shift.md), [exterior lower bound](exterior.md), [exact polar trial](localize.md), [far](away.md) and [near](inside.md) limits, [shape selection](eta.md), [rigidity](rigidity.md), [enclosures](numeric.md).

For Part II, run these additional commands. The first three use python-flint 0.9.0 for ball arithmetic, certifying numerical comparisons for the **limiting** constants only. The last three are diagnostics.

~~~text
python3 -B constants.py
python3 -B halves.py
python3 -B euler.py
python3 -B prefix.py
python3 -B compare.py
python3 -B coherent_test.py
~~~

[Additional timed excerpts](trace/finite-actions.jsonl) · [Matching draft lines](trace/finite-drafts.jsonl).

### Part I

From this directory, Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1, assertions enabled. Setting OPENBLAS_NUM_THREADS=1 is sufficient.

~~~text
python3 -B lift_test.py
python3 -B columns.py
python3 -B torus_test.py
python3 -B fibres.py
~~~

These are floating-point comparisons, **not** an asymptotic verifier. No numerical input is used in the proof. The PDF can be rebuilt by running render.py with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

[Timed tool excerpts](trace/actions.jsonl) and [public draft excerpts](trace/drafts.jsonl) are selected, redacted development records, not a full transcript. Labels are reconstructed. Times are UTC, including returns from later polling calls.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) performed research, analysis, writing and computation. Original text and data CC BY 4.0; original code Apache-2.0.
