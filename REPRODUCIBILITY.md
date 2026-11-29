# Reproducibility

Run the following from the repository root with Python 3 and Lean 4.30.0 available.

    python3 -IB verification/check.py > actual.txt
    diff -u receipts/exact-replay.txt actual.txt
    (cd formalization && lean -DwarningAsError=true FourPoint.lean) > axioms.txt
    diff -u receipts/lean-axioms.txt axioms.txt
    sha256sum --check --strict SHA256SUMS.txt

The Python check uses rational arithmetic and ordered sample pairs. At four distinct rational values on the fixed line it checks four cubic residuals, which certifies the identities by interpolation. The formalization independently counts monomials. The analytic basin argument appears in the manuscript. Build instructions for the paper and visualization are in [paper](paper/BUILD.md) and [figures](figures/README.md).
