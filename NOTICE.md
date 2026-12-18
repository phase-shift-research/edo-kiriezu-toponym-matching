# ED08-N5｜出典・変更内容・利用条件

- 『江戸マップ地名データセット』（ROIS-DS人文学オープンデータ共同利用センター作成）[doi:10.20676/00000445](https://doi.org/10.20676/00000445)。[配布元](https://codh.rois.ac.jp/edo-maps/dataset/) の2025年7月23日版。地名データセットの表示条件は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。表記統一、群の構成、位置推定、再集計、図表化を行った。配布元の承認や共同研究を意味しない。
- [江戸マップ](https://codh.rois.ac.jp/edo-maps/) の図別IIIF注記から文字枠の中心を計算した。原資料の所蔵は国立国会図書館。CSVの利用条件を個別の注記JSONや原図に一律適用しない。入力は[sources.csv](sources.csv)にURLとSHA-256だけを記録し、利用者が提供元から取得する。利用時には各提供元の条件を確認されたい。原図・原データ、実行時に生成する個別対応表は配布対象外。
## 発行と権利表示

発行名義・権利表示　© 2026 phase-shift-research

- 自作コード（inputs.py、evaluate.py、verify.py、reproduce.py）および .gitignore には [MIT License](LICENSE) を適用する。
- NOTE.md、README.md、NOTICE.md の自作文章、outcomes.svg と results/summary.csv の自作部分には [クリエイティブ・コモンズ 表示 4.0 国際](https://creativecommons.org/licenses/by/4.0/) を適用する。表示例「phase-shift-research『江戸切絵図の重複地名をどこまで再発見できるか』ED08-N5（2026）CC BY 4.0」。再利用時にはライセンスへのリンク、入手先へのリンク（提供されている場合）、変更の有無と既存の変更表示を添える。
- 引用、第三者の著作物、元データには各提供元の条件が適用される。sources.csv と expected.sha256 は出典・照合用の事実情報。これらの事実や第三者資料に当団体独自の権利を主張しない。
- 第3稿で出典の参照先、名義、許諾の表示を更新した。第4稿では旧アプリの位置合わせに関する説明を補い、候補の選び方と図の帰属表示を明確にした。第5稿では関連研究・公開記録の照合を補い、旧アプリの説明と群等重みの記述を調整した。分析コードと集計値は同じ。原稿作成、コード整備、照合に生成AIを使用した。別実装の一致は計算の検証であり、人による独立査読は未実施。
