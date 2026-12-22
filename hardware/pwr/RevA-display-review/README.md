# PWR Rev.A　配置前レビュー

**次版の充電目標は[電池側1 A](Charge-1A.md)。** このフォルダーの回路図・BOM・計算書は変更前の250 mA案の検証記録。1 A対応には充電系とUSB共通経路の改版が必要。

[回路図 PDF（4ページ）](PWR.pdf) · [KiCad プロジェクト](NIXIDORO_PWR_Design.kicad_pro) · [回路図](NIXIDORO_PWR_Design.kicad_sch) · [BOM](BOM.csv) · [電源計算](NIXIDORO_PWR_Calculations.md) · [端子と実装](Packages.md) · [ERC](ERC.txt)

[PR #12](https://github.com/mitsu32m/PROJECT-NIXIDORO/pull/12) の [43614bc](https://github.com/mitsu32m/PROJECT-NIXIDORO/commit/43614bc4d05ebacd28d3f95d2b1842117f0bc86c) が比較元。対象は PWR のみ。KiCad 10 標準ライブラリを入れ、このフォルダーごと開く。

**判定　配置・配線確定と発注を保留。** [再審査と変更点](Review-B.md) の充電時間、低電圧再始動、入力保護、USB切替、相手基板の条件を先に解消する。今回の案は129部品すべてにフットプリントを割当済み。主な制約を次に示す。PCB作成・配線・発注・通電は今回実施していない。

|配置を決める前に確認するもの|合格条件と変更の判断|
|---|---|
|J3とCTRL|現行CTRLは10極。14極への更新または別の接続方式が必要。11番からの給電がなければインターロックが動作しない。両端のピン番号、キー位置、筐体内高さを確定してから位置を固定する。|
|J4・J1/J2・J5/J6|J4の基板端、筐体開口、プラグ外形を重ねる。XHは垂直挿抜と曲げ代を確保。入らなければ横型への変更と再照合が必要。|
|電池周り|保護付きセルとセンサーを収めた状態でホルダーの機構・電流定格が未確認。端子・保護回路が適合しなければホルダーまたはパックとJ5を再選定する。|
|実装・調達|[端子と実装](Packages.md) の微細マスク、ステンシル厚、ビア処理を実装先と照合。入荷待ちや在庫切れ品の代替でランド・ピン・電気仕様が変わる場合は再審査。|

## 回路図を読む順序

1. 主経路は J4 → U1 → U3 → U4 → J1。保護後USBからU2へ分岐しSYSと電池を扱う。セルからの表示電力はU3のIN2へ入る。
2. U5の電流広告、Q101のUSB不在判定、U110/U111の低電圧判定、U112～114の温度窓を見る。
3. 上段が表示・HV許可、下段が充電許可。1.5 Aでは表示要求で直ちに充電許可を落とす。判定対象はPGや実際の点灯状態でなく **PWR_5V_EN**。
4. 左からCELL、SYS、表示5 VのADC分圧。下段はCTRL信号とバイパス。Q1、Q101～107はG/D/S・ボディダイオード付き。

[U5 データシート表3](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf) のGPIOモード。OUT1＝CC_LOW、OUT2＝CC_OUT2。U3.5のOV1もCC_LOWで直接制御する。USB_PATH_OK・TEMP_OKがH、CTRL給電正常のときの論理は次のとおり。

|OUT1/2|広告|要求Lでの充電|要求Hでの充電|
|---|---|---|---|
|HH / HL|未接続 / Default|禁止|禁止|
|LH|1.5 A|許可|禁止|
|LL|3 A|許可|許可|

U101/U102 → U115～117とU108 → Q1 → U2.4。どちらかの監視がLなら禁止。R18はゲートをGND、R19は/CEをSYSへ戻す。BQのTS判定は別に働く。R5＝18 kΩで500 mA・4.2 V、R6＝1.2 kΩで公称250 mAを維持。R132/133はSTAT1/2の10 kΩプルアップ。5000 mAhセルと6時間タイマーの不整合が残るため充電系は暫定。実際の停止遅延や広告変化中の競合は論理検査外。

## ハーネス仕様案

[JST XH](https://www.digikey.jp/en/resources/datasheets/jst/xh-connector) は2.50 mmピッチ、上挿し、AWG22で3 A、250 V AC/DC。PWR部品面から基板に垂直に挿す。角ランドの1番とハウジングの1番を合わせ、線番を両端で保持する。電線側から見た左右で判断しない。圧着はSXH-001T-P0.6、電力線AWG22、信号およびセンサーはAWG24候補。被覆径・引抜力・束線時温度を確認。3 Aを細線や全極同時に適用しない。

|PWRと相手側|基板ヘッダ / 電線側|1番からの配列|
|---|---|---|
|J1 → HV J1|B4B-XH-A / XHP-4|1 DISP_5V (+)、2 GND、3 HV_EN_TO_HV、4 HV_FAULT_N|
|J2 → CTRL J2|B5B-XH-A / XHP-5|1 SYS_BUS (MCU)、2 SYS_BUS (AMP)、3 DISP_5V、4・5 GND|
|J3 → CTRL J3|B14B-XH-A / XHP-14|1 STAT1、2 STAT2、3 ADC_BAT、4 ADC_SYS、5 ADC_5V、6 PWR_5V_EN、7 HV_EN_REQ、8 HV_FAULT_N、9 GND、10 ADC_SENSE_EN、**11 CTRL_3V3、12 DISPLAY_PG、13 USB_OK、14 USB_ABS**|
|J5 → 保護回路出力とTS|B3B-XH-A / XHP-3|1 CELL_BAT (+)、2 GND (−)、3 CELL_TS。TS用NTCを3–2間に接続。2番への戻りを線上で分岐し、端子の二重圧着を避ける。|
|J6 → 独立NTC|B2B-XH-A / XHP-2|1 CELL_TEMP、2 GND。NTC自体は無極性。J5の信号線と共用しない。|

J1～3は相手基板も同じヘッダを提案し、各ケーブル両端に同極数のXHPを使う。計51端子。[HV側](../../hv/RevA-draft/HV_RevA.net) J1.3の旧名HV_EN_REQには許可後の信号を渡す。[CTRL側](../../ctrl/RevA-draft/CTRL_RevA.net) J2.1/2はPWRで同じSYSに合流。J3.1/2はCHG_STAT1/2に対応する。相手基板は変更していない。

J4は[GCT USB4105-GF-A](https://www.digikey.jp/ja/products/detail/gct/USB4105-GF-A/11198441)を基板上面、開口を外向きにし水平方向に挿抜。[エレコム U2C-CC05NBK2](https://www.elecom.co.jp/products/U2C-CC05NBK2.html)（C–C、0.5 m、3 A）を両向きで確認する。設計使用条件5 V・最大3 A、PD昇圧なし。A1/B1/A12/B12とSH×4はGND、A4/A9/B4/B9はVBUS、A5/B5はCC1/CC2、D±とSBUはNC。A1は部品面・開口を手前にして左側、KiCad標準ランドで座標(−3.2, −3.68) mm。挿入向きごとのCC判定とシェル導通を確認。

## セル、ホルダー、温度

- [Keeppower P2150R](https://www.keeppower.com/product/p2150r-keeppower-21700-5000mah-protected-li-ion-rechargeable-battery-max-15a/) 1本、保護付き、5000 mAh、充電上限4.20 V、充電10～45 °C。メーカー寸法φ21.6 × 74.5±0.2 mm、[国内販売店](https://item.rakuten.co.jp/yutaka-battery/21700_p2170r_5000mah_2/)の全長表示75 mm。実ロット、保護回路の遮断・復帰・温度条件は未確認。15 Aのセル表示を接点の許容電流には使わない。
- ホルダー候補BH1は基板外の絶縁ケース、正極[Keystone 5240](https://www.digikey.jp/en/products/detail/keystone-electronics/5240/2137853)、負極[5241](https://www.digikey.jp/en/products/detail/keystone-electronics/5241/2137854)を組み合わせる案。市販の完成品番は未確定。C形用接点の転用なので正極周囲の絶縁壁、逆挿入防止、保持力、端子ストローク、定格の裏付けを要する。長さ74.3～75.2 mm、直径22 mmを暫定ゲージとし、絶縁被覆を傷めず保持できること。2 Aで往復接点降下50 mV以下（25 mΩ、0.10 W）、温度上昇10 K以下を試作目標とし、過渡電流も確認する。合わなければ保護付き長尺対応品へ変更し、ばねの無理な圧縮を避ける。
- [TE GA10K3435STM010](https://www.digikey.jp/en/products/detail/te-connectivity-measurement-specialties/GA10K3435STM010/9842004) を独立に2本。J5はBQ専用、J6は外部窓専用。各プローブ用に側面の逃げを別に確保し、絶縁、熱結合、引張対策を行う。R121変更後のTE公称R/T補間値は約13.22～40.41 °C。R/T公差・比較器誤差・熱遅れ込みで10～45 °C外の充電を禁止できなければR119～122を再計算。電気的に正常な剥離は開短絡検出では検出できない。

## 実機確認の順序

HVは外し、まず電池エミュレータ・NTC模擬抵抗と電流制限付き低圧電源を使う。セル・ホルダーの適合が取れるまで実電池を使わない。

|条件|確認箇所と合格条件|不合格時|
|---|---|---|
|Default、1.5 A、3 A、反転挿入|U5.7/8、U2.4、J4電流、DISPLAY_ENを同時観測。上表と一致、1.5 Aでは要求両エッジで総電流が広告値を超えない|CC抵抗、/CEと表示投入の遅延、BQ枝を再検討|
|3 A、充電ON、J1遠端0→約1 A|PG成立後の遠端4.75～5.25 V、eFuse再試行なし。起動と定常を別捕捉|ハーネス降下、U1電流制限、U3 SS、Cout・負荷投入時刻|
|電池相当、USB抜去・低下|U3入出力、SYS、Picoリセット、J1.3。表示中断可、タイマー維持、PG前のHV許可なし|OV1/2、BAT_OK、USB_ABS、SYS保持|
|両NTCを個別に開放・短絡、CTRL無給電|J6故障で表示・充電禁止。J5異常時はBQのTS/MR応答と充電停止を確認。入力有効中にTS/MRが長時間LOWとなり、その後入力が失われる場合はFactory ModeによるSYS断も判定する。CTRL断で意図しない起動なし|温度窓、TS/MRの長押し動作、/CE既定、逆給電|

BOMの照会日は閲覧日。数量は当日取得できた販売サイトの検索キャッシュで、現在庫・購入可否は未確認。品番が一致しても梱包違い、別ブランド、代替品の数量は採用しない。部材の現物照合・在庫再確認は発注前に別途必要。
