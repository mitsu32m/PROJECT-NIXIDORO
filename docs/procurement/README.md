# 調達・会計台帳

更新日: 2026-12-14 (JST)

- [既存調達計画・発注スケジュール](../purchasing.md)
- [予算集計](budget.md)
- [購入品明細 CSV](purchases.csv)
- [注文単位台帳](orders.md)

## 正本と運用
注文単位の金額・支払状況の正本は orders.md、商品単位の正本は purchases.csv。budget.md はこの2つから再集計する。既存の設計BOMは候補/設計情報であり購入記録ではない。購入を理由として設計採用・検証完了に変更しない。

1. 証憑原本は非公開の Google Drive「PROJECT-NIXIDORO/購入明細/注文確認書・領収書・決済明細・その他」に保存し、親フォルダの共有設定も確認する。ファイル名は YYYY-MM-DD_購入先_書類種別.拡張子。同名衝突時は内部管理IDや連番を追加し、原本を上書きしない。
2. 証憑の金額・数量・購入日・販売店・購入状態を確認し、既存の注文と照合する。注文確認書、領収書、決済明細は同じ注文なら既存IDへ追記・修正し、二重計上しない。照合が曖昧なら未確認として保留する。
3. 注文IDは NXD-ORD-YYYYMMDD-NNN、品目管理IDはそのIDに -01 等の明細番号を付ける。これらは内部管理IDであり、販売店の実注文番号を公開しない。
4. 明細・注文・予算を同じコミットで更新し、対象ブランチの最新状態を再取得して整合性を確認する。並行更新があった場合は最新状態に基づき再計算する。
5. 公開GitHubには原本、氏名、住所、電話番号、メールアドレス、販売店注文番号、追跡番号、カード・口座・決済識別情報、非公開Driveリンクを置かない。証憑は安全な管理用ファイル名のみ記録する。
6. カート/見積は planned（明確な発注予定の場合のみ台帳に登録）であり購入済みではない。購買判断や発注操作は別途行う。

## CSV 仕様
UTF-8、1品目1行、日付 YYYY-MM-DD、金額は通貨記号・桁区切りなし。不明は空欄にし、notes に不足項目を記す。0 は確認済みゼロのみ。複数証憑名はセミコロン区切り。

| 列 | 内容 |
|---|---|
| purchase_id, order_id | 内部管理ID、注文ID |
| purchase_date, supplier | 購入日、購入先 |
| item_name, manufacturer, mpn, quantity | 商品名、メーカー、型番、数量 |
| unit_price, item_subtotal, shipping, tax_fees, discount, currency | 決済通貨建て単価、商品代、送料、税・諸費用、値引き、ISO通貨コード。共通費は重複転記しない |
| actual_paid_jpy, estimated_jpy | 品目に帰属する確定円支出、暫定円換算（注文全額を複数行へ転記しない） |
| board, category, purpose | 対象基板、支出カテゴリ、用途 |
| order_status, payment_status | 注文状態、支払状態 |
| expected_arrival, arrival_date, received_quantity | 到着予定、到着実績、受領数量 |
| adoption_status, verification_status | 設計採用、動作検証を独立管理 |
| evidence_filenames, notes | 管理用証憑ファイル名、備考・未確認事項 |

状態の標準値:
- order_status: planned / ordered / shipped / partially_received / received / cancelled / unknown
- payment_status: unpaid / paid / partially_paid / refunded / unknown
- adoption_status: unreviewed / proposed / adopted / rejected
- verification_status: not_tested / partial / passed / failed / unknown

到着確認は受領証拠に基づく。購入・到着と正式採用・動作確認は無関係。設計担当は型番、quantity、received_quantity、状態、notes を確認し、正式採用・検証は設計決定記録と試験証拠で別途更新する。

## 集計規則
- 注文ごとに実支払額（確定）、円換算暫定支払額、未決済見込、発注予定額を区別する。分割払い・返金は実入出金に基づく純額として記録する。返金未確定は支出を減らさない。
- 外貨しか判明しない場合は換算日・レート・根拠を明記し暫定額として扱う。実円決済確定後は暫定額を置き換え、加算しない。未換算額は未確定として列挙する。
- 残予算 = 50,000 - 支払済み（確定＋暫定）。決済待ち控除後残 = 残予算 - 注文済み未決済。発注予定込み残 = 決済待ち控除後残 - 発注予定額。
- 予備費を除いた残開発予算 = 40,000 - 支払済み（確定＋暫定）。発注判断用には未決済控除後・予定額控除後も示す。
- 基板別・カテゴリ別の支出は明細の円支出を合計し、注文合計との差は共通費/未配賦として別記。配賦の根拠がなければ推定で埋めない。各集計軸の合計を注文単位支出に合わせる。
- 期限: 2027-01-31。既存計画の内部発注目標 2027-01-20 は維持。学校の経費適格性と納品/検収条件は未確認。
