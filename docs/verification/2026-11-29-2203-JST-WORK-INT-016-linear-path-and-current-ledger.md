# WORK-INT-016 — SYS-001 / PWR-002 / HV-001 線形経路の電流・熱統合

2026-11-29 22:03 JST開始。Work、正式Claimなし。**NOT ORDER-READY / ハード採用BLOCKED**。

## 正本・差分・契約

branch `codex/reva-integrated-prototype-review`、live開始HEAD `9f160dee3974efcfdab2a6a2f7ce1dcb051cb02c`。朝のWork保存 `ceb2926880ecac4157bf770bdca0aeb5727bab22` から2commit/2報告: [C-031](2026-11-29-2102-JST-C-REVIEW-031-sys-linear-low-vin.md)、[B17:02 linear path](2026-11-29-1702-JST-chatb-sys001-linear-path-bound.md)。必須6文書を開始SHA固定で取得し、CのWork判断パッケージを先に使用。[Work014](2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md)と新Bだけ原文照合。全A/B・KiCad再調査なし。

問い: 電池補助電流/発熱を誤る基準面混同を排除し、低VIN候補のレビュー範囲を統合できるか。終了条件はメーカー一次表/動作記述の独立確認、仮定反例の再計算、採否/未検証と次の実部品証拠を同期すること。回路/仕様変更や試作安全承認は対象外。

## 重要修正 — USB電力差は電池補助電流でない

C-031を採用し、B低VINの旧0.624Aは**理想電力面の仮定proxy**に限定し、実supplement電流のサイズ決めへ転用しない。Work014で実電池保証としなかった範囲は維持し、今回さらにSYS nodeのKCLを明文化する。

放電を正のsigned battery currentとし、同じSYS nodeで

`Ibat = Isys_load + Iinternal_SYS + dQ_SYS/dt - Iin_path`。

Iin_pathは実際にSYSへ流れる入力経路電流で、USBコネクタ総電流や設定ILIMと同一保証でない。Iinternal_SYSはSYS面で負担する内部電流に限定し、入力側IQは別面に記録する。充電時はIbatが負になる同じ式を用い、別途Ichgを足して二重計上しない。別形式で充電を正に置く場合はIsys_load+Ichg+内部=Iin_pathとし、符号/境界を明記する。

### 独立算術で確認した反例（すべてASSUMED、実測でない）

| ケース | 入力/負荷仮定 | 結果と限界 |
|---|---|---|
| SYS3.0V、直接HV、出力3.28W、ηHV=.75、aux/internalなし | Isys_load=3.28/(.75×3)、Iin_path=.475Aが実供給されたと仮定 | load1.457778A、Ibat=.982778A。旧0.624Aとの違いは基準面/線形経路損失であり、実cell下限予測でない |
| 同条件、5V前段η=.9を追加 | Isys_load=3.28/(.75×.9×3) | load1.619753A、Ibat1.144753A。実最低SYS/効率/状態はUNKNOWN |
| 上段の反例でVIN5V→SYS3Vの線形経路 | 入力FET loss≈(5−3)×.475 | 約.950Wの**仮定損失**。SYS側入力寄与1.425WとUSB側2.375Wを同一視しない。BAT側SYS寄与2.948333W、電池端子側はさらに実drop/保護/接点損失が必要。接合温度/筐体温度の予測でない |
| USB-only、SYS4.5V維持、Iin_path=.5A、充電/auxなし | nominalSYS上限2.25W、ηHV=.75 | HV8.2317mA、前段η=.9なら7.4085mA。定格/動作閾値/推奨modeではない。実500mA供給保証なし |
| 直上でactual充電電流が.25Aの場合 | 残りnominalSYS電流.25A | HV4.1159mA/二段3.7043mA。programmed250mAが実際に流れ続ける保証ではない。DPPM/supplement時に同じ4.5Vを固定しない |

**D-033分析要件:** 電圧面ごとの電流/電力とsignedBAT、実充電電流、過渡cap電流、各FETの損失を分離する。放電BATFETはΔV×I又はI²Rの適切な一方で計算し二重加算しない。充電BATFETは(VSYS−VBAT)×Ichgを基本の境界とし、放電用RONの適用を仮定しない。線形IN lossとBATFET lossとHV/5V loss、charger内部IQを分け、package内合計とPCB/PETG内温度を実条件で検証する。上の.950W例は今回追加の限定算術でCレビュー待ち。

## BQ25185メーカー一次確認と分類

TI SLUSF65B Rev.B August2026 https://www.ti.com/lit/ds/symlink/bq25185.pdf を直接取得し、pp6–7表をローカル描画、§6.3.2–6.3.3/p14以降を本文照合。1544774bytes、SHA256 `c73ed7d63e6532bb05e26df30edd37c6ac2de310c1222a84a77625e15e133684`。

- 500mA設定の450/475/498mAはVIN5Vでの**MIN/TYP/MAX limit threshold**。450mAを最低供給電流としない。SYS4.5VはVBATREG≤4.3Vでのnominal、±2%表はRSYS100Ω/VBAT3.6V/VIN5V条件であり大電流全mode保証へ外挿しない。
- DPPMがchargeを減らし、ゼロまで減らしてもSYS負荷が増えればsupplementへ。supplement電流は非regulate、SYSを4.5V固定しない。**TYPICAL** entry/exit値や保護が安全電流定格を代替しない。
- BATFET115typ/140max mΩはVBAT4.5V/IBAT400mA条件。1A低cell/高温へ保証外挿しない。入力IQ0.75typ/1max mAもno-charge/指定状態。ISET nominal250mAとactualchargeを区別。実net/18k/1.2k/CEの今回再検証なし、回路は変更しない。

## 低VIN比較の更新（C-031限定レビュー）

| 案 | 採否/根拠 | 残る条件 |
|---|---|---|
| LM5155/LM51551 flyback | C-031供給scope確認、比較候補のみ。TI Rev.E Aug2023のBIAS=VCC2.97–16Vと内部regulator3.5–45V、別bias条件1.5V boost supplyを区別 | 実FET低gate電圧/冷起動・実最低SYS/磁性/loop/独立停止/損失熱/少量見積待ち。無条件1.5V flyback cold start保証なし |
| LT8301 | full-target低SYSでは条件付きdeprioritize、低負荷比較候補は保持。1.2Aを普遍最大としてrejectしない | 実3V currentlimit/反射電圧・leakage/連続熱/最小負荷/OVP/供給待ち。小負荷modeを仕様採用したわけではない |
| LT8302 | C-031でも資料取得未成立、未解決 | 連続ペア/電気表/保証境界未確認、正式採用nodeにしない |
| LT3751/DA2033・MAX668結合・LT3757・LT8365 multiplier | 条件付き候補継続。LT3751はVCC/VTRANS両方4.75V条件。通常boost限定不採用保持 | 同じ供給/負荷/電流planeで実磁性/FET/整流/熱/working voltage/stop/startup比較、型番/見積が必要 |

ADI https://www.analog.com/media/en/technical-documentation/data-sheets/lt8301.pdf Rev.Bを直接取得。1379494bytes、SHA256 `ccd1820493fb3148d4641e0eaf03dfce82b4e3126218cc9e98669882c578eb0e`。p3表を描画確認: maximumSW current limitのmin/typ/maxは1.200/1.375/1.550A、defaultVIN5V、grade/温度脚注条件。p7正常重負荷boundary modeはprimary currentがzeroからrampし、secondaryもzeroまでresetする。

従って完全resetの定常BCM/DCM、一定VIN、三角波、Ipk=1.55Aを3Vへ**外挿仮定**、D≤1なら磁化パワーの理想上限 `VIN*Ipk*D/2 ≤2.325W`、η=.75なら出力≤1.74375W。C算術を再現。これは3V currentlimit保証やfault最大peak保証でない。IC自体のIQを含む総入力電力の上限と呼ばず、磁化経路の上限として扱う。startup/short/未resetでは適用しない。**D-034:** ratedswitch・currentlimit min/typ/max・三角波平均・modeを分離し、LT8301の全負荷優先度を条件付きで下げる。普遍的部品不採用はしない。

## 本体成立性・予算・測定待ち

HV200–205V/最大16mA連続は未変更目標、205×.016=3.28WはUSB5V×.5A=2.5Wより大きい。USB-only fulltarget不成立は維持。表示電流削減mode、battery supplement、異なる電源構成は比較案で、ユーザー仕様変更未承認。16mA lamp-only/bus境界も未決。

HV5524/独立OVP/最大停止/無給電放電、実Cmin/Cmax・起動/下流cap/磁気/別給電/残留energyは未適格、D-029完全レビュー待ち。BQ25185/TPS61023最低SYS/5V起動過渡と損失熱、実保護21700/PCM/holder/NTC取付遅れ・断短絡・充電禁止とBAT-only負荷遮断を別証明。実IN-12B/ネオン/decimal/DC寿命/lot未確定、RSrawhash独立C検証未了で旧150µA/95V確定主張は撤回維持。Pico2/RTC/OLED/UIは提案baseline、3V3/backup/逆給電/停止fault界面、PCB EP/copper/via熱抵抗・絶縁/HV抵抗connector working voltage・PETG内cell温度を測定待ち。**MEASUREDゼロ、全体成立/安全未立証**。

初回≤4万円/予備≥1万円/総額≤5万円も未立証。新しい実controller/FET/rectifier/magnetics/protection/cellassembly/PCB/rework込み着地BOM・見積は追加されていない。11/15価格/過去listingは歴史値。12/01方式/電力熱、12/15初回購入判断packageは提案を維持し、2027年1月末より前の判断に必要な実部品・納期・段階BOMを優先。分析修正だけで発注可としない。

## 同期・次課題・ユーザー判断

- D-033 current-plane/signedBAT/branchloss要件採用、D-034 LT8301条件付き優先度更新。LM5155/51とLT8301低負荷は研究上alternative、実部品採用/verified nodeなし。旧資料・不採用枝を保持。
- A #8/#9/#6: 実SYS/inputpath/signedBAT/actualchargeとcap過渡、mode別IN/BATFET/5V/HV損失、実cell/PCM/NTC/PCB/PETG熱・保護/停止エネルギー。programmedchargeと実currentを二重計上しない。
- B #2/#4/#7/#10: controller/FET/rectifier/磁性1組の具体条件・連続熱/working voltage/供給・着地段階BOM。同じ理想効率表の反復やcontroller列挙は不要。
- C: .950W追加反例と明示KCL/損失境界、D-029、RSrawhashを限定確認。B低VIN/Blinearの出典・算術はC-031範囲付き済み、歴史的backlog UNKNOWN。
- 次のユーザー判断: 実候補/金額を揃えてから16mA境界・電圧window・USB表示/netcharge・LV-first範囲。今回承認可能な具体購入package未完成、質問/購入承認要求なし。

共有5文書を書込直前HEAD/blob確認、競合時再統合。日時固有報告と単一expected_sha保存、全変更再読一致、YAML/Mermaid全ID/label/status/依存/DAGを検証。既存#2/#4/#8へ差分追記し重複Issueなし。回路図/PCB/重要仕様変更、購入/発注/HV印加/mainマージ/安全承認、タスク停止/削除/頻度変更なし。保存SHA/検証結果はGit履歴と最終結果。
