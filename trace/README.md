# Research record for PC-91288

[Submission #13501](https://github.com/OpenRSI-Foundation/physics-commons/issues/13501) · [Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91288) · [Original public disclosure](https://github.com/OpenRSI-Foundation/physics-commons/issues/11503#issuecomment-8152946210)

[session.jsonl](session.jsonl) is a redacted export of contemporaneous Codex events. It contains original research commands, manuscript drafts, corrections, tests and outputs. The messages are in Russian and English. Each line is a JSON object. The sequence number is the line number. Times are UTC, at one-second resolution.

## Reading guide

| Events | UTC, 28 December 2026 unless indicated | What to inspect |
|---|---|---|
| 1–26 | 09:28 onward | Initial request, catalog and issue search |
| 27–52 | 09:42–09:43 | Proposal #11503, literature checks and scope of the result |
| [53–55](session.jsonl#L53-L55) | 09:44–09:45 | Contemporaneous method notes and initial LaTeX proof |
| [61–63](session.jsonl#L61-L63) | 09:45 | Coefficient correction for widely separated widths |
| [64–67](session.jsonl#L64-L67) | 09:46 | Failed pair hypothesis in the test generator, correction and successful checks |
| [89–94](session.jsonl#L89-L94) | 12:43–12:45 | Second exact test, its output and mathematical review |
| [101–115](session.jsonl#L101-L115) | 13:05–13:06 | Revised proof, real-block argument, build and final checks |
| 123–136 | 13:59–14:08 | First repository version and public comment on #11503 |
| 137–170 | 29 December, 08:29–08:38 | Comparison with #12359, permanent identifier, manuscript update and submission |

The session records tool completion times. For actual public posting times use the linked GitHub records. The [first public manuscript](https://github.com/polioyster-ux/gaussian-width-bounds/tree/68cb619c4e289fc32044c298e13a9f1a8e13860e) and the [version filed with #13501](https://github.com/polioyster-ux/gaussian-width-bounds/tree/cf328845c92c4ea625bdd7ac12594214fd6cad79) remain available. Historical drafts and failed tests document development. Use the submitted paper and scripts for the final claims.

## Scope and validation

The [manifest](manifest.json) records the scope and omissions. The original conversation covered multiple research problems. This export is marked incomplete because it is limited to this submission and excludes private material and some outputs. No missing steps have been reconstructed. The source hash identifies the original byte prefix through the submission confirmation, before redaction. Its filename is an alias.

With the [Physics Commons validator](https://openrsi.foundation/openrsi-physics/trace/pc_trace.py) available locally, run the following from the repository root.

    python pc_trace.py check trace

Expected counts are 28 messages, 71 tool calls and 71 results. The validator checks the format and common redactions. It does not evaluate the proof or determine the review grade.
