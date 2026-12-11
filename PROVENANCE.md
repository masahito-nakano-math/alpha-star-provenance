# Research dates and public release dates

Two original GitHub push records now corroborate the history. The two
pushes were to the original private repository.

| Time (UTC) | What the record supports | Basis |
| --- | --- | --- |
| 2026-10-11 (Japan date) | The retained Lean verification records report an exact equality for the unrestricted supremum and a certified interval. | Private chat and attachments, archived run records, and byte comparison against the published source ZIP. A reader needs access to the original records to examine their dates directly. |
| 2026-10-17 10:36:05 | The bytes of the public Lean source ZIP were already present in the private repository by this time. | GitHub repository activity `46809358775` points to `9e4bf2bb5b424b111186e5114595cef551df94fb`. The five Git blob IDs for the original split files are reproduced by splitting the public ZIP at the recorded boundaries. The same commit also contains the retained Windows log ZIP. |
| 2026-11-28 08:54:58 | The archived r7 manuscript and certificate files were present in the private repository by this time. | GitHub repository activity `52222308995` points to `d3a4e25fc9239dfbe093f07ae518c1b1222e84db`. The published files match that commit's blobs. The same push was also retrieved from the GitHub Events API. |
| 2026-12-01 15:40:19 | Zermeño publicly released the unrestricted exact determination. | GitHub's release timestamp. This is the earliest such public result identified in the sources reviewed. [Zermeño release](https://github.com/Gus1403/math-results/releases/tag/nakano-v1.0.0) |
| 2026-12-10 15:32:15 (11 December JST) | Nakano's research archive became public. The preprint has a publication date of 11 December in Japan. | GitHub's release timestamp and release-asset digest. [Research archive v1.0.0](https://github.com/masahito-nakano-math/alpha-star-provenance/releases/tag/v1.0.0) · [Zenodo preprint](https://doi.org/10.5281/zenodo.25061482) |

The October and November timestamps in the push rows are from
GitHub's repository activity API. The October push establishes a
server-recorded latest date by which the archive was present. The
11 October date is supported by the retained execution and conversation
records. Publicly accessible evidence independently binding the
archive's bytes to 11 October is still missing.

## How to check the evidence

Run `python verify.py --replay-r7` to check the released file bytes,
including the five Git blobs reconstructed from the Lean ZIP, and
reproduce the r7 numerical certificate. See the
[original provenance metadata](evidence/provenance.json) for the
attachment hashes and times.

A reviewer with authorized read access to the original repository can
run `python verify.py --review-hosted-history` with an authenticated
GitHub CLI. It checks GitHub's live activity records, the two commit
trees and the relevant blob IDs against the
[saved fields](evidence/github-hosted-history.json). The public file is
a transcription of selected fields from private API responses. Access
to the original private API responses is needed to check the historic
push dates at the source. See
[GitHub's repository activity API](https://docs.github.com/en/rest/repos/repos#list-repository-activities).

See the [independent review procedure](INDEPENDENT_REVIEW.md) for
the repository creation record and the checks a reviewer can witness
without receiving repository access.
