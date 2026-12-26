# PROJECT-NIXIDORO　PWR Rev.A 案D　配置前レビュー

**低圧単体の部品配置検討は条件付き可。配置固定、配線、発注、実電池・HV接続は保留。** PR #12 の43614bcから、f479cf3の清書、2259204の再審査、9454eddの1 A要件を継承。旧案の500 mA入力・250 mA充電は廃止。採用条件はこのページと計算書を優先する。

[KiCad](NIXIDORO_PWR_Design.kicad_sch) ｜ [回路図PDF](PWR.pdf) ｜ [計算・選定](NIXIDORO_PWR_Calculations.md) ｜ [電力表](power.csv) ｜ [BOM](BOM.csv) ｜ [実装・端子](Packages.md) ｜ [ERC](ERC.txt) ｜ [検証手順](Bench.md)

## 案Dの変更点

[再レビューの採否と再計算](Review-D.md) ｜ [案Cとの差分](pin-net.csv) ｜ [温度窓](TS.csv) ｜ [入力制限後の電力](IINDPM.csv) ｜ [低SOCの発熱](NVDC.csv)

**J5は旧3極と非互換。** 充電専用センサーをB3977に、J6はB3435のままとした。両者は25 °Cで同じ抵抗になるので取り違えに注意。U2は約1 Aの公称設定を維持する。3 A広告でも高いSYS負荷と低入力では減流可。全6シート中、5が二段の要求記憶、6が温度信号の保護・設定抵抗・電源切替・ADCの追加回路。

## Gemini指摘への対応と残る判定

|課題|反映した内容|残る条件、変更の判断|
|---|---|---|
|充電時間・熱・TS/MR|U2をBQ25616に変更。公称0.996 A、CV 4.10 V。専用TSと別のJ6温度窓。CE初期禁止|4.20 V上限を守るため容量を一部使わない選択。NCのD±でR5設定が有効かをTI回答または評価機で確認してからU2周辺を固定。8 h下限や2 h予備に収まらない場合はIC再検討|
|電池・USBの再起動|U133/134で要求立上りを記憶、U126/127で遅延許可。U120でRAWを判定、U3.5も電圧と広告で禁止。U118/119で低速のOD出力を整形|電源断リセット、クロックとクリアの同時遷移、短絡時U1自身の再試行は別問題。周期的な表示・充電再投入なら変更|
|入力過電圧と電流|D102、U1、R1、R3更新。通常5 V限定。R9は44.2 kΩ維持、STは10 kΩ|9 V故障は計算対象のみ。熱・過渡、アンプ込みで1.5/3 Aを超えたら負荷削減、必要なら広告連動リミッタを追加|
|温度・開短絡|J5.4独立帰路、D103/104とC32/33を追加。J6異常は表示・充電、J5異常は充電を停止|充電許可の公称窓はJ6で約13.2～40.4 °C。セル実温10～45 °Cを越えるなら温度窓・熱結合を変更|
|表示出力・起動|U4出力C14～16の5.09 V時の合計試算48.54 µF。入力低下で停止保持|40 µFは保証未取得。RHP零点が推奨未満のため評価基板でループ特性確認。発振、位相余裕不足、起動時制限でL/CまたはU4変更|
|RP2350、相手基板|要求線4.7 kΩ、J3.2は充電要求に転用。CTRL J2/J3とPico信号を同時更新。ADCデジタル入力を無効化|[RP2350 E9](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) の対象リビジョン確認。120 µA×4.7 kΩ=0.564 V。旧ファーム・旧10極とは非互換。CTRLの音声・RTC未完|
|HV故障帰還|J1.3にR106、J1.4にR139でLOW既定。R22は回路図上もBOM上も未実装|現行HV側J1.3/4は単独端子。R139は断線を安全側へ読むための暫定値。出力回路、受信側の既定OFF、故障遮断、独立OVP・放電が確定するまでR22を実装しない|
|電池実装・製造|J5で外付けホルダーを分離。RTW用カスタムランドとEP25追加|ホルダー適合、ピン1、低圧ハーネス外形、コネクタ挿抜空間、マスク最小幅とステンシルを確定してから配置固定|

## 制御と起動順序

[TUSB320LAI 表3](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf) のOUT1/2を[シュミット入力](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf)で受け、HH未接続、HL Default、LH 1.5 A、LL 3 Aを判定する。USB_OKは1.5 A以上の**広告のみ**。U110の電圧判定は独立。両要求をLOW、HV_EN_REQ・ADC・音声もLOWで起動する。

|条件|表示経路と手順|充電・Pico|
|---|---|---|
|USBのみ、電池なし|U1→U3.IN1→U4。J6が無いと表示も禁止。試験時はセンサー模擬|U2→SYS。セル未接続ならARM禁止。J5.3開放でも停止|
|電池のみ|RAW消失かつBAT_OK→IN2。再要求後にPG待ち|BAT→U2→SYS。充電禁止|
|両方、1.5 A|表示中はIN1。表示前にARMを落とす。停止後はPGと残留電圧も確認|表示要求LOW時のみARM可|
|両方、3 A|先に表示を立上げPGと電圧を確認、その後ARM|SYSと表示優先。U2入力不足、過熱で減流または停止|
|Default・判定中・弱いUSB|RAW有効中は電池表示へ迂回させない。U3両経路禁止|充電禁止。SYS負荷は電源能力内に制限。電池補助がなければPico継続は保証しない|
|USB抜去|USB_PATH_OK消失で停止。RAW低下後IN2許可、別の要求で復帰|両要求解除。健全な電池がある場合Picoのリセット、タイマー中断なし|

1. USB_RUN_OK = USB_OK AND USB_HEALTH（USB_PATH_OK AND EFUSE_CLEAR）、BAT_RUN_OK = USB_ABS AND BAT_OK。各否定がOV1/OV2。電源未確立時はU3経路だけで安全を判断しない。U4 ENはR11でLOW、Q1ゲートはR18でLOW、U2.9はR19でSYSへ保持。
2. U106はDISP_REQ、TEMP_OK、いずれかの経路許可のAND。U125はARM_CLEAN、BQ_READY、TEMP_OK、USB_HEALTH、USB_OK、かつ（USB_3Aまたは表示要求なし）を必要とする。U2自身のTS、充電制御は独立。1.5 Aでは実際の表示が故障停止しても要求がHの間は充電不可。
3. U135/136が許可、[U133/134](https://www.ti.com/lit/ds/symlink/sn74lvc1g175.pdf)が要求立上りを記憶する。許可喪失時に記憶をクリア。U126/127はR137/138とC30/31による遅延クロックでその記憶を転送し、要求LOWまたは異常で即時クリア。公称時定数100 ms、遅延目安は−RC ln(1−VT+/VOH)。許可復帰だけで再始動しない。D105/106で放電を補助。電源投入時、瞬時異常、許可変化と同時のクロックは実測する。
4. ファーム契約案は起動・再許可前に両要求を1 s以上LOW、広告安定とセンサー確認、PWR_5V_EN投入後500 ms以内にDISPLAY_PGが20 ms連続Hで成立。PG喪失・タイムアウト・広告変更時は両要求解除、エラー保持。1.5 Aで表示を始める前はARM解除後最低100 msかつ電流減衰を評価済みであること。停止から充電へは表示要求解除、PG低下とADC_5V換算1 V未満を確認。復帰は明示操作のみ。周期的なCE操作やタイムアウト自動解除は禁止。STAT=Lは充電中、Hは完了・スリープ等、1 Hz点滅は異常。Hだけで完了と断定しない。連続運転中は電池電圧・時間と状態を記録する。ファーム実装・実機検証は未実施。

## 実装引渡し

- J4→D102→U1を入口にまとめ、C1とESD帰路を短くする。保護後でU2とU3に分岐しU110は分岐点を検出。U3入力C7/8とU4入力C10～12は各端子直近。
- U2のPMID–C25～27–GND、BTST–C19–SW、SW–L2–SYS–C6/20/21を最優先。BATとSYSは分離。EP25はGND、熱拡散面とビアを製造条件に合わせる。ILIM/ICHG/VSET/TSは静かな帰路を確保する。
- U4はL1両端の面積を絞り、出力容量の正端からFBを検出。U2/U4のスイッチング節点からCC、NTC、ADC、FB、RC時計入力を離す。C101～114はU101～114、C118～120はU115～117、C128～148はU118～138に順番に対応。J5には逆接防止ガイドが別途必要。


## ハーネス仕様案

[JST XH](https://www.digikey.jp/en/resources/datasheets/jst/xh-connector) は2.50 mmピッチ、上挿し、AWG22で3 A、250 V AC/DC。PWR部品面から基板に垂直に挿す。角ランドの1番とハウジングの1番を合わせ、線番を両端で保持する。電線側から見た左右で判断しない。圧着はSXH-001T-P0.6、電力線AWG22、信号およびセンサーはAWG24候補。被覆径・引抜力・束線時温度を確認。3 Aを細線や全極同時に適用しない。

|PWRと相手側|基板ヘッダ / 電線側|1番からの配列|
|---|---|---|
|J1 → HV J1|B4B-XH-A / XHP-4|1 DISP_5V (+)、2 GND、3 HV_EN_TO_HV、4 HV_FAULT_N|
|J2 → CTRL J2|B5B-XH-A / XHP-5|1 SYS_BUS (MCU)、2 SYS_BUS (AMP)、3 DISP_5V、4・5 GND|
|J3 → CTRL J3|B14B-XH-A / XHP-14|1 CHG_STAT_N、2 CHG_ARM、3 ADC_BAT、4 ADC_SYS、5 ADC_5V、6 PWR_5V_EN、7 HV_EN_REQ、8 HV_FAULT_N、9 GND、10 ADC_SENSE_EN、**11 CTRL_3V3、12 DISPLAY_PG、13 USB_OK、14 USB_3A**|
|J5 → 保護回路出力とTS|B4P-VH / VHR-4N|1 CELL_BAT (+)、2 GND (−)、3 CELL_TS、4 TS専用GND。J5のNTCは3–4間。電池側で2–4を短絡しない。|
|J6 → 独立NTC|B2B-XH-A / XHP-2|1 CELL_TEMP、2 GND。NTC自体は無極性。J5の信号線と共用しない。|

J2/3は両端同じ基板ヘッダ、ケーブルは1対1。J1～3とJ6はXH計48端子。J5のみ3.96 mmピッチのVH上挿し、1番角ランド。SVH-21T-P1.1を4個、AWG22予定。電池枝の通常1.77 A、接点2 Aの評価目標。線材・圧着・全極使用での許容値は要確認。[CTRL側](../../ctrl/RevA-draft/CTRL_RevA.kicad_sch) J2.1/2はSYS_TO_MCU/AMP、3は+5V_LOGIC。J3.1～14を順にPico物理ピン17、19、31、32、34、21、6、7、3（共通GND）、22、36、20、24、29へ照合。11はPicoの3V3出力からPWRへ給電。GP13は状態入力、GP14はARM出力、GP15/18/22はPG/広告有効/3 A入力。CTRLのERCは旧版と同じ3エラー・5警告が音声、RTC、HV帰路に残る。[HV側](../../hv/RevA-draft/HV_RevA.net) は変更していない。

J4は[GCT USB4105-GF-A](https://www.digikey.jp/ja/products/detail/gct/USB4105-GF-A/11198441)を基板上面、開口を外向きにし水平方向に挿抜。[エレコム U2C-CC05NBK2](https://www.elecom.co.jp/products/U2C-CC05NBK2.html)（C–C、0.5 m、3 A）を両向きで確認する。設計使用条件5 V・最大3 A、PD昇圧なし。A1/B1/A12/B12とSH×4はGND、A4/A9/B4/B9はVBUS、A5/B5はCC1/CC2、D±とSBUはNC。A1は部品面・開口を手前にして左側、KiCad標準ランドで座標(−3.2, −3.68) mm。挿入向きごとのCC判定とシェル導通を確認。

## セル、ホルダー、温度

- [Keeppower P2150R](https://www.keeppower.com/product/p2150r-keeppower-21700-5000mah-protected-li-ion-rechargeable-battery-max-15a/) 1本、保護付き、5000 mAh、充電上限4.20 V、充電10～45 °C。メーカー寸法φ21.6 × 74.5±0.2 mm、[国内販売店](https://item.rakuten.co.jp/yutaka-battery/21700_p2170r_5000mah_2/)の全長表示75 mm。実ロット、保護回路の遮断・復帰・温度条件は未確認。15 Aのセル表示を接点の許容電流には使わない。
- ホルダー候補BH1は基板外の絶縁ケース、正極[Keystone 5240](https://www.digikey.jp/en/products/detail/keystone-electronics/5240/2137853)、負極[5241](https://www.digikey.jp/en/products/detail/keystone-electronics/5241/2137854)を組み合わせる案。市販の完成品番は未確定。C形用接点の転用なので正極周囲の絶縁壁、逆挿入防止、保持力、端子ストローク、定格の裏付けを要する。長さ74.3～75.2 mm、直径22 mmを暫定ゲージとし、絶縁被覆を傷めず保持できること。2 Aで往復接点降下50 mV以下（25 mΩ、0.10 W）、温度上昇10 K以下を試作目標とし、過渡電流も確認する。合わなければ保護付き長尺対応品へ変更し、ばねの無理な圧縮を避ける。
- J5は[Vishay NTCLE203E3103FB0](https://www.vishay.com/docs/29048/ntcle203.pdf)、J6は[TE GA10K3435STM010](https://www.digikey.jp/en/products/detail/te-connectivity-measurement-specialties/GA10K3435STM010/9842004)。両方とも独立に絶縁し同じセルへ熱結合する。J5は単一B近似で13.6～41.3 °C、J6はTE表補間で13.2～40.4 °C。剥離は開短絡検出で検出できない。


BOMの在庫は各照会日の検索表示。新規品のうち購入先未確認のものは候補記録日で区別し、旧行の照会日は保持した。発注数量を確定する一覧ではない。
