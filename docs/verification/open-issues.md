# Open technical issues — living register

Updated 2026-12-14 JST. Priorities: **P0** blocks safety or physical feasibility; **P1** blocks implementation/manufacturability; **P2** optimizations. Every automated run should select the highest-value unresolved issue and record its own review, with explicit evidence and close criteria.

| ID | Priority | Issue / current evidence | Exit criterion | State |
|---|---|---|---|---|
| HV-001 | P0 | D-043 LT8304-1比較HOLD、2A完全リセット/3Vモデル必要条件不成立は普遍的不採用でない; [WORK-INT-034](2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md);  D-037 LT8302 RevG表条件部分確認/実採用HOLD; [WORK-INT-022](2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md);  C21:00 CJ再確認はD-022既出、表題訂正のみ;AO3400A PDF条件部分確認/採用HOLD・C待ち; [WORK-INT-018](2026-11-30-2205-JST-WORK-INT-018-cj5143-dedup-and-fet-conditions.md);  D-035 STTH1R06U一次資料条件部分確認、実採用HOLD/新B C待ち; [WORK-INT-017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md);  C-031LM5155 supplyscope reviewed,LT8301fulltargetdeprioritized conditionally/lowerloadalternative;actualFET/magnetics/thermalpair missing,LT8302一次表条件部分確認/実回路未検証C待ち;#2; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | Manufacturer primary electrical spec, feasibility calculation including losses/thermal/startup and evidence path | OPEN |
| HV-002 | P0 | C-028 scoped review ofA04:01/Work007;TPS22918 typ2us/maxunknown;actual stop/latch/window absent;#6; [WORK-INT-012](2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) | Full FB+OVP tolerances incl. transient & fault-stop latency below 220 V, with acceptable operating window | OPEN |
| HV-003 | P0 | Compare upstream/inhibit/combined stop;downstreamcap/alternatefeed/short/commoncause/max timing unresolved;QOD not HV proof;C-028;#6; [WORK-INT-012](2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) | Detailed circuit, single-fault analysis, shutdown under power loss/reset, controlled discharge to defined safe voltage/time, supervised review | OPEN |
| HV-004 | P0 | D-044 ユーザー採用決定: IN-12B/INS-1/購入ソケット。11mAは販売店公称値の仮負荷（16mA検証目標維持）、実特性は未確認。旧RS等は再選定が必要な場合の比較履歴。 [D-044](decisions.md#2026-12-14--ユーザー決定-d-044-表示部品); D-038 SKU27351掲載0.3/0.5mA・1A1/A1A矛盾C/Work確認、DC/lot不明で調達HOLDのみ; [WORK-INT-023](2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md);  D-030150uA/95Vconfirmedclaim withdrawn;directrawRS PDF250uA±10% matchesC-029,webimage differs;controlledrevision/lot/DC unknown;A1A source/PCN scopedreviewed;#4/#7; [WORK-INT-013](2026-11-28-1004-JST-WORK-INT-013-rs-reproducibility-and-lt3751-boundary.md) | IN-12B、INS-1と購入ソケットの適用資料・実個体、DC点灯/維持電圧・電流・寿命・極性・寸法・ピン、監督下試験計画、最悪同時点灯電流と抵抗定格 | OPEN |
| PWR-001 | P0 | SYS-currentplane andchargedraw affectTPS61023 input/heat/startup;LT3751railgate remains4.75Vbothsupplies;actualL1/Ceff/thermal missing;#8; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | Worst-case supply, current limit, selected L1 Isat,DCR, C eff, thermal simulation + supervised bench measurements | OPEN |
| PWR-002 | P0 | 設定CPを熱入力実測としない、判断マージンに対する独立測定/誤差必要; [WORK-INT-029](2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md);  C21:03 Work016 BAT.982778A/IN.950W仮定算術確認済み、実熱未検証;EVM評価専用HOLD; [WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md);  BQlinearIN/BATbranchloss separate;4.5V±2%@100ohm,limit450/475/498 notdelivery;115/140mohm@4.5V400mA only;actualmode/heat unknown;#8; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | Quantified component losses, BATFET extrapolation warnings, charger states, thermal test inside planned enclosure | OPEN |
| BAT-001 | P0 | Supplement sizingmustuseactualSYS KCL notidealUSBpowerdeficit;cell/PCM/contact/NTC/temperaturecut/branchheat stillunqualified;#8/#9/#7; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | Cell + protection spec, NTC verified attached to cell, discharge/charge/temp limits, connector/test plan | OPEN |
| SYS-001 | P0 | D-043 実最小SYS/消灯込み台帳と-1最小負荷必要、2%typ/0.32mA例は保証・採用値でない; [WORK-INT-034](2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md);  D-042 PLZ借用調査HOLD、CP/CC設定確度はH FS参照、実SYS/負荷端子/配線損と許容不確かさ未完; [WORK-INT-029](2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md);  2400±1.05Aは仮定全負荷1.624Aを満たさず、縮小製品仕様に転用しない; [WORK-INT-027](2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md);  6091充電250mA≠入力500mA、公開CAD VSET13k/TS固定抵抗は製品再現未証明; [WORK-INT-025](2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md);  EVM J4装着highはVIO/J8給電条件要確認、無条件保証不可/追加C待ち; [WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md);  SKU27351の0.492W差は固定効率/12枝仮定算術のみ、実負荷削減/実BAT電流に採用しない; [WORK-INT-023](2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md);  LT8302 VIN下端3Vは実最小SYS余裕を保証せず/205V軽負荷未適格; [WORK-INT-022](2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md);  C-031linearpath/referenceplane correction:old.624A notactualsupplement;actualSYS signedKCL/charge/cap/aux required;counterexample.983A assumed;#4/#8; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | C-003/004 mode/startup arithmetic reviewed only within assumptions; need actual lamp, source, signed BAT, startup and charge/discharge thermal state bounds | OPEN |
| CTRL-001 | P1 | HV5524/OE, RTC, AMP/off-domain leakage unfinished; add reviewed thermal fault/inhibit interface via #9 without MCU-only safety claim | Correct manufacturer pin mapping, power-off-fail-safe interface, low-voltage tests | OPEN |
| NET-001 | P1 | Physical HV and LV connectors and insulation not fixed | Manufacturer-referenced parts, pin1 match and creepage/clearance assessment | OPEN |
| BOM-001 | P1 | ORIX掲載短期/税仮定34,419円、TI EVM旧価格込み59,624.4円のシナリオは50k超、着地見積未完; [WORK-INT-027](2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md);  TI EVM税込25,205.4円キャッシュ=初回40kの63%、送料/設備前、6091国内価格独立確認未完; [WORK-INT-025](2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md);  EVM/模擬器等費用不明、LV治具/延期と段階総額比較待ち; [WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md);  STTH1R06U候補/C待ち、現行総額見積未成立; [WORK-INT-017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md);  Reviewed LT3751/DA2033 notorderready;newlowVIN ICs notqualifiedpairs;currentdomesticlandedstagedquote missing;#7; [WORK-INT-014](2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md) | Dated, reproducible itemized cost incl. shipping/tax/PCB/rework; initial ≤40k, reserve ≥10k | OPEN |
| SYS-002 | P0 | C-028 inventory scopedaccepted;Cdiff integral/conservativebound,node/time alignment,no double count,strictmargin;actualC/transfer/startup/discharge unknown;#6/#8; [WORK-INT-012](2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) | One real Cmin/Cmax, bounded tail energy, startup surplus, discharge time/faults and reviewed margins; #6/#8 | OPEN |
| PROTO-001 | P0 | D-043 DN1047/SUMIDA記載は205V適格一組や現行調達を保証せず、比較HOLD; [WORK-INT-034](2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md);  PLZ164Wは独立LV吸込借用調査のみ、別BAT源/校正/接地/実在/費用未完; [WORK-INT-029](2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md);  D-041設備能力/短期費用部分確認C待ち、実在/firmware/独立SYS負荷/精度未完; [WORK-INT-027](2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md);  D-040 6091調査HOLD/C待ち、設定/温度検出/設備/改版が非同等; [WORK-INT-025](2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md);  D-039 BQ25185EVMは製品BOM外評価HOLD、設定/改版/双方向設備/着地費待ち; [WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md);  SKU27351調達HOLD、管理DC/lot/着地費待ち; [WORK-INT-023](2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md);  LT8302部分資料追加のみ/実HV一組と着地BOM未完成; [WORK-INT-022](2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md);  CJ連続適格不足は既出/新HV一組なし、AO3400A未採用; [WORK-INT-018](2026-11-30-2205-JST-WORK-INT-018-cj5143-dedup-and-fet-conditions.md);  STTH1R06U候補は実波形/熱未検証、キャッシュ価格在庫は現行見積でない; [WORK-INT-017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md);  Current/thermalaccounting correction addsnoactualqualifiedpair/cellassembly/landedBOM;12/01designpackage missingphysicalevidence;#7; [WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) | Exact lamp/cell/magnetics/controller/capacitor/safety candidates, evidence holds, current costs/lead times and staged BOM | OPEN |

| THERM-001 | P0 | C-007 ratio proof accepted narrowly; MCU-only pullup/CE float not fail-inhibit; charge/load/HV residual independent paths required; #9; [WORK-INT-004](2026-11-23-2201-JST-WORK-INT-004-power-discharge-topology-integration.md) | Real cell/NTC error/hysteresis/fault budget, MCU-off state, charge and load cut paths, mode/pin/cost impacts; C review before schematic change | OPEN |

## Issue handling

For each dated verification log, update issue `State` to `IN REVIEW`, `BLOCKED`, `RESOLVED (scope)` only with grounded evidence; link dated log in the relevant row. Maintain prior claims when correcting, by describing superseding result. No result is considered `RESOLVED` solely because an ERC check returns zero violations.

## 2026-11-17 — integration triage (WORK-INT-001)

[Integrated review and adoption gates](2026-11-17-work-integration-001.md), baseline 0d83c2d0d551e0893aa1eced613a250ec6a12181. SYS-001 priority elevated P1→P0 for physical feasibility; no issue resolved. Latest Chat A quantitative screen remains PENDING REVIEW; no located new Chat B or Chat C package in examined branch/issues/PRs.

- HV-001A is already [GitHub Issue #2](https://github.com/mitsu32m/PROJECT-NIXIDORO/issues/2); no duplicate or formal claim.
- Prioritize proposed HV-004A lamp-current provenance/current budget alongside topology investigation. 16mA is an assumed load sum, not measured necessity.
- Proposed C-REVIEW-001: review 10:25 Chat A report plus integration; MAX668 full-temperature oscillator range is 222–278kHz at ROSC=200kΩ±1%, not the 0..85°C 225–275kHz table.
- Proposed SYS-001A: integrated mode contract; link PWR-001, PWR-002 and BAT-001. Adoption gates and exact bounded task outputs are in the report. No workflow/claim blocker stops this research.

## 2026-11-18 — current integration (supersedes 11/17 availability snapshot)

[WORK-INT-002](2026-11-18-work-integration-002.md) integrates C-REVIEW-001/002 and references newer A/B as unreviewed. No hardware issue closed. C-REVIEW-003 batch requested: B lamp/direct/DCM/startup and A ideal-tapped series; B 05:03 currents and ratio are not a consistent 16mA operating point. Existing #2/#4/#6 retained; new #7 PROTO-001 (B) and #8 PWR-002A (A). Research continues without formal Claim. Release locks do not prohibit design work.

## 2026-11-19 — current batch integration

[WORK-INT-003](2026-11-19-work-integration-003.md): C-003〜006 integrated; thermal contract is the new highest-impact decision. All physical issues remain OPEN; #9 defines a distinct PWR/CTRL/pack enforcement interface alongside #8 models and #7 parts. Source correction: battery-only TS absence is TI §6.4 functional-mode table p19, not Table 6-2. STM010 PDF body is 20mm; environment/attachment remain unresolved.

Next C batch should address oldest tapped/HV magnetics blockers (#2) rather than repeatedly rechecking generic NTC descriptions. New Work restricted passive-ratio proof is pending C review. User budget deadline 2027-01末; proposed 11/25 evidence, 12/01 design, 12/15 first-order decision checkpoints remain planning proposals.


## 2026-11-23 — Work batch integration / no issue closed

[WORK-INT-004](2026-11-23-2201-JST-WORK-INT-004-power-discharge-topology-integration.md): C-007〜024 scoped review integrated. Formal Claim unavailable/unasserted; historical pending count UNKNOWN. All hardware issues remain OPEN and release gates locked.
Existing Issues #2/#4/#6/#7/#8/#9/#10 cover this batch; no duplicate created. #10 LT8365 DC2838A multiplier explicitly mapped to HV-001 (alternative, not adopted).
Next evidence is actual component/controlled drawing, guaranteed timing/fault path and cost, not another qualitative sensitivity comparison. 11/25 evidence checkpoint remains a proposal. Pending B21:03 requires C review; Work arithmetic acceptance is separate.


## 2026-11-24 — Work OVP / magnetics integration

[WORK-INT-005](2026-11-24-1003-JST-WORK-INT-005-ovp-timing-and-magnetics-gates.md): C-025/026 integrated; B09:03 remains PENDING C REVIEW. C-025 reviewed oldB21:03/Work004 INFEASIBLE arithmetic; older pending-status statements above retain historical date only.
Correct delay polarity to TLV6700 input-rise tPLH29us NOM; no maximum/fail-off proof. Real candidate nodes remain alternative; hardware issues OPEN and release gates locked.
Existing #2/#6/#7 cover new outputs, no duplicate issue. Next: real stop-latch/chain/cap guarantee table, continuous magnetics/controller match and actual landed quote.11/25 evidence checkpoint and<=40k initial/10k reserve remain proposals/unproven.


## 2026-11-25 — C-027 and cutoff-energy integration

[WORK-INT-007](2026-11-25-0956-JST-WORK-INT-007-cutoff-energy-and-current-gates.md): B11/24 09:03 and Work005 timing correction now have C-027 scoped review; older pending statements are historical. A04:01 source/math partially checked by Work, remains pending C. No hardware issue closed or release gate opened.
#6/#7/#10 already cover this batch; no duplicate Issue. Next outputs must be actual circuit/cap-node energy/fault bounds and landed quotes, not repeated sensitivity only.11/25 evidence snapshot is notyet complete; budget notestablished; 12/01/12/15 remain proposed checkpoints.


## 2026-11-25 evening — WORK-INT-008

New lamp source differences and suffix-specific PCN evidence above are PENDING C REVIEW; all issues remain OPEN. Close HV-004 only after applicable manufacturer revision/lot and DC current/life/ballast evidence, not by choosing the more convenient table. No new Issue: existing #4/#7 cover this batch.


## 2026-11-27 — WORK-INT-012

C-028 now scoped-reviews A04:01/Work007; old pending entries are historical. New B13:02 and Work012 RS PDF/current/source correction remain pending C, as does Work008. No issue closed or gate unlocked. Existing #4/#6/#7 cover batch; no new Issue. Need actual stop/latch/Cdiff-node fault/timing inventory and RS150vs250uA applicability/lot/DC/landed quote.


## 2026-11-28 — WORK-INT-013

C-029 scopes lamp B reports/A1A/PCN and rejects reproducibility of Work012 RS150uA/95V claim. Work rawPDF local rendering matches0.25mA±10%, fingerprint saved; old150uA image observation retained but confirmed-part claim withdrawn. Need controlledrevision/lot/DC, not a presumed manufacturer change. New B LT3751/DA2033 and Work VCC4.75V table correction pending C. Existing #2/#4/#7 suffice, no issue closed or safety gate unlocked.


## 2026-11-28 evening — WORK-INT-014

C-030 scopes LT3751/DA2033 review and requiresVTRANS>=4.75V independently ofVCCbias. Work013 direct1S comparison corrected to unsupported investigation; actual5V minimum/startup/thermal still open. NewB21:03 lowVINscreen pendingC; nohardwareadoption. Existing#2/#4/#7 cover followup; noissueclosed. D-029/RSrawhash independentverification deferred.


## 2026-11-29 — WORK-INT-016

C-031 scopes Blinear/BlowVIN review. ActualSYS currentbalance supersedesold.624Aforbattery sizing,notaguaranteednewcurrent. Branchloss/charge/capreferenceplanes explicit. LM5155 andLT8301 researchalternatives only,LT8302 unresolved. Work.950Wexample pendingC;D-029/RSrawhash deferred. Existing#2/#4/#8 coverbatch,noduplicateIssue/noissueclosed.

