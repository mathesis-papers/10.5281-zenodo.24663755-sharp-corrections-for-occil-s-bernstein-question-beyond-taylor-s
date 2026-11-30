# Sharp corrections for Occil’s Bernstein question

`note.tex` is the complete LaTeX source, including references. Build with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice.

`python3 verify.py` uses standard-library rational arithmetic. It recovers coefficients by triangular elimination in the monomial basis and checks the inequality for five functions and all integer pairs `1 <= n < m <= 18`, exact sharpness on the constant-curvature examples, the midpoint witness in degrees 2–32, and the quartic example. The degree-four refutations are stated in `branch_refutations` and `result` in the Lean file linked in the note; the other claims have written proofs.

Haobo Ma and Wenlin Zhang. Text licensed under CC BY 4.0.
