Membrane signatures and the printed shuffle equations
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Build note.tex with Tectonic 0.17.0 (tectonic note.tex), or run
pdflatex note.tex twice. The references are inline.

Run python3 verify.py with Python 3.9 or newer and assertions enabled.
The script recovers all 34 one-letter entries from the three-cell
construction, checks 885 unit cases and 292 positive-degree equations
in dimension two, and gives the product and printed sum 19/4 and
integral sum 7/4. At degree five the two bracketings give 21/4 and
57/4 on the 231 membrane.

https://github.com/the-omega-institute/trureturing/blob/da3f5fa65d39f1983219ff42887451435b1002e4/D5/S3/Analytic/MembraneSignatures/AmendolaRiffoSchmitzRefutation.lean
The Lean theorem refute_conjecture_6_10_v1 proves nonrealizability for
the dimension-two table satisfying the printed equations at cutoff four.
The lemma genuineForMembrane covers the integral rule at (1,3).
Sections 1, 3 and 4 give written proofs for arbitrary positive bidegrees,
all cutoffs from four on, and the consequences for the printed algebra
and varieties.
