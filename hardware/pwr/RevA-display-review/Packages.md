# シンボル、端子番号、実装開口の照合

[回路図](PWR.pdf) · [全129部品の番号照合](pad-map.csv) · [旧ピンと新ピンの全接続](pin-net.csv) · [BOM](BOM.csv)

## ライブラリの採否

KiCad 10.0.4標準のDevice、Connector、Connector_Generic、74xGxx、Power_Protection、Transistor_FET、Interface_USBを使用した。ローカル定義は [Nixi.kicad_sym](Nixi.kicad_sym) と [Nixi.pretty](Nixi.pretty) に格納し、両ライブラリ表はKIPRJMOD相対。

- Q1、Q101/102/104/106は標準2N7002の継承元Q_NMOS_GSD、Q103/105/107はQ_PMOS_GSDに実型番を表示。[2N7002](https://assets.nexperia.com/documents/data-sheet/2N7002.pdf)、[BSS84AK](https://assets.nexperia.com/documents/data-sheet/BSS84AK.pdf) ともSOT-23、1=G、2=S、3=D。N形のボディダイオードはS→D、P形はD→S。P形の2番は各レール、3番は分圧入力。D101は[TPD2E2U06のDCK](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf)で1/2=IO、3=GND。D102は双方向TVS。
- U5は標準TUSB320の12端子を[LAI端子表](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf)と照合。1/2 CC1/2、3 PORT=L、4 VBUS_DET、5 ADDR=NC、6 OUT3=NC、7/8 OUT1/2、9 ID=NC、10 GND、11 EN_N=L、12 VDD。回路図の左右反転は図示上だけ。ランドはRWB0012Aの専用形状。
- U1～4、U110～113は標準で該当品を確認できず、[TI CAD](https://www.ti.com/design-development/cad-tools.html) および各製品の設計資料を調査。適合を確認できるメーカー製KiCadシンボルは取得できなかった。旧図の外部ライブラリには合成番号・重複番号が含まれるため、下表のTI端子表から再作成。データシートの機能名を使い、負論理はnで表した。[TLV3012B DBV](https://www.ti.com/lit/ds/symlink/tlv3012b.pdf) は1 OUT、2 V−、3 IN+、4 IN−、5 REF、6 V+。U110/111は4–5接続、U112/113は5 NC。
- [U1 DSG](https://www.ti.com/lit/ds/symlink/tps2595.pdf) は1 dVdt、2 /EN/OVLO、3/4 IN、5 OUT、6 /FLT、7 ILM、8 GND、9 EP。旧9・9_1・9_2はGNDのEP9へ統合。[U2 DLH](https://www.ti.com/lit/ds/symlink/bq25185.pdf) は1 SYS、2 BAT、3 STAT2、4 /CE、5 GND、6 TS/MR、7 ILIM/VSET、8 ISET、9 STAT1、10 IN、11 EP=GNDを維持。

## 電力端子の対応

[U3 TPS2121](https://www.ti.com/lit/ds/symlink/tps2121.pdf) のPin FunctionsはRUX列を使用。底面図からの左右反転を避け、配置はTIのExample Board Layoutに合わせた。[U4 TPS63070](https://www.ti.com/lit/ds/symlink/tps63070.pdf) はRNM列を使用。新シンボル番号はメーカー番号、ランド番号と同じ。

|Ref|旧図|新番号と機能|接続|
|---|---|---|---|
|U3|1, 1_1 / 8, 8_1|1 OUT / 8 OUT|両方DISP_VIN。各重複だけを解消|
|U3|2, 2_1 / 7, 7_1|2 IN2 / 7 IN1|CELL_BAT / USB_VBUS_PROTECTED|
|U3|3 / 4 / 5 / 6|3 CP2 / 4 OV2 / 5 OV1 / 6 PR1|GND / BAT_PATH_DISABLE / CC_LOW / U3_PR1|
|U3|9 / 10 / 11 / 12|9 ST / 10 ILIM / 11 SS / 12 GND|MUX_ST / U3_ILIM / U3_SS / GND|
|U4|1 / 2 / 3 / 4|1 PS/SYNC / 2 PG / 3 VAUX / 4 GND|GND / DISPLAY_PG / U4_VAUX / GND|
|U4|5 / 6|5 FB / 6 FB2|U4_FB / NC|
|U4|7_8|7 VOUT、8 VOUT|各々DISP_5V。共通金属の両脚を明示|
|U4|9 / 10 / 11|9 L2 / 10 PGND / 11 L1|L1.1 / GND / L1.2|
|U4|12_13|12 VIN、13 VIN|各々DISP_VIN。共通金属の両脚を明示|
|U4|14 / 15|14 EN / 15 VSEL|DISPLAY_EN / GND|

## ランドとステンシル

寸法はmm、部品面から見た中心原点、右が+x、下が+y。左の丸印が1番。下記は回路図に割り当てたフットプリントの検査。実装データのDRC、製造先のマスク位置公差、実際の印刷量は未確認。NSMDは銅よりマスク開口を片側0.04拡大、SMD指定部は0.05縮小。

|TI図面|1番中心|ランド、露出金属、開口|
|---|---|---|
|DSG0008A、U1、pp.47–48|−0.95, −0.75|標準品の周辺長0.60をTI例0.50×0.25へ。EP9は0.90×1.60、ペースト0.90×0.70をy=±0.45に2窓。|
|DLH0010A、U2、pp.30–31|−1.05, −0.80|標準品の周辺長0.75をTI例0.50×0.20へ。EP11は0.90×1.50、ペースト0.85×1.38。|
|RUX0012A、U3、4224010/A pp.39–40|−0.675, −0.35|1/2/7/8は1.05×0.40、x=±0.675、y=±0.35。上辺左から12～9、下辺3～6は0.20×0.60。NSMD、ペースト等倍、図例厚0.10。別の中央EPなし。|
|RNM0015A、U4、4222000/B pp.40–41|−1.15, −0.75|1～6、14/15はNSMD。7～13はマスク定義。上辺左から15/14/13/12、下辺5/6/7/8。右の横長露出部は上から11/10/9。GNDはこのうち10のみ。独立EPなし。|
|RWB0012A、U5、pp.36–37|−0.65, −0.20|1/2/7/8は0.70×0.20、上下は0.20×0.50、0.40ピッチ、NSMD、全面ペースト。中央EPなし。|

RNMの7–8、13–12は各開口0.25×0.60の対を内側でつないだU形。銅の連結部は7と13の同番号パッドを各1個追加し、マスク・ペーストに連結図形を置いた。これがCSVの7と13の重複の理由。同じ対の脚は常に同一ネットとする。9/11は開口1.35×0.25にペースト0.575×0.25を2窓、10は1.70×0.25に0.72×0.25を2窓。面積比約85%、図例厚0.125。角丸と連結部は近似。RUXとの共通ステンシル厚・開口補正は実装先と決める。隣接マスク間の最小幅、同一ネット銅の結合、クリーム抜け、サーマルビアの充填・吸い込みは基板化時に検証する。ビアは今回含めていない。

## 再検査

KiCad 10.0.4で元図と新図をそれぞれkicadxml出力。[verify.py](verify.py)で旧番号を展開し、同一ネットに属する端子群を名前に依存せず比較した後、自動名の記号置換とNC名を正規化し名称も比較。既存127部品・403端子は接続変更なし。追加したR132/133の4端子は期待ネットを個別確認し、合計129部品、407端子、NC込み86ネット。定数差分は計算書のC4/5・C14～16と[再審査表](Review-B.md)の抵抗5本。BOM・シンボル番号・標準またはローカルの番号付きパッド集合も一致。番号なしのペースト窓・取付穴は集合比較から除外。U5出力2本、表示要求、温度、USB電圧の全32通りで充電論理が一致。

```sh
# 旧版は43614bcの同ディレクトリを別に展開し、OLD にそのパスを指定
kicad-cli sch export netlist --format kicadxml -o before.xml "$OLD/NIXIDORO_PWR_Design.kicad_sch"
kicad-cli sch export netlist --format kicadxml -o after.xml NIXIDORO_PWR_Design.kicad_sch
python verify.py before.xml after.xml "$KICAD10_FOOTPRINT_DIR"
kicad-cli sch erc --exit-code-violations -o ERC.txt NIXIDORO_PWR_Design.kicad_sch
kicad-cli sch export pdf -o PWR.pdf NIXIDORO_PWR_Design.kicad_sch
```

[ERC](ERC.txt)はエラー0、警告0。標準で無視される単独グローバルラベル、4方向接続、SPICE、フットプリントフィルターは同ファイル末尾参照。外部給電のCTRL_3V3とGNDにPWR_FLAGを使用。専用ICの電力経路にはpassive端子もあるため、電源供給の成立や多重駆動の全てをERCでは検出できない。WindowsのCLI起動時に設定レジストリへのアクセス拒否が表示されたが、出力ファイルを再読込し、独自ランド5点はKiCadのSVG出力も確認した。PDF全ページをページ全体表示で目視し、主経路と制御の分岐を確認。細かい端子番号は拡大またはCSVで確認する。
