# Provenance record for the sharp guard-point–perimeter constant

Masahito Nakano · [日本語](README_ja.md)

This record preserves two research milestones in the determination of
the supremum of Sibley's guard-point measure divided by the perimeter
measure over all finite positive-area simple polygons. The original
problem was posed in [Nakano, arXiv:2606.05052v2, Section 7](https://arxiv.org/html/2606.05052v2#S7).

GitHub records that the archived Lean bytes were pushed to the original
private repository on **17 October 2026**, and the exact r7 commit was
pushed there on **28 November 2026**. Both pushes predate Zermeño's
1 December UTC release. The October 11 research date is supported by the
retained execution and conversation records. The dates and the steps
for independent checks are in [Research dates and public release dates](PROVENANCE.md).

## Historical evidence

| Date in Japan | Result recorded | Evidence |
| --- | --- | --- |
| 2026-10-11 | Exact identification of the unrestricted supremum with a scalar stationary value in Lean. The checked statements include the universal upper bound and finite polygons approaching the bound. The certified interval rounds to **1.061410 at six decimal places**. | [Frozen Lean archive](evidence/2026-10-11/frozen-lean.zip), [unmodified printed theorem statements](evidence/2026-10-11/windows-final-theorems.txt), [original objective definition](evidence/2026-10-11/source-excerpts/AlphaDefinition.lean), and [exact-equality proof entry point](evidence/2026-10-11/source-excerpts/AlphaWindows/ManuscriptOriginalAlphaFinalEquality.lean). |
| 2026-11-28 | Completion of the r7 research draft at the revision stage. It records the single-integral maximization formula, uniqueness and symmetry of the normalized continuous maximizer, nonattainment by finite polygons, and the 30-decimal-place enclosure. | [Exact r7 TeX bytes](evidence/2026-11-28/Sibley_LNCS_sharp_bound_2027_r7_audit.tex), [dated r7 audit response](evidence/2026-11-28/R7_RESPONSE_ja.md), and [fixed Git object identifiers](evidence/2026-11-28/git-origin.json). |

The frozen October archive in this record is byte-for-byte identical to
the reproducible Linux archive retrieved as an attachment to a private
ChatGPT conversation dated 11 October in Japan. An earlier attachment
discussed the same day carries the same mathematical source manifest.
All 2,227 listed source files in both attachments match their digests.
The original Windows log archive attached to the later
conversation also matches the retained copy byte-for-byte. The exact
equality module has a Windows PASS time of 2026-10-11 07:59:03 UTC.
The included theorem output is the original stdout member of that log
archive. It records only the standard Lean axioms
`propext`, `Classical.choice` and `Quot.sound` for the equality.

The r7 source was recovered from the fixed commit
`d3a4e25fc9239dfbe093f07ae518c1b1222e84db`. A private ChatGPT turn
recorded on 28 November explicitly names the same commit and TeX path.
The included copies match the reported Git blob identities and have
separate SHA-256 digests. The historical TeX contains disclosure and
affiliation fields marked for author review.

The numerical certificate for r7 verifies the scalar enclosure given the
analytic proof in the manuscript. The October Lean check concerns the
October proof and its own certificate. The archived r7 manuscript and
its strict nonattainment proof have a separate review history.

## What can be checked

Run `python verify.py` with Python 3.9 or later to check the record
manifest, the frozen attachment bytes, the 2,227 Lean sources and the five r7 Git
blobs. Run `python verify.py --replay-r7` to reproduce the r7 numerical
interval with the standard Python library. The latter runs the
historical script in a temporary directory. The full Lean replay
instructions are in `README_FIRST.txt` inside the frozen ZIP and
identify the external Lean and mathlib requirements.

The [provenance record](evidence/provenance.json) identifies the
contemporaneous records and what was compared. The original chat
records and the full Windows log archive are retained privately.
The [hosted-history record](evidence/github-hosted-history.json) gives
the selected GitHub activity fields and the five Git blobs that make up
the published Lean ZIP. A reviewer with authorized access to the
original repository can run `python verify.py --review-hosted-history`
using the authenticated GitHub CLI to compare the saved record with
GitHub's live responses.

## Related work and AI disclosure

Baker established the exact directional reduction in
[Section 9 of arXiv:2608.25057v1](https://arxiv.org/html/2608.25057v1#S9).
[Qingsha and collaborators](https://github.com/zqingsha-ovo/nakano-polygon-kernel-perimeter/releases/tag/v0.1.0)
gave improved bounds. [Zermeño's versioned manuscript](https://github.com/Gus1403/math-results/blob/nakano-v1.0.0/results/nakano-perimeter/paper.tex),
dated 1 December 2026, gives a separate exact determination and leaves
finite attainment open. This record documents the history of the
present research project.

[AI use and verification scope](AI_USE.md) explains how generated
proof material and manuscript text relate to the formal verification
and the historical drafts.
