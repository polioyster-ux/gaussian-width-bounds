# Work log

- Read the statement and benchmarks in Physics Commons proposal #11503. Reviewed Supplement S6 of arXiv:2610.02625v1 and the background references listed in the paper. The question concerns independent widths and a fixed mean.
- Derived a criterion for diagonal upper bounds using single-mode and Bell tests. For sufficiency, used a real symmetric test matrix and a complex factorization of the measurement uncertainty matrix.
- The initial coefficient choice could give negative off-diagonal terms for widely separated widths. The floor at minus one in Lemma 2 ensures nonnegative coefficients and preserves the pair inequalities.
- In the first test generator one auxiliary weight list failed the pair hypotheses. Corrected that list before using it for verification. The final choices appear in Appendix B.
- Rechecked the equality conditions, single-mode case and vacuum boundary. Derived a second proof using determinants of real blocks. Added the second proof in Appendix A and documented the checks in Appendix B.
- Built the six-page paper with tectonic Article.tex and inspected rendered pages. Ran python check.py for 240 matrix checks and python recheck.py for 120 additional cases. The exact outputs are in check_output.txt and results.txt.
- OpenAI Codex assisted with the literature search, derivations, review, manuscript and checks. The scripts provide supplementary tests. This log is a summary of the work.

- Updated the paper and README after assignment of PC-91288. Compared the published statement with the model in Section 1 and checked the separate solution claim in issue #12359. The diagonal criterion and fixed-width optimum were already in the first public version. Rebuilt the paper and reran both supplementary scripts.
