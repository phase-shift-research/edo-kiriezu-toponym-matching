# 江戸切絵図の重複地名をどこまで再発見できるか

ED08-N5 第5稿｜phase-shift-research｜2026年12月18日

自作コードは[MIT](LICENSE)、自作の文章・図表は[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三者資料と入力の条件は[出典と利用条件](NOTICE.md)を参照。

[研究ノート・English abstract](NOTE.md) · [集計表](results/summary.csv) · [出典と利用条件](NOTICE.md)

尾張屋版29図で、すでに対応が記録された地名を図上の目印から再発見する課題を扱う。名称だけでは決まらなかった869問に対し、位置合わせで649問の登録先を再現し、179問で別候補を選び、41問を保留した。全問に占める再発見の割合は51.57%から87.20%に上がり、回答した問に限った一致割合は98.63%から89.21%に下がった。

![位置合わせの結果を同名候補の数で分けた図](outcomes.svg)

## 再現方法

CPython 3.13.0、Windows x64で確認。標準ライブラリのみを使う。展開先を作業フォルダとし、以下の python は手元のPython 3の実行名に読み替える。検査にassertを使うため最適化オプションは禁止。

1. [入力一覧](sources.csv)を確認する。初回はCODHからCSV 2件とIIIF注記29件を取得する。原図のダウンロードは不要。

    python -B inputs.py --download

同じ版を保有する場合、代わりに31ファイルを格納したディレクトリを指定できる。ファイル名はsources.csvのpath列の末尾に合わせる。

    python -B inputs.py --from-dir /path/to/data

2. 次を実行する。以降はオフラインで動作する。

    python -B reproduce.py

入力のSHA-256を確認し、evaluate.pyで3方式を再計算、verify.pyでGeoLOD版と異なる計算式を使って検算する。最後に[原版の出力ハッシュ](expected.sha256)と照合する。成功時は末尾に PASS: 1,821 predictions と表示される。入力の版が変わると停止する。異なる版でハッシュだけを書き換えないこと。既存の出力を編集した場合は別フォルダで再現する。

## 出力の読み方

- results/summary.csv は方式別・同名数別の集計。hit は登録先、miss は別候補、hold は保留。全体 all と3層を二重に足さないこと。
- results/queries.csv は実行時に生成する。group は対象群、query は出発注記、body は正規化名、map は照合先図、truth は登録先ID集合、stratum は名称一致数の区分。A・B・Cは選んだIDで空欄は保留。anchors は出発側と照合側の目印ID対。3組未満なら変換前の候補だけが残る。
- [研究ノート](NOTE.md)の表1はall、表2はCの3層。CSVはUTF-8（結果表はBOM付き）。日付への自動変換を避けるためIDは文字列として扱う。

## Release scope

This local candidate contains the note, code, input manifest, a figure, aggregate results and reference checksums. No source maps, annotation payloads or per-query labels are bundled. Run the download command once, then reproduce offline. See [NOTICE.md](NOTICE.md) for attribution and the scope of each license.
