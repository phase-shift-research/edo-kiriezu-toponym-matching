# 江戸切絵図の重複地名をどこまで再発見できるか
## 尾張屋版29図における公開座標の共有と局所的な位置合わせ

研究ノート｜ED08-N5・第5稿｜phase-shift-research｜2026年12月18日  
[再現手順](README.md) ・ [集計CSV](results/summary.csv) ・ [資料と権利](NOTICE.md)  
© 2026 phase-shift-research｜自作本文・図表 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### 要旨

異なる切絵図に同じ名前が何度も登場するとき、周囲の地名を目印にすれば、対応する注記を一つに絞れるだろうか。『江戸マップ地名データセット』の既知の対応を地名群ごとに隠し、照合先の図を指定した1,821問を作った。名称だけで候補が一つに絞れた952問では、939問が登録先と一致した。この952問の回答を維持し、保留した869問に局所的な位置合わせを適用した。649問で登録先を再発見し、179問で別の候補を選び、41問は保留した。全問に対する再発見率は51.57%から87.20%に上がった。一方、回答した問に限ると、登録先との一致割合は98.63%から89.21%に下がった。とくに同名候補がない場合には、位置で選んだ380問中141問が登録先から外れた。公開緯度経度には統合先の座標が反映されるため、独立な予測材料として扱うと結果を過大評価しうる。

### Abstract

How much can local geometry recover when a place name is ambiguous across historical maps? We reconstructed 1,821 directed queries from 824 linked groups on 29 Owariya maps of Edo. The destination sheet was given. For each query, all links in its group were excluded from the control points. Of 952 queries with a unique name match, 939 agreed with the catalog. We retained all 952 selections. For the 869 unresolved queries, local alignment recovered a registered match in 649, selected an alternative in 179, and left 41 unresolved. Recovery across all queries rose from 51.57% to 87.20%, while agreement among answered queries fell from 98.63% to 89.21%. When no name matched, 141 of 380 spatial selections fell outside that set. Published coordinates reproduced 1,820 answers, consistent with documented coordinate harmonization. These results describe recovery of catalog links. They do not establish historical identity or performance on unlinked places.

## 1　照合で何を正解とするか

切絵図の図番号1にある「（辻番）」に対し、図番号3には同じ表記の候補が複数ある。どの候補を最初に見るべきか。一方、「常盤橋御門」と「常磐橋御門」のように表記が違えば、そもそも名前が一致しない。二つの状況では位置情報に求める役割が違う。前者では同名候補を絞り、後者では図中の全注記から探すことになる。

CODHは尾張屋版の地名を構造化し、重複する地名の対応を公開している［1–3］。周辺の地理的配置を使う発想にはBudig［4］の古地図と現代集落の照合があり、異なる古地図間の地物照合もSunら［5］が研究している。地名の配置から地図を地理参照するBahgatとRunfola［6］、歪みの大きい古地図の地名を現代の対応地名へ結び付けるPanecki［7］の研究がある。Huら［8］やFizeら［9］は文書中の地名の空間的関係を利用し、Olsonら［10］は辞書の座標と名称変異を手掛かりに歴史地図上の名称を検索した。Losang［11］は地名辞書間の統合と不確実性の扱いを論じている。CODH自身も位置補正と地点ごとの位置修正による統合を説明している［12］。本稿では、公開座標からの復元と、対象群以外の対応を目印にした照合を同じ問いで比較する。同名候補の数ごとに再発見・別候補・保留を集計し、別実装で検算する。

同じ地名データを使う「いま・むかし地図」（[jigsawrin/edo-history-map](https://github.com/jigsawrin/edo-history-map)）について、検索結果を要約した調査メモには、CODHの8,788地点の重ね合わせ、分類検索、GeoJSONの生成、古地図の位置合わせに使う基準点への言及がある。本稿の方式Cでは、調べる地名群を目印から外し、ほかの地名の配置を使って照合先の注記を一つ選ぶ。旧アプリでどのように位置を合わせたか、同じ条件で地名の対応を評価したかは、このメモからは分からない。2026年12月17日の照会では、リポジトリと変更履歴を取得できなかった（HTTP 404）。旧版の実装は未確認であり、本稿はこの評価が初めてだとは主張しない。先行例の確認範囲は論文または公開要旨・資料索引に限られ、同一評価の不存在や他方式に対する性能の優位は判断できない。

## 2　資料と問いの作り方

2025年7月23日版［1］の通常CSV、GeoLOD ID付きCSV、29図のIIIF注記を用いた。各ファイルのURLと版を[ハッシュ一覧](sources.csv)で固定した。図番号は1〜28と30。文字枠の中心は原図上の画素座標で、地物の中心を測量した点ではない。

**集計単位。** 通常CSVの8,788行中870行に統合先IDがある。公表のユニーク地名数は7,918件［1］。本稿では統合先が空なら自分のID、あればそのIDを群の識別子にした。自分を参照する20-358と20-369も各1群として残るため、識別子は7,920種類になる。この2行は単独群で、複数図の照合には入らない。自己参照を含む公表値の数え方を訂正する意図はない。

**1問の定義。** 2図に現れる784群、3図の38群、4図の2群、計824群を対象とした。出発注記1件と、その群が存在する別の図1枚で1問を作る。逆方向も含め計1,821問となる。照合先の同群の注記が複数あれば、そのどれを選んでも再発見とする。たとえば25-130から図5を引く問では5-041と5-428の双方が登録先になる。

**図1　各問で隠す情報と残す情報**

```text
出発注記 ＋ 指定された照合先の図
  │
  ├─ 対象群の対応を全図で目印から外す ── 登録先集合は採点時に参照
  │
  ├─ A  名称が一意に一致すれば回答
  │       └─ 保留した問だけ C で周辺の目印を使う
  │                          ├─ 同名が複数 → 同名候補内で選択
  │                          └─ 同名がゼロ → 全注記から選択
  │
  └─ B  公開座標だけで照合し、答えが残る程度を点検
```

各問で対象群だけを隠す。別の問の正解が目印になることはある。未知の図を一枚丸ごと留保する試験とは条件が異なる。

## 3　三つの方式

**A　名称。** body欄をUnicode NFKCで正規化し、空白を除く。龍澤國會臺廣佛靈龜櫻を順に竜沢国会台広仏霊亀桜に置換する。空でない正規化名が照合先で一意に一致すれば選び、他は保留する。

**B　公開座標。** 空でない緯度・経度の文字列ペアが一致する注記が一つだけなら選ぶ。CODHは重複地名の緯度経度を統合先にそろえたと説明している［1］。そのためBは評価データに残った答えを検出する対照とし、未知の地名を見つける性能順位に含めない。

**C　名称と局所的な位置合わせ。** Aの回答をすべて保持し、保留した問だけに次を適用する。

1. 対象群を除き、両図に各1件だけ現れる群を目印とする。出発注記の中心に近い順で最大6組を取り、等距離ならID対の順とする。3組未満では保留する。
2. 各目印の中心を複素数 x、y で表す。出発側と照合側の平均を X、Y とし、係数 s = Σ[conj(x−X) × (y−Y)] / Σ|x−X|² を求める。出発点 z の推定先は Y + s × (z−X)。これは回転・一様な拡大縮小・平行移動を最小二乗で当てはめる操作である。分母ゼロまたは |s| が10の−12乗未満なら保留する。
3. 同名候補が複数ならその候補の中から、同名候補がなければ照合先の全注記の中から、文字枠の中心が推定位置に最も近い注記を選ぶ。画素距離を小数6桁に丸めて同点なら保留する。絶対距離による足切りはない。

## 4　結果

**表1　全1,821問を分母にした結果**　「別候補」は登録先集合の外を選んだ問、「保留」は候補を提示しなかった問を表す。

|方式|再発見|別候補|保留|再発見率|
|---|---:|---:|---:|---:|
|A 名称|939|13|869|51.57%|
|B 公開座標（対照）|1,820|0|1|99.95%|
|C 名称＋位置|1,588|192|41|87.20%|

Aで回答した952問では、Cも全く同じ候補を選ぶ。登録先と異なる13問も変わらない。Aで保留した869問のうち、Cが新たに回答したのは828問で、649問（78.38%）が登録先と一致し、179問で別候補を選んだ。残る41問は保留した。回答した問だけで見ると、登録先に一致した割合はAで939/952（98.63%）、Cで1,588/1,780（89.21%）だった。全問での再発見率と、提示候補に占める一致の割合は逆方向に動いた。

**表2　Cの結果を名称一致数で分ける**

|照合先の同名数|全問|再発見|別候補|保留|回答中の別候補の割合|
|---|---:|---:|---:|---:|---:|
|1件|952|939|13|0|13/952（1.37%）|
|複数|459|410|38|11|38/448（8.48%）|
|0件|410|239|141|30|141/380（37.11%）|

![同名複数と同名なしの再発見・別候補・保留の内訳](outcomes.svg)

**成功例。** 1-111「（辻番）」から図3へは、1-113、1-112、1-089を起点とする3組の目印で、登録先3-315を選べた。**失敗例。** 1-113「常盤橋御門」から図3へは、「盤」と「磐」が置換対象外だった。全候補から選んだのは3-201「本両替町」で、登録先3-155「常磐橋御門」と食い違った。この問では逆に1-111が目印になる。二つの例は独立の証拠ではない。

## 5　検算と解釈の限界

往復や同じ注記の再利用を含むため、1,821問を独立試行とみなさない。各群の再発見率を824群で等重みに平均するとA 50.44%、B 99.96%、C 87.60%。全方向で登録先を再現した群は順に384、823、676群だった。群等重みでもAとCの順序は変わらないが、図や目印を共有することによる依存は残る。

別実装ではGeoLOD IDから対応集合を組み直し、文字枠中心を2倍した整数と実数の式で位置を再計算した。全問の対象、目印、予測、12行の集計を照合した。両CSVは同じ事業に由来するため、この一致は計算の検算に限られる。

同名かつ同じ街路を指しても、別の区間に文字が置かれる場合がある。たとえば神楽坂の注記は[図12](https://dl.ndl.go.jp/api/iiif/1286670/R0000001/1272,3157,450,390/full/0/default.jpg)と[図15](https://dl.ndl.go.jp/api/iiif/1286672/R0000001/2138,1022,450,390/full/0/default.jpg)で交差路を挟んだ別の位置に寄っている。寺院も、[下谷の成就院の沿革](https://tesshow.jp/taito/temple_eueno_joju.html)を手掛かりに[図13](https://codh.rois.ac.jp/edo-maps/owariya/13/1851/13-295.html.ja)と[図17](https://codh.rois.ac.jp/edo-maps/owariya/17/1853/17-068.html.ja)で同じ寺を指すと考えても、同一の地筆かどうかまでは決まらない。補足例は目的抽出であり、表1・2の正解には加えていない。

同名候補が複数ある459問では、位置合わせで448問に候補を一つ提示し、そのうち410問で登録先と一致した。複数候補のうち最初に確認する1件を選ぶ用途が考えられる。名称一致がない場合の推定には、より多くの別候補が混じる。候補数や目印密度も異なるため、その差を表記ゆれだけに帰すことはできない。照合先に該当なしの問、未統合地名への適合率、確認時間、原図からの文字認識は評価していない。自動統合や作業時間短縮の根拠には使えない。

## 参考資料

1. ROIS-DS人文学オープンデータ共同利用センター作成『[江戸マップ地名データセット](https://codh.rois.ac.jp/edo-maps/dataset/)』、[DOI 10.20676/00000445](https://doi.org/10.20676/00000445)。
2. 北本朝展・鈴木親彦・寺尾承子・堀井美里・堀井洋（2020）「[地理的史料を対象とした歴史地名の構造化と統合に基づく江戸ビッグデータの構築](https://agora.ex.nii.ac.jp/~kitamoto/research/publications/jm20e.html.ja)」じんもんこん2020、171–178頁。
3. 北本朝展「[江戸マップ：江戸切絵図を活用した地名と地理のデータベース](https://current.ndl.go.jp/e2818)」カレントアウェアネス-E、E2818。
4. Benedikt Budig (2017). [Exploring Local Geography for Toponym Matching](https://orbilu.uni.lu/bitstream/10993/31052/1/EOM2017-Proceedings.pdf#page=19).
5. Kai Sun, Yingjie Hu, Jia Song, Yunqiang Zhu. [Aligning geographic entities from historical maps for building knowledge graphs](https://arxiv.org/abs/2012.03069). [掲載論文](https://doi.org/10.1080/13658816.2020.1845702).
6. Bahgat, K. and Runfola, D. (2021). Toponym-assisted map georeferencing: Evaluating the use of toponyms for the digitization of map collections. [参照先](https://doi.org/10.1371/journal.pone.0260039)。
7. Panecki, T. (2023). Mapping Imprecision: How to Geocode Data from Inaccurate Historic Maps. [参照先](https://doi.org/10.3390/ijgi12040149)。
8. Hu, X. et al. (2026). UniTopRank: a scalable and language-independent method for toponym resolution. [参照先](https://doi.org/10.1080/13658816.2026.2645831)。
9. Fize, J., Moncla, L. and Martins, B. (2021). Deep Learning for Toponym Resolution: Geocoding Based on Pairs of Toponyms. [参照先](https://doi.org/10.3390/ijgi10120818)。
10. Olson, R., Kim, J. and Chiang, Y.-Y. SIGSPATIAL: U: An Automatic Approach to Finding Geographic Name Changes on Historical Maps (公開PDFの検索索引1–2頁で確認、出版年未確認). [参照先](https://src.acm.org/binaries/content/assets/src/2024/rhett-olson.pdf#page=1)。
11. Losang, E. (2023). Space, Place, Narratives – Toponym registries and atlases as resources for historical place names research. [参照先](https://doi.org/10.5194/ica-abs-6-146-2023)。
12. 北本朝展（CODH）「デジタル江戸：藩・村・都市・街道・海岸線を対象とした大規模空間データセットの構築」、江戸マップ節（公開資料索引）. [参照先](https://codh.rois.ac.jp/dihuco/dgs/articles/UC-012/)。
