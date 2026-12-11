# α※の研究来歴

著者表記は Masahito Nakano。[英語版](README.md)

有限単純多角形について、Sibley のガード点尺度と周長尺度の比の上限 \(\alpha_*\) を調べた研究の記録です。問題提起は [arXiv:2606.05052v2 第7節](https://arxiv.org/html/2606.05052v2#S7) にあります。

GitHub の記録では、公開中の Lean ZIP と同じデータが **2026年10月17日** に、r7 の固定コミットが **11月28日** に、元の非公開リポジトリへ Push されています。10月11日の研究日は保存されていた実行記録とチャットから確認しています。日付ごとの証拠と第三者が再照合できる範囲をまとめました。[研究記録の日付と公開日](PROVENANCE_ja.md)

| 記録日（日本時間） | 記録されている到達点 | 照合に使う資料 |
|---|---|---|
| **2026年10月11日** | 全有限単純多角形の上限を Lean で厳密に同定。有限多角形による鋭さも確認。小数点以下6桁の丸めは \(1.061410\)。 | [当時の添付と同一の固定 Lean ZIP](evidence/2026-10-11/frozen-lean.zip)・[定理出力の原本](evidence/2026-10-11/windows-final-theorems.txt)・[目的関数の実定義](evidence/2026-10-11/source-excerpts/AlphaDefinition.lean) |
| **2026年11月28日** | 研究原稿 r7 が成立。積分表示、正規化した連続最大解の一意性・対称性、有限多角形での非達成性、30桁の数値保証を収録。 | [r7 の固定 TeX](evidence/2026-11-28/Sibley_LNCS_sharp_bound_2027_r7_audit.tex)・[日付の入った監査への回答](evidence/2026-11-28/R7_RESPONSE_ja.md)・[固定コミットと blob の記録](evidence/2026-11-28/git-origin.json) |

10月11日に検証結果を扱った非公開チャットから添付を取得し、公開用 ZIP の SHA-256 がその添付と一致することを確認しました。同日先に参照された別の添付も、数学ソースのマニフェストが同一です。そこに記載された2,227ファイルすべてで、双方のアーカイブの実データと SHA-256 が一致しました。最終等式を含む Windows 再コンパイルの記録時刻は **10月11日16:59 JST** です。

11月28日18:52 JST 頃の非公開チャットでは、r7 の固定コミットと TeX のパスが引用されています。この記録と固定コミットの内容を照合しました。原稿に残る所属・連絡先・開示文の仮記載は、当時の版を識別する情報としてそのまま保存しています。

実行日・会話の日時・非公開 Push・一般公開日は、それぞれの記録に基づきます。元リポジトリの閲覧権限がある確認者は、GitHub の応答を直接取得して日時とコミットを再照合できます。[実行・添付の照合記録](evidence/provenance.json) · [GitHub 取得記録](evidence/github-hosted-history.json)

Python 3.9 以降で `python verify.py` を実行すると、配布ファイルの SHA-256、Lean ソース2,227点と抜粋、r7 の Git blob を確認できます。`python verify.py --replay-r7` は r7 の整数区間演算も一時領域で実行します。Lean 全体の再ビルドには、固定 ZIP 内の手順に記載した外部環境が必要です。10月の形式化と r7 の数値検証は別々の経路です。

AI が関与した作業と、検証がカバーする範囲は [AI 利用の記録](AI_USE.md) に記載します。先行する方向別還元と数値下界については [Baker](https://arxiv.org/html/2608.25057v1#S9) と [Qingsha ら](https://github.com/zqingsha-ovo/nakano-polygon-kernel-perimeter/releases/tag/v0.1.0)、同じ定数の別の決定については [Zermeño の12月1日付原稿](https://github.com/Gus1403/math-results/blob/nakano-v1.0.0/results/nakano-perimeter/paper.tex) を参照してください。
