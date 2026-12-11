# Independent review of the historical GitHub records

The original research repository was created as private on 17 October 2026. The repository owner's GitHub Security log recorded `repo.create` with `visibility: private` under its former name, `nihael-ai/alpha-star-research`. The repository ID matches the current `houyaji/alpha-star-research`. On 11 December, searches for `repo.access` under both names returned no entries in that account's Security log. These observations come from an authenticated account. [GitHub Security log event types](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/security-log-events#repo)

| GitHub push time (UTC) | Activity ID | Original commit | Files to check |
| --- | --- | --- | --- |
| 2026-10-17 10:36:05 | `46809358775` | `9e4bf2bb5b424b111186e5114595cef551df94fb` | Five parts of the published Lean ZIP |
| 2026-11-28 08:54:58 | `52222308995` | `d3a4e25fc9239dfbe093f07ae518c1b1222e84db` | Five r7 manuscript and certificate files |

A reviewer who already has access can unpack the [v1.0.1 release attachment](https://github.com/masahito-nakano-math/alpha-star-provenance/releases/download/v1.0.1/alpha-star-provenance-v1.0.1.zip) and run `python verify.py --review-hosted-history` with an authenticated GitHub CLI. The script queries GitHub for both push records and checks the original tree entries against the released file bytes. The reviewer can also direct and observe the same requests in a session with the repository owner, without receiving credentials or repository access. A limited-access bundle of the original commit objects and the necessary directory trees is available to the owner for offline verification of the file-to-commit links.

A review report should identify the release attachment, the commit IDs, the push records observed directly, the date of review, and the access method. The push times establish when the files were present in the private repository. The 11 October research date remains supported by retained private records. The dates of public disclosure are listed separately. [Research chronology](PROVENANCE.md)

## 日本語

元の研究リポジトリは2026年10月17日に非公開で作成されました。所有者の GitHub セキュリティログには、旧名 `nihael-ai/alpha-star-research` で `repo.create` と `visibility: private` が記録されています。リポジトリ ID は現在の `houyaji/alpha-star-research` と一致します。12月11日に新旧の名前で公開範囲の変更（`repo.access`）を検索したところ、このアカウントのセキュリティログに該当する記録は表示されませんでした。[GitHub セキュリティログの項目](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/security-log-events#repo)

閲覧権限のある確認者は、[v1.0.1 の添付 ZIP](https://github.com/masahito-nakano-math/alpha-star-provenance/releases/download/v1.0.1/alpha-star-provenance-v1.0.1.zip) を展開し、GitHub CLI にログインした状態で `python verify.py --review-hosted-history` を実行できます。確認者の指定した手順で、所有者の端末から GitHub に問い合わせる様子に立ち会うこともできます。上の表の二つの Push は、日本時間では **10月17日19時36分05秒** と **11月28日17時54分58秒** です。公開ファイルと元コミットの一致は、元コミットと必要なディレクトリの Git オブジェクトを収めた限定閲覧用資料で、オフラインでも照合できます。

確認者の報告には、使った公開版、対象コミット、GitHub から直接取得した Push 記録、確認日、確認方法を記載します。二つの Push はその時点までにファイルが非公開リポジトリにあったことを裏づけます。10月11日の研究日は当時の非公開記録に基づきます。[研究記録の日付と公開日](PROVENANCE_ja.md)
