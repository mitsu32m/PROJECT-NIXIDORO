# WORK-INT-018 — CJ5143の重複整理とFET資料条件
日時: 2026-11-30 22:05 JST。Work統合、暫定作業／正式Claimなし。対象HV-001/PROTO-001/BOM-001、既存#2/#7。

## 契約・今回の差分
正本branch `codex/reva-integrated-prototype-review`。開始HEAD `e1295f5295a359b9c57eb13e02060bc6378e59e4`。朝のWork保存 `62351c2c02c3ab773648e3ab808c5c66e32e1a5e` から3commit、追加はB12:58、B17:02、C21:00の3文書のみ。共有索引・KiCad変更なし。
必須6文書、[最新C判断パッケージ](2026-11-30-2100-JST-C-REVIEW-cj5143-evidence-dedup.md)を先に読み、必要な[B12:58](2026-11-30-1258-JST-chatb-low-gate-fet-screen.md)、[B17:02](2026-11-30-1702-JST-chatb-cj5143-continuous-evidence-gap.md)、既存[Work005](2026-11-24-1003-JST-WORK-INT-005-ovp-timing-and-magnetics-gates.md)と[Work017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md)を限定参照した。
問い: 新資料は実HV一組／初回試作判断を進めるか。終了条件: 既出CJ知見を再計上せず表題を正し、未CレビューFETの条件を独立確認して採用境界と次課題を同期する。全A/B再調査や大型方式探索は行わない。

**結果: CONDITIONAL（表題・資料条件の文書統合）／BLOCKED（部品採用・初回発注Go）。NOT ORDER-READY。** 実測追加なし。購入、PCB発注、HV印加、mainマージ、仕様／回路図／PCB変更、安全承認なし。

## C判断の統合・重複と修正
C21:00はB17:02のメーカー表条件と限定計算のみを確認した。CJ5143の連続定格不明とreset/熱の不足は既存D-022/Work005に記録済みであり、今回新たな方式成立／棄却や進捗とは数えない。C提案を受けHV-CJ5143のYAML/Mermaid双方の表題を **CJ5143 capacitor-charging transformer comparison candidate** に変更し、alternative・依存関係を維持する。「continuous flyback」の旧表題は履歴に保持し、連続使用適格を示すような読みを避ける。

今回[Coilcraftメーカー表](https://www.coilcraft.com/en-us/products/transformers/power-transformers/capacitor-charging/cj5143/)の用途・試験条件を独立再確認した（HTML取得、管理改版／納入ロット未確認）。NCP5080 photoflash向け、25°CでL0公称15µH±10%、1.2A時Lmin13.5µH、一次/二次DCR max1/25Ω。1.2AはL試験点で連続RMS定格ではなく、1000Vrms/1分は連続working voltage保証ではない。連続3.28Wの温度・L(I,T)・絶縁適格はUNKNOWN。ASSUMED一次RMS1Aで最大25°C DCRを用いた1Wはその温度のDC銅損上側計算であり、実損失・下限・高温上限ではない。CとWork005に矛盾なし。既出数値の感度表は作り直さない。

## 新FET候補の独立資料確認（Cレビュー完了ではない）
B12:58のAO3400AはC21:00対象外。Workが[AOS公式製品ページ](https://www.aosmd.com/products/mosfets/low-voltage-mosfets-12v-30v/ao3400a)から[公式PDF](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf)を直接取得し、p2を描画して表行の対応を確認した。PDF **Rev3.1 July2023**、317848bytes、SHA256 `9c60d0b6c1ddc7609a4b788a91181468d8ffe6c3e9ba425c3d8ffc5ba88c5033`。製品ページの掲載日2023-10-23とPDF改版日を区別する。

| 分類・条件 | 独立確認した値 | 採用境界 |
|---|---|---|
| GUARANTEED表max、TJ25°C | RDS(on)48mΩ at VGS2.5V/ID3A、32mΩ at4.5V/5A、26.5mΩ at10V/5.7A | 実際の最小ゲート電圧と電流・温度の保証範囲を別に確認 |
| GUARANTEED表max、TJ125°C | 38mΩ at VGS10V/ID5.7A | 2.5V駆動の125°C保証値ではない。典型温度曲線からhot maxを捏造しない |
| TYPICAL / max | Qg6/7nC at VGS4.5V、VDS15V、ID5.7A | 実回路のゲート損失や遷移波形を保証しない |
| 絶対最大／試験境界 | VDS30V。RθJAの基板条件は1in² FR4/2oz銅、静止空気TA25°C | 低VGSだけで205V側回路に適合しない。反射電圧・リンギング・クランプ・故障を含むVDS余裕と実PCB熱が必要 |
| ASSUMED導通計算 | Bの2A RMS×48mΩは0.192W、3Aは0.432W、再計算一致 | 総損失・hot worst case・実動作点ではない |

LM5155DSSR＋AO3400A＋STTH1R06Uは部分探索セットで、磁性部品、実VGS、クランプ、切替損失、熱、停止が欠ける。**部品採用HOLD／新B12:58と今回追加PDF解釈はC待ち**。AO3400無印の状態／値をAへ転用しない。価格在庫はBのキャッシュ観測であり今回の着地見積ではない。正式候補ツリーノードの追加は行わない。

## 方式比較・全体成立性・予算
| 対象 | 現状・次に必要な根拠 |
|---|---|
| MAX668結合、LT3757 flyback、LM5155/51、LT8365多段 | 比較候補を維持。具体的一組の連続3.28W、起動、FET/整流/巻線波形、クランプ・熱・独立保護が未完成 |
| LT3751/DA2033、LT8301 | 前者はVCC/VTRANS双方4.75V境界、後者はD-034の条件付き全負荷優先度低下と低負荷比較を維持。低負荷仕様への承認なし。旧不採用方式の限定範囲を保持 |
| HV200–205V/最大16mA、HV5524 | 目標のまま。バス/ランプ境界・実同時電流が未確定。独立OVP・220V推奨上限内の動的余裕、停止／放電は未証明 |
| Cmin/Cmax | 実容量の公差・電圧・温度、Cdiff(V)、起動／停止のノード時刻、磁気／下流容量／別給電を含む残留エネルギー、D-029全体レビュー待ち |
| BQ25185/TPS61023/5V | 実SYS KCL／signedBAT／実充電と分岐損失を使用。Work016の0.950W仮定例はC待ち。最低SYS、5V起動、実L/C、熱未確定 |
| 保護21700/NTC | 実セル/PCM/ホルダ/センサ、充電禁止と電池単独温度遮断、MCU停止／センサ故障時の強制経路が不足 |
| IN-12B/ネオン | 実ロットDC電流／始動／寿命、同時点灯／抵抗電力が未検証。RS旧150µA/95V確認済み主張撤回を維持、raw再確認待ち |
| Pico2/RTC/OLED/UI | 提案を維持、3V3負荷・バックアップ・OE/逆給電・電源遷移／実電流未検証 |
| PCB/絶縁/PETG | 銅箔／ビア／実熱経路、セル・IC・磁性部品温度、沿面／空間／ケース隔離が未検証 |
| 実BOM/供給/費用 | 実HV一組・セル組立・保護・PCB/実装/再加工・税込送料と納期の段階別見積なし |

初回≤4万円／予備≥1万円／総額≤5万円は **UNPROVEN**。今回のカタログ確認は予算成立を進めない。明日12/01の設計確認、12/15の初回購入判断パッケージは既存提案を維持。2027年1月末の予算使用期限より前の判断に向け、LV先行／独立HVの具体的範囲と部品・測定・着地費を優先する。納期、予算達成、購入許可を主張しない。

## 同期・次課題・ユーザー判断
- D-022へCの重複整理と表題修正を追記し、ハード状態は変更しない。D-036: AO3400AのPDF条件を部分確認、実採用HOLD／C待ち。D-035整流候補もC待ちのまま。
- handoff/open-issues/decisions、YAML/Mermaidを同期。36ノード／55辺と状態・依存を維持。旧成果・不採用案を保持。全10Issueと#2/#7コメントを確認し、既存課題へ追記、新規Issueなし。
- **A:** #8/#9/#6の実セル・充電禁止／電池単独温度停止、実SYS分岐熱、OVP／停止／Cmin/Cmaxの具体的候補・故障境界を優先。既レビュー式の反復をしない。
- **B:** #2/#7はCJの同じカタログ再探索を止め、新しい連続熱／working-voltage根拠または代替磁性部品と実制御・FETの一組を提示。セル一式と段階別国内少量着地BOMが優先。実VGS保証・hot抵抗・VDS余裕を同時に満たす必要がある。
- **C:** セル／熱・独立停止の実部品根拠を優先し、FET/整流を関連バッチで審査。Work016 KCL/0.950W、D-029、RS raw hashは未完のまま。全backlog解消を主張しない。
- **次のユーザー判断:** 購入・安全承認を求める完成パッケージは未成立。具体的BOM／試験条件／費用が揃った段階で初回試作範囲を判断する。仕様変更が必要なら比較根拠と変更範囲を別途提示する。

## 検証・保存
独立一次資料・PDF p2の行対応・限定算術を確認。書込直前にlive HEADと共有5ファイルの内容／blobを再照合し、期待SHA付き非force更新。保存後は6ファイル全文再取得一致とYAML/Mermaidノード・表題・状態・辺／DAG、変更対象を検証する。保存後SHAは最終報告とコミットが正本。
