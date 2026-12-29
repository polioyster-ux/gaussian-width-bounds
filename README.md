# Sharp pairwise bounds for joint Gaussian estimation of mode widths

Nataliya Polikarpova  
Faculty of Physics, M.V. Lomonosov Moscow State University  
[ORCID 0009-0001-4898-207X](https://orcid.org/0009-0001-4898-207X)

[Read the paper (PDF)](Article.pdf) · [LaTeX source](Article.tex) · [Work log](log.md) | [Redacted research trajectory](trace/README.md)

**[Physics Commons PC-91288](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91288)** | [Original proposal by Huai-Ming Yu](https://github.com/OpenRSI-Foundation/physics-commons/issues/11503)

Four modes cannot beat the two-mode ceiling. The paper proves the sharp uniform bound $F_{\mathrm{joint}} \le (4-2\sqrt{2}) F_{\mathrm{sep}}$ for every finite number of modes $n \ge 2$ and gives the exact fixed-width supremum over measurements and response vectors. Section 4 covers restrictions on which modes can respond. Appendix A gives the second proof via real blocks. Appendix B documents the exact checks. The references and the disclosure of AI assistance are in the paper.

## Build and verification

Article.tex is self-contained and includes its bibliography. Compile with Tectonic or run pdfLaTeX twice. Tectonic may need to download packages on its first run.

    tectonic Article.tex
    python check.py
    python recheck.py

Use Python 3.10 or later with assertions enabled. Both scripts use only the standard library. The reference outputs are check_output.txt and results.txt, respectively. The checks are supplementary to the analytical proofs.

## Method and sources

A complex Gram factorization of the seed uncertainty relation reduces the bound to one-mode and two-mode tests. The alternative proof uses determinants of real two-dimensional blocks. Both proofs cover mixed seeds.

- [Cenni et al.](https://arxiv.org/abs/2110.02098) and [Navarro et al.](https://arxiv.org/abs/2512.20534) give the Gaussian metrology background.
- [Liu, Wang and Ma, Supplement S6](https://arxiv.org/abs/2610.02625v1) give the sharp Bell ratio and describe the remaining multimode question.
- [Huai-Ming Yu, Physics Commons proposal #11503](https://github.com/OpenRSI-Foundation/physics-commons/issues/11503) states the four-mode problem.

## Submission history

The [initial manuscript](https://github.com/polioyster-ux/gaussian-width-bounds/tree/68cb619c4e289fc32044c298e13a9f1a8e13860e) was [linked on proposal #11503](https://github.com/OpenRSI-Foundation/physics-commons/issues/11503#issuecomment-8152946210) on 28 December 2026 at 14:08 UTC. [The organizers assigned PC-91288](https://github.com/OpenRSI-Foundation/physics-commons/issues/11503#issuecomment-8164380670) at 21:09 UTC.

[Submission #12359](https://github.com/OpenRSI-Foundation/physics-commons/issues/12359), filed at 22:51 UTC that day, also gives the uniform bound. Our Theorem 1 characterizes the admissible diagonal weights, and Corollary 3 determines the exact optimum for each fixed width vector.
