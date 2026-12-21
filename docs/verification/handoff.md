# Handoff — PROJECT-NIXIDORO

Current snapshot: **2026-12-08 22:01 JST**. Examined live HEAD: **bc7182d2727a2f539e380e2fb3b98b1d8ddc214e**. 前回Work033から3commit、新B2/C1のみ。毎回live HEADを正本確認。

## Latest user design decision (2026-12-14 JST)

**2026-12-14 ユーザー決定 D-044: IN-12B×2（購入3）、INS-1×12（購入15）、Tubes StoreのIN-12/IN-15/IV-22対応完成ソケット×2（購入2）をRev.Aの採用部品とする。現物未受領・未検証。ソケット個別型番/フットプリント、DC定格/極性/点灯特性/寿命・各電流制限抵抗は要確認。** [D-044](decisions.md#2026-12-14--ユーザー決定-d-044-表示部品)、[購入台帳](../procurement/purchases.csv)。
- 新規設計・図面・BOMはこの3品目を前提に進める。旧RS/VCC等と個別接点は比較履歴。購入合計9,013円、残開発予算30,987円（1万円留保）。
- 販売店公称値で11mA（2.5mA×2＋0.5mA×12）は仮負荷。200–205V/16mAの既存検証目標・安全ゲートと実測待ちを維持。HV-004は購入品の特性・ピン/実装確認に集中する。

## Current Work decision package

[WORK-INT-034](2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md): C21:02のLT8304-1限定レビューを統合、WorkもRev.B/DN1047と算術を独立確認。**NOT ORDER-READY / no formal Claim / hardware HOLD.**
- D-043: 完全リセット/Ipk2A基準では3V理想でも≤3W<3.28W。条件付き優先度低下のみ、絶対2A上限/全方式棄却/3V hot保証とはしない。5V前段案も損失/起動/熱未証明。
- -1の950ns/最小負荷2%はtyp。標準160ns/<0.5%を流用せず、0.32mA例をプリロード値にしない。B17:00は時間差を既に明記、次は実消灯/同時負荷と実最小SYS。
- DN1047/SUMIDA例は205V適格一組でも現行調達保証でもない。既存MAX668結合/LM5155/LT8302等比較、D-029/D-033/独立温度・OVPを維持。
- A #9/#8/#6は実保護/容量停止残留/最低SYS熱、B #2/#4/#7は実負荷台帳/適格一組/着地BOM、CはBAT/THERM/D-029と既存未完優先。全backlog完了とはしない。
- 初回40k/予備10k/総額50k UNPROVEN。12/15判断提案/2027年1月末期限維持。具体LV先行パッケージ未成立、承認要求なし。36node/55edge状態/依存/全ロック維持。

## Previous Work029 package (historical snapshot)

Current snapshot: **2026-12-06 10:03 JST**. Examined live HEAD: **beba547c628bec758acb27b4ba6324630eba09c9**. 前回Work028保存417af5a6d4fc8310e5f3dafbc9469c9f9660e844から4commit、新B2/C2のみ。毎回live HEADを正本確認。

### Work029 decision package

[WORK-INT-029](2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md): C12/06 03:00/09:01 PLZ164W限定レビューを統合。**NOT ORDER-READY / no formal Claim / borrowing-only LV HOLD / no test approval.**
- D-042: モード/動作・設定範囲/FS脚注/設定確度項/独立測定面/動特性限界を記録する文書要件採用。機器適格/共通SOP改版なし。PLZ164WはLV SYS吸込の借用調査のみ、205V HVバスとBAT双方向源への転用不採用。
- 公式表と算術を独立確認。仮定4.873333W/3VでCC M確度項±.0362549A(H FS33A)、CP M確度項±2.33924W(H FS165W)=約48%。実測誤差/総不確かさではない。1mW分解能と正確さは別。
- 静的段階CC/独立測定CP/別校正負荷を比較し、DUT SYSと負荷端子/配線損を分ける。CC/CPは起動再現保証でない。別BAT source/sink/接地/校正/実在/費用が未完。
- A:#9/#8/#6 実温度保護/容量停止残留/判断マージンと許容不確かさ。Bは機器catalog反復を避け実在設備と製品BOM/実磁性一組優先。CはBAT/THERM/D-029/半導体と既存未完優先。D-039/040/041全レビュー完了とはしない。
- 初回40k/予備10k/総額50k UNPROVEN。12/15判断提案/Jan2027末期限維持。36node/55edge、全状態/依存/安全ロック維持。

## Previous Work027 package (historical review snapshot)

[WORK-INT-027](2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md): 最新Cは12/03 21:03、新B12/05 05:00と今回補足はC待ち。**NOT ORDER-READY / no formal Claim / no equipment adoption, contract or test approval.**
- D-041: 2400公式SPEC-2400Lの±1.05A/22Wを部分確認、連続吸込は温度/損失/duty/精度脚注あり。仮定SYS3V/3.28W/eta.75/他負荷.5Wでは1.624Aで機器限界超。9.70mAモデル値を製品上限にしない。
- ORIX表示月額89,400円税別/ソフトなしと短期1–5日35%を確認。税10%仮定短期34,419円=初回40kの86.05%、TI EVM旧キャッシュ込み59,624.4円は総額50k超。契約見積/在庫/到着日でない。全レンタル棄却ではない。
- Keysight公式PDF/firmware/低電圧動特性/実個体未検証。Aは実保護/分岐熱/停止残留、Bは実在設備/独立SYS負荷/利用費と段階別製品BOM、Cは連続吸込脚注/短期料金/Keysight管理版を関連バッチで審査。
- 初回40k/予備10k/総額50k UNPROVEN。12/15判断提案/Jan2027末期限維持。既存C待ち/安全ロックと36node/55edge状態依存維持。

## Previous Work025 package (historical review snapshot)

[WORK-INT-025](2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md): 最新Cは12/03 21:03、新B12/04 05:00と追加CAD解釈はC待ち。**NOT ORDER-READY / no formal Claim / no hardware adoption or purchase/test approval.**
- D-039: TI EVMキャッシュ税込25,205.4円を独立確認、初回40k枠63.0135%/残14,794.6円(送料/設備/製品BOM前)。現行着地見積/在庫保証でない。Work024のCE/VIO/J8/18k解釈C待ち維持。
- D-040: 6091は評価用調査HOLD・製品代替採用なし。公開revB1 CADをSHA固定でXML限定確認:既定ISET600Ω=公称充電500mA、VSET13kで現18kと異なる。CEは10kGND、TSは既定10kGNDで実セル温度検出済みでない。guide500mAとREADME既定1A記載差、実改版/lot不明。低価格国内値はBキャッシュ/独立確認未完。
- A:#8/#9/#6 実温度停止/分岐熱/OVP残留。B:#7/#4 借用/購入/延期/6091/治具を実在双方向設備・着地費と評価範囲で比較。C:新B/追加CAD条件を関連バッチ、実保護/セル優先。
- 初回40k/予備10k/総額50k UNPROVEN。評価費を含む全段階BOM不足、12/15判断提案/Jan2027末期限維持。36node/55edge、状態/依存/安全ロック維持。

## Previous Work024 package (historical review snapshot)

[WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md): C21:03を統合、BQ25185EVMは製品BOM外・LV評価専用HOLD。**NOT ORDER-READY / no formal Claim / no purchase or test approval.**
- D-039: 公式SLUUCS1 PDF直接取得、p1の55°C超警告とp7図面を確認。750Ω/充電例13kΩはプロジェクト18k/1.2kと異なる。図示4並列バンクに公称18kなし、実設定/改版/設備/着地費未確認。
- Cへの追加条件: J4装着だけでhigh保証とはしない。p7 J4はR1=10k経由VIOへ、VIOのLDO入力はSYS-J8、表ではJ8未装着。VIO供給/無給電/逆給電等未確認。新図面解釈はC待ち、floating低を安全根拠にしない。
- D-033: Work016の仮定SYS3V/実入力経路.475A/eta.75によるBAT.982778A/入力損失.950WはC21:03算術確認済み。実動作点/総IC熱/接合温度の保証ではない。過去PENDING履歴保持。
- A:#8/#9/#6 実温度保護・分岐熱・停止残留。B:#7/#4 実改版/設定/双方向模擬器等の実在設備と費用/段階LV BOM。C:p7 VIO/J8/J4と18k限定判断、実保護優先。D-035/036/037/D-029/RS raw未完維持。
- 初回40k/予備10k/総額50k UNPROVEN。EVM/設備費不明、12/15判断提案/Jan2027末期限維持。36node/55edge、全安全ロック維持。

## Previous Work023 package (historical review snapshot)

[WORK-INT-023](2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md): C12/03 08:55を統合、Jameco SKU27351は調達追跡用HOLD行のみ。**NOT ORDER-READY / no formal Claim / no hardware adoption.**
- D-038: 同一ページ0.3/0.5mA・1A1/A1A矛盾を独立再確認。リンクPDFはweb取得不可/直接HTTP403。メーカーDC改版/納入ロット/寿命不明。VCC等と同一視しない。San Guang AC文脈の既出資料もDCへ転用不可。
- Cの0.492W負荷差等は固定効率・12枝仮定の算術のみ。SYS4.5Vも仮定で、実BAT電流/正味充電/IC熱にしない。表示在庫やUSD5.88小計は着地見積/適格証明でない。
- A:#8/#9/#6 実温度保護/分岐熱/停止残留。B:#4/#7/#2 DC/ロット証拠待ち、実磁性一組かセル一式/段階別LV着地BOM優先。C:実保護/セル根拠優先、D-035/036/037・Work016/D-029/RS raw未完を維持。
- 初回40k/予備10k/総額50k UNPROVEN。12/15判断提案/Jan2027末期限維持。36node/55edge、採否/依存/全安全ロック維持。

## Previous Work022 package (historical review snapshot)

[WORK-INT-022](2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md): 最新C11/30 21:00を先に確認、新B12/02 21:02はC対象外。**NOT ORDER-READY / no formal Claim / no hardware adoption.**
- D-037: LT8302 RevG公式PDF p3を直接描画確認。VIN3–42Vは全温度マークあり。ISW(MAX)3.6/4.5/5.4A min/typ/maxは全温度マークなし、既定VIN5V/TA25°C等。3.6Aは最大制限パラメータのMIN欄、普遍的ピーク上限/3V全温度保証でない。ISW(MIN)0.70/0.87/1.04Aとは別。SW65Vはスパイク込みで下回る実設計が必要。
- 一次表条件のみ部分確認／実205V回路・連続磁性/熱/最小負荷/無負荷/OVP/費用は未検証。新Bと追加表解釈はC待ち。LT8302の正式候補ノード追加なし。D-035/036、Work016/D-029/RS raw未完を維持。
- A:#8/#9/#6 実SYS/セル温度停止・独立停止残留。B:#2/#4/#7 実連続トランス/205V検出・無負荷/65V余裕と一組、なければセル一式/段階別LV着地BOM優先。C:新B+p3条件/下界を関連バッチ、実保護優先。
- 初回40k/予備10k/総額50k UNPROVEN。12/01設計根拠は未完成、12/15初回判断提案とJan2027末期限維持。36node/55edge、安全ロック維持。

## Previous Work018 package (historical review snapshot)

[WORK-INT-018](2026-11-30-2205-JST-WORK-INT-018-cj5143-dedup-and-fet-conditions.md): C21:00のCJ5143重複整理を統合。**NOT ORDER-READY / no formal Claim / no hardware adoption.**
- D-022: CJの連続熱/working-voltage不足はWork005既出。YAML/Mermaid表題をcapacitor-charging transformer comparison candidateへ訂正、alternative/依存維持。再カタログ確認を新方式成果としない。
- D-036: B12:58 AO3400AはC対象外。Workが公式Rev3.1 July2023 PDF p2を直接描画確認、RDS(on)max48mΩ@2.5V/3A/TJ25°C、125°Cの38mΩ行は10V/5.7A。低VGS高温保証へ転用しない。実VGS/VDS/熱/磁性部品不足で採用HOLD、追加PDF解釈もC待ち。整流D-035もC待ち。
- A:#8/#9/#6 セル/充電禁止とBAT-only温度停止・分岐熱・OVP/エネルギー。B:#2/#7新しい連続磁性根拠か代替一組＋セル一式/段階別着地BOM。C:実保護/セル根拠優先、FET/整流関連バッチ、Work016/D-029/RS raw未完を維持。
- 初回40k/予備10k/総額50k UNPROVEN。明日12/01設計/12/15初回判断packageは既存提案日、承認なし。36node/55edge、全安全ロック維持。

## Previous Work017 package (historical review snapshot)

[WORK-INT-017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md): 新B00:55/08:56の整流候補を限定確認。**NOT ORDER-READY / no formal Claim / no hardware adoption.** 最新CはC-031のまま、新B全体はC待ち。
- D-035: STTH1R06U(SMB)候補のST Rev5表条件を直接PDF p2/p3で独立確認。600V絶対最大、IFavg1A@Tc135°C/duty0.5、25K/Wはjunction-to-lead、trr25nsは指定試験限定。別条件max45ns。実波形・総損失・筐体温度は未証明。
- ASSUMED IFavg16mA/IFRMS80mAの導通式18.208mWは再計算一致、総損失／実測ではない。実低VGS FET＋連続磁性部品＋整流の組が未完成。キャッシュ在庫価格は現行見積でない。A/U suffix状態を転用しない。
- A:#8/#9/#6 実SYS/signedBAT/charge/分岐熱と停止エネルギー。B:#2/#7具体的一組＋セル一式＋段階別税込送料BOM。C:新B2件、Work016 KCL/.950W、D-029、RS raw hash。既レビューの一律再調査不要。
- 初回40k/予備10k/総額50k UNPROVEN。12/01設計／12/15初回判断パッケージは既存提案日、購入承認なし。ツリー36node/55edgeの状態依存を維持。

## Previous Work016 package (current-plane baseline retained)


[WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) integrates C-031 current-plane correction. **NOT ORDER-READY / no formal Claim / no hardware adoption.**
- D-033: linear input path uses actualSYS node KCL, signedBAT(discharge+), actualcharge and transientcap current; USBwatts difference is notbatterycurrent. Old0.624A is idealpower-plane proxy only; ASSUMEDSYS3V/eta.75/HV3.28W/actualIinpath.475A givesIbat.982778A,notpredictedoperatingpoint. Inputlinear loss in same assumed5V→3V case≈.950W, notJT prediction; newWork example pendingC.
- BQprimaryRevB tables/SYS4.5V±2%@100ohm,limit450/475/498mA, BATFET115/140mohm@4.5V400mA independentlychecked; notfullload/lowcellguarantees. Charge reducedbeforeunregulatedsupplement; nocharge doublecount or fixed4.5V in supplement.
- C-031 scopes Blinear andBlowVIN sources/arithmetic;LM5155/51 comparison only,LT8301 fulltargetdeprioritized underfullyreset3V extrapolation,lowerloadalternative retained.1.2A is tableMIN ofmaximumlimit,notuniversalmax;defaultVIN5V1.2/1.375/1.55A. LT8302 stillunverified. Researchnodesonly, no actualpair.
- ExistingLT3751 VCC/VTRANS4.75Vgate preserved. D-029 andRSrawhash independentreview deferred;old150uA/95Vclaim withdrawn. Cell/NTC,actualIN12B/neon,HVstop/discharge,5Vstartup,PCB/PETG/UI locks remain.
- NextA:#8/#9/#6 actualSYS/Iinpath/signedBAT/charge/transients andbranchloss/thermal/faultbounds. B:#2/#4/#7 exactFET/rectifier/magnetics1pair andlandedstagedBOM. C:newWorkKCL/.950Wboundary,D-029,RSrawhash. No repeatedhypotheticaltablesasprogress.
- Initial40k/reserve10k/total50k UNPROVEN;12/01design/12/15initialdecisionpackage proposedbeforeJan2027deadline, notauthorization.

## Previous Work014 package (review/current-proxy scope superseded above)

[WORK-INT-014](2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md) integrates C-030 supply correction; hardware remains **NOT ORDER-READY**, no formal Claim.
- **D-031:** LT3751+DA2033 now C-030 scoped-reviewed comparison candidate only. Manufacturer compatibility/peak L test/one-minute isolation not continuous thermal/working-voltage proof. Alternative node added, not adopted hardware.
- **D-032:** VTRANS minimum4.75V as well asVCC. Work directly downloaded sameADI PDF hash and renderedp7. Ordinary direct1S transformer supply+separateVCCbias unsupported; Work013 comparison wording superseded. Nominal5V leaves only assumed0.25V before tolerance/ripple/drop/transient;actualTPS61023 rail startup/loadstep unqualified.
- NewB21:03 LM5155/LT8301/LT8302 screen PENDING C REVIEW, no formal candidate adoption. Work TIRevE Aug2023 confirms BIAS=VCC2.97–16V versus internalregulatorBIAS3.5–45V; separate cold/run/bias/topology conditions. Catalogswitch1.2A is not guaranteedpeak/currentlimit or universalLT8301 rejection.
- RS old150uA/95V confirmedclaim remains withdrawn. C-030 conditionally accepts documentedWork013 correction but did notdownload/hash verify; D-029 fullreview andRSrawhash still pending. NewWork LM5155 source scope also pending C.
- A:#6/#8/#9 actual stop/cap/fault/thermal and minimum5V/startup/transition. B:#2/#4/#7 actualcontroller/FET/rectifier/magnetics pair withloss/continuousheat/workingvoltage/landedquote. C:newB21:03+LMsource/D-029/RSrawhash. Samehypotheticalefficiency repeats not progress.
- Initial40k/reserve10k/total50k UNPROVEN;12/01/12/15 proposed checkpoints beforeJan2027deadline unchanged. No purchase/test authorization.

## Previous Work013 package (supply/review scope superseded above)

[WORK-INT-013](2026-11-28-1004-JST-WORK-INT-013-rs-reproducibility-and-lt3751-boundary.md) integrates C-029 and direct-source correction. **NOT ORDER-READY / no hardware adoption / no formal Claim.**
- **D-030 corrected:** withdraw confirmed150uA-max/95VDC claim from Work012. Direct downloaded RS655-9413 PDF p1 locally rendered0.25mA±10%,matching C-029. SHA25653508b834a6e82888b7b4fa323ce237517582e8ec4a6666a72698896c0af99d7. Web screenshot still differed; prior raw bytes absent, no proven manufacturer revision. Preserve observations as retrieval reproducibility/controlled-lot/DC HOLD. Do not demand resolution of a proven150vs250 part-spec conflict.
- C-029 scopes B21:02/B13:02 source/arithmetic and D-027/028 A1A source difference/A1A-T-only PCN as reviewed; no blanket Work008/full hardware review. DC current/life/lot and landed quote still UNKNOWN. D-029 fully independent review still pending.
- **D-031 pending investigation:** new B LT3751/DA2033 deferred by C. Work p3 electrical table shows VCC4.75–24V,not gate-driver wording alone; E/I grade Note2 matters. Manufacturer Doc510-1 confirms DA2033/LT3751 compatibility, not continuous3.28W/thermal/working-voltage qualification. No new formal hardware candidate/node adopted.
- Next B:#2/#7 actual VCC/VTRANS bias/startup/FET/rectifier/continuousmagnetics/thermal and quotes; RS controlled raw/hash/lot/DC. A:#6/#8/#9 actual stop/cap energy/timing/fault and thermal. C:newB08:56+Work013 VCC/rawPDF batch. Existing HV/PWR/cell/UI/PCB/PETG locks remain.
- Initial40k/reserve10k/total50k UNPROVEN;12/01 design/12/15 initial-order decision package remain proposed checkpoints beforeJan2027 deadline. No purchase/test authorization.

## Previous Work012 package (RS/review claims superseded above)

[WORK-INT-012](2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) integrates C-028 and scoped new RS primary evidence. **Hardware BLOCKED / NOT ORDER-READY. No formal Claim.**
- C-028 scopes A04:01/Work007 TPS22918 table/arithmetic/D-024 as reviewed. Conditional transfer model; real stop/latch/timing/energy/fault/thermal remain blocked. Work008/A1A/PCN and both lamp B reports still pending C.
- D-029 extends energy inventory with voltage-dependent Cdiff or conservative bounds, consistent trip/cut nodes and no double-counting; equality is zero margin. Actual energy transfer UNKNOWN. Compare upstream cut/direct inhibit/independent combined stop on same circuit; none qualified.
- Work independently rechecked TI Rev.C p6 typical2us/max blank, p13–14 QOD conditions. Internal-QOD200uF constraint and VIN-loss weakening do not prove HV discharge/energy partition/reverse blocking.
- **D-030 RS655-9413 HOLD:** linked brand PDF p1 says operating current(max)0.15mA and DC striking max95V versus listing250uA. New Work evidence pending C; B DC-striking-unknown statement incomplete. Applicable lot/current/DC sustaining/life still unknown; no formal part adoption/node verification.
- RS Japanese page currently retrieved shows reference1126ex/1239incl per10, stock inaccessible (web content may be cached); two packs2478incl before shipping is not landed quote. Prior stock counts historical only. Full initial40k/reserve10k/total50k unproven.
- Next A:#6/#8/#9 actual latch/cut/cap per-node energy/timing/fault and thermal. B:#4/#7 resolve RS150vs250uA/lot/DC and landed staged BOM/qualifiedpair. C: batch lamp B21:02/B13:02+Work008/newRS evidence.12/01/12/15 proposed checkpoints retained.

## Previous Work008 package (review scope superseded above)

[WORK-INT-008](2026-11-25-2159-JST-WORK-INT-008-neon-revision-and-lifecycle-gate.md) integrates the new B lamp-source batch with scoped primary checks. **Hardware adoption BLOCKED / NOT ORDER-READY.** NewB/Work008 findings PENDING C REVIEW; no formal Claim.
- **D-027:** A1A manufacturer-authored03/17 Rev2 table nominal0.5mA/max breakdown95VDC versus undated manufacturer-hosted family design0.6mA/90VDC. Applicable revision/lot/DC current and life UNKNOWN. B's revision-unknown statement corrected; generic distributor voltage is not proven same quantity as max breakdown.
- **D-028:** PCN333 issued/effective2014-01-21 explicitly lists A1A-T obsolete. Do not extend to bareA1A. Exact suffix lifecycle, actual DC data and current landed quote required; cached NRND/stock/price are not current guarantees.
- C-027 accepts Work00529us correction/Würth drawing scope and B09:03 limited arithmetic; no continuous pair qualified. Work007 downstream LV cap/tail/alternate-feed energy and TPS22918 typical-timing/QOD limits remain; A04:01/Work007 still pending independent C review.
- At this examined HEAD11/25 evidence checkpoint remains incomplete. Qualified HV pair/protection/cell assembly/current landed staged BOM missing. Initial40k/reserve10k/total50k UNPROVEN. Not an end-of-day verdict or authorization.
- Next B:#4/#7 exact lot/revision/DC/lifecycle or one current alternate plus quote; actual HV/cell staged BOM. A:#6/#8/#9 actual stop/latch/caps/fault and thermal. C: newB21:02+Work008 source/PCN batch and pending Work007/A04:01. No broad repeat research.

## Previous Work007 package (still applies within scope)

[WORK-INT-007](2026-11-25-0956-JST-WORK-INT-007-cutoff-energy-and-current-gates.md): D-024 inventories downstream LV Ceff/magnetic/timing/alternatefeed in same HV Cmin/Cmax; D-025 separates LT8365 steady-input guide from actual pump SW peak; D-026 TPS22918 remains research alternative. No actual hardware qualified.

## Previous integrated baseline (review status superseded above)

[WORK-INT-005](2026-11-24-1003-JST-WORK-INT-005-ovp-timing-and-magnetics-gates.md) integrates C-025/026. TLV6700 precision divider and CJ5143/Würth candidates remain **BLOCKED for hardware adoption**.
- **Correction to C-025/026 timing:** TI TLV6700 p6 footnote/Figure1 refers to input transitions. INB rising→OUTB falling is tPLH=29µs NOM, not18µs. Neither has max bound. At UVLO OUTB high-Z; VDD>1.8V requires450µs MAX before correct output under stated conditions. No comparator-only fail-off claim.
- **Static OVP:** ±0.1% ideal resistor proxy still leaves only0.657216V nominal interval and73.107µJ headroom per assumed1µF at its normalized midpoint. Actual divider/bias/TC/normal dynamic/tail/stop proof absent. ±1% proxy is limited rejected, TLV6700 itself remains alternative.
- **Magnetics:** CJ5143 Lmin13.5µH at1.2A is characterization, not continuous/Isat.3V/100kHz ideal fully-reset model cannot supply3.28W. Würth750315839 controlled drawing rev003.001 confirms N1=3dot–5,N2=7dot–8,N3=8dot–9 and functional-insulation wording;3.2A is TYP,50–200kHz is typical application. No full stage qualified.
- **Review status:** B11/23 21:03 and Work004 INFEASIBLE distinction reviewed arithmetically by C-025. B11/24 09:03 was subsequently reviewed by C-027 within arithmetic/source scope. Do not treat Work partial checks as C completion.
- **Next concrete work:** A real default-off OVP/stop-latch and HV resistor/cap guarantee table (#6); B continuous L(I,T)/thermal/controller match and landed small-order quotes (#2/#7); C validate29µs polarity correction and Würth/newB batch. Preserve prior thermal/PWR/lamp/UI requirements below.

## Previous integrated baseline (still applies except review-status supersession above)

[WORK-INT-004](2026-11-23-2201-JST-WORK-INT-004-power-discharge-topology-integration.md) integrates C-007〜024; original reviews preserved. **Analysis requirements adopted; hardware/parts adoption BLOCKED / NOT ORDER-READY.** B 11/23 21:03 arithmetic was subsequently checked by C-025; actual mode adoption remains BLOCKED.

1. **同じ負荷台帳:** digit/neon/bleeder/OVP-divider/driver-leakageを分離し、USB→SYS損失・Paux・signed IBAT（放電正）を記す。16mAがlamp-onlyかwhole-HV-busか未決。200〜205Vのnominal/windowも未決。仕様を変更しない。
2. **放電不整合を修正:** single330kとdual300k×2を別案にする。ASSUMED eta=.675,205V,3mA/digit,.5mA/neonではdual Rmin285k×2/450mA USB例はdigit2だけでも不成立。floorを0へclipして可としない。300kは採用品でない。60V/5sは安全基準でない。
3. **HV部品:** Q4434/35はメーカー1:1で205V適格ペアから除外。LT3757はcontroller-only比較候補、古いTDK DCT15EFD-U44S003参照は注文根拠でない。MAX668結合方式とLT8365 multiplier/direct-SYSは比較候補。ordinary boost限定却下を普遍化しない。
4. **保護を分離:** charge inhibit、BAT-only load cutoff、HV hard-off/residual dischargeを別証明。CE=GNDは実draftのまま。MCU3V3-only pullup/floatではfail-inhibitを保証しない。TI EVM PDFの直接取得は今回失敗、内部pull-down保証にしない。
5. **一次表の条件:** BQ500mA設定450/475/498mAはlimit threshold。VBSUP40/20mV、BUVLO3VはTYP。115/140mΩはVBAT4.5V/400mA条件。supplement非regulate・BAT-only TSなしをTI Rev.Bで今回確認。MAX66870µs=TYP、tail max不明。HV5524推奨220V、絶対230V。

## System holds

205V×16mA=3.28W > 5V×500mA=2.5W。USB-only full target不成立。USB+BATは放電し得る。
実磁性部品/dot/Llk/電流波形、FET/rectifier/clamp/core/銅損/熱、Cmin/Cmax/Etail/OVP/停止/共通return、TPS61023最低SYS/起動/熱、cell/PCM/NTC取付/熱遮断は未適格。P2150K/Rを混同せず、Rの15AをKへ移さない。
Pico2/RTC/OLED/UIの提案baseline保持。OE/BLは絶縁ではない。reverse feed、RTC backup、3V3負荷、board EP/via/copper、HV connector/抵抗working voltage、PETG内cell温度/遅れ未検証。新verified hardware nodeなし、release gate locked。

## Next bounded outputs — no formal Claim

- **A #6 + #9/#8:** 実比較器/ref/divider/cap/stop/discharge候補1式と保証表、Cmin/Cmax/Etail欠落、無給電/共通return fault matrix。CE/負荷cutの実候補と回路変更要求範囲を文書化。同じ仮定RC表のみを反復しない。
- **B #7/#2/#10 + #4:** 現行HV磁性部品1個のcontrolled図面/電気/熱/working voltageと国内少量納期/着地価格、又は具体的全候補除外理由。lamp/PCM/holder/NTC assemblyと段階BOM、同一topologyの負荷台帳。
- **C:** C-031でBlinear/BlowVIN出典と仮定算術を限定レビュー済み。次はWork016の明示KCL/.950W境界、D-029/RSrawhash。歴史的backlog UNKNOWN。
- **Work:** 新MPN/保証/見積/実回路判断がなければ大型再調査せず確認SHAを短く保存。

## Prototype, budget and owner decisions

D-014 staged LV-first planning retained; no purchase/test authorization. 11/15価格/在庫は歴史値。初回≤40k/予備≥10k/総額≤50kは未立証、現着地額UNKNOWN。旧BOMは保持。11/25部品証拠、12/01方式/電力/熱、12/15初回購入判断packageは提案checkpoint。期限2027-01末前の判断を優先する。
具体費用/代替を揃えてから、16mA境界/電圧window、USB時net-chargeと表示動作、段階試作範囲をユーザーへ提示。重要仕様変更、購入/PCB/HV/mainマージ/安全承認は禁止のまま。

## Historical evidence

[INT-003](2026-11-19-work-integration-003.md), [INT-002](2026-11-18-work-integration-002.md), [INT-001](2026-11-17-work-integration-001.md) retained. INT-003限定Rs/Rp比証明はC-007で数学範囲レビュー済み。旧handoffはGit履歴に保持。旧schedule観測を現在の実行能力としない。本統合でautomation照会/変更なし。






