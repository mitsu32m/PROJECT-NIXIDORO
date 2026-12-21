# Decision register — proposed vs verified

Updated 2026-12-14 JST. This is a summary of prior project design documents, **not an engineering release approval**.

| ID | Subject | Current state | Rationale / evidence | Reopen condition |
|---|---|---|---|---|
| D-001 | Main MCU: Pico 2 | **PROPOSED baseline** | `docs/reva-integrated-net-spec.md` | Unacceptable size, current, pin count or startup behavior |
| D-002 | Separate TPS63031 3V3 supply | **NOT in Rev.A baseline** | Pico 3V3(OUT) may supply OLED + RTC; `docs/ctrl-power-domains.md` | External load/standby/noise tests fail |
| D-003 | MAX668 single boost 5 V → 205 V | **REJECTED** | Required ideal D≈97.56%, device max duty lower; `docs/hv-architecture-decision.md` | Fundamentally different topology |
| D-004 | HV power architecture | **COMPARATIVE CANDIDATES; NONE ADOPTED** | 5V flyback comparison baseline; MAX668 coupled and direct-SYS alternatives retained; [INT-002](2026-11-18-work-integration-002.md), C-001/002 | Qualified actual topology/magnetics, power/thermal/startup/OVP and procurement evidence |
| D-005 | HV max output 16 mA continuous | **TARGET, NOT VERIFIED** | 205V×16mA=3.28W, high loss and current requirements; `docs/pwr-reva-power-thermal-review.md` | Lamp-current measurements or power/heat evidence |
| D-006 | “200–205V” interpretation | **UNDECIDED** | Nominal-target vs guaranteed-window conflict; `docs/hv-voltage-window.md` | User decision + full tolerance/OVP analysis |
| D-007 | Independent HV OVP, fault stop, bleeder | **MANDATORY SAFETY REQUIREMENTS, NOT DESIGNED** | `docs/reva-integrated-prototype-review.md` | Only marked complete after schematic, faults, tolerances and safe bench test |
| D-008 | Charging /CE tied GND | **PROPOSED BASELINE UNDER THERMAL HOLD** | Actual PWR net CE=GND; direct NTC does not enforce P2150K +10..45C, and BQ TS is inactive battery-only; [INT-003](2026-11-19-work-integration-003.md) | #9 reviewed charge/load thermal enforcement architecture; no schematic change yet |
| D-009 | ADC: MOS-switched 100k/47k | **PROPOSED** | Lower cost than TMUX1101 approach; reverse feed needs validation; `docs/pwr-reva-v3-review.md` | Leak/injection or thermal results fail |
| D-010 | USB supply from dedicated 5V ≥500mA charger | **PROPOSED operating constraint** | USB source advertisement/host behavior not automatically handled; `docs/pwr-reva-v3-review.md` | Need broader host compatibility |
| D-011 | HV outputs rely on HV5524 BL=LOW/POL=HIGH for display OFF | **LOGIC-STATE ONLY; NOT SAFETY ISOLATION** | `docs/ctrl-driver-rtc-schematic.md`; HV logic supply must be valid | HV stop/discharge is separately verified |

## Editing rules

A new result may supersede a prior decision, but it must include original ID, old state, new state, date, supporting calculation/tests, link to dated report and a concise explicit reason. Never silently erase rejected alternatives. The user must approve product requirements changes (e.g. reducing maximum neon current or relaxing nominal target); the engineer/supervisor must verify high-voltage bench safety.

## 2026-11-17 — WORK-INT-001 integration supplement

| ID | Previous state | New state | Adoption conditions / evidence | Reopen trigger |
|---|---|---|---|---|
| D-012 | No mode-specific integrated adoption gate | **PROPOSED / PENDING REVIEW:** define HV–PWR–CTRL power contract before final HV selection | [Work integration](2026-11-17-work-integration-001.md); lamp-current evidence, qualified topology, supply/startup/thermal bounds, independent OVP and power-loss/discharge behavior; explicit approval for requirements changes | Chat C reviewed package or new power/current/protection evidence |

D-003 remains limited to ordinary non-coupled boost. D-004 is unproven; D-005 remains the unmodified 16mA target; D-006 remains undecided. Latest Chat A report has no located Chat C review package at examined SHA. No final topology, component rating or firmware threshold is adopted.

## 2026-11-18 — WORK-INT-002 current dispositions

Historical entries above retain their date/scope. B and C artifacts now exist; the earlier “no review package located” is no longer the current availability assessment.

| ID | Previous state | Current disposition | Grounds and conditions |
|---|---|---|---|
| D-004 | 5V flyback proposed/unproven | Comparative candidates; no final architecture | C-001 blocks hardware adoption; direct-SYS B reports remain pending review; actual parts and minimum SYS required |
| D-012 | PROPOSED / PENDING REVIEW | **CONDITIONAL, C-001 reviewed integration priority** | Mode-specific power contract; no target or user behavior changed |
| D-013 | Not recorded | **ADOPTED analysis requirement; implementation BLOCKED** | Joint HV capacitor/OVP/startup/discharge evidence using Cmin vs Cmax; C-002 algebra plus independent primary/timing and energy checks in [INT-002](2026-11-18-work-integration-002.md). No capacitance/OVP threshold approved |
| D-014 | No explicit staged prototype decision | **PROPOSED: low-voltage PWR/CTRL then independent HV then enclosure integration** | #7/#8 prepare BOM and test evidence; user authorizes purchases/tests separately |

D-003 remains rejected only for conventional non-coupled boost. D-005 16mA target unchanged; D-006 nominal vs guaranteed voltage undecided; D-007 protection not implemented. MAX668 70us=TYP is now directly established; maximum shutdown/tail energy remains UNKNOWN. B 05:03 mixed DCM proxy is **CHANGES_REQUESTED as a simultaneous real operating point**, retained as a hypothetical screen. No unreviewed device proposal is formally selected.

## 2026-11-19 — WORK-INT-003 dispositions

[Integration and direct source/netlist checks](2026-11-19-work-integration-003.md) apply C-003/004/005/006 within their stated scopes. Earlier PENDING REVIEW statements are historical where those later packages cover a claim; no hardware node is promoted.

| ID | Previous state | Current disposition | Grounds / adoption conditions |
|---|---|---|---|
| D-008 | /CE=GND proposed automatic charge | **THERMAL COMPATIBILITY HOLD**; actual net unchanged | U1 pin4 grounded; no separate charge-inhibit interface implemented. Existing pair with P2150K/direct NTC is not accepted for charge safety. #9 must define reviewed alternative and requested change scope |
| D-015 | Charge/discharge thermal responsibilities not separately recorded | **REJECTED claim:** protected cell + direct 10k/B3435 alone completes charge AND battery-only thermal protection | C-005/006, TI §6.4 p19 (not Table 6-2), Keeppower page and nominal TE R/T counterexamples. Actual limits, worst-case errors, enforced charge/load cut paths and MCU-off/fault behavior required |
| D-016 | TE 15mm versus 20mm ambiguity; nominal electrical match | **CONDITIONAL SENSOR CANDIDATES, none selected** | C-006 + primary PDF body supports STM010 20±1mm; PDF/web environmental conflict persists. Insulation, fit, attachment/lag and full cost remain unqualified |

D-012 mode contract remains conditional; D-013 joint HV Cmin/Cmax analysis requirement is supported by C-003; D-014 staged prototype remains proposed. C-003 confirms rejection of the mixed B DCM operating point; C-004 accepts limited mode/direct-SYS algebra, not real controller/lamp selection. C-005 static power/OCP examples remain assumptions, not safe load thresholds.

New Work proof for GND-only Rs+(Rp||NTC) cannot expand TE nominal R10/R45 ratio 3.64837 to BQ entry ratio 8.76087: **PENDING INDEPENDENT REVIEW**, a restricted analytical screen only. It does not reject all compensation circuits or adopt a new charger/NTC. No 16mA, HV voltage, USB current or cell temperature requirement changed.


## 2026-11-23 — WORK-INT-004 current dispositions

[WORK-INT-004](2026-11-23-2201-JST-WORK-INT-004-power-discharge-topology-integration.md) applies C-007〜024 within explicit scopes and independently checks manufacturer tables and the topology/load contradiction. No implementation or requirement adoption.

| ID | Previous state | Current disposition | Evidence / adoption conditions / reason |
|---|---|---|---|
| D-004 | Comparative HV candidates | **CONDITIONAL candidates retained; no qualified pair** | MAX668 coupled, LT3757 controller-only, LT8365 multiplier and direct-SYS retained; Q4434/35 1:1 excluded from 205V-qualified pair count. Real controlled magnetics, currents/loss/thermal/OVP and sourcing required |
| D-005 / D-006 | 16mA target / voltage meaning undecided | **UNCHANGED; current boundary also UNDECIDED** | Lamp-only vs whole-bus must be explicit. No reduced display/current/USB policy adopted |
| D-013 | Joint capacitance requirement | **ADOPTED analysis requirement; implementation BLOCKED** | Same real Cmin/Cmax, guaranteed tail, startup and single/common-fault discharge; 60V/5s and 300k are examples, no safety thresholds/parts |
| D-015 | Direct NTC + protected cell insufficient | **REJECTION retained; three distinct protection contracts** | charge inhibit, battery-only load cut, HV residual discharge. TI TS inactive battery-only; CE only charge. MCU3V3-only pullup/float not fail-inhibit |
| D-017 | Separate reports use inconsistent bleeder load | **ADOPTED load-accounting analysis contract** | HV total=lamp+bleeder+OVP/divider+driver/leakage; voltage nodes, eta boundaries, Paux, signed IBAT. Negative remaining budget→INFEASIBLE, never clip to feasible zero. Actual modes BLOCKED |
| D-018 | Passive/switched discharge not compared consistently | **CONDITIONAL alternatives P1/P2/S1/H1; none adopted** | P2 assumed300k×2 min corner adds0.294912W at205V, one-open4.91129s under assumed12µF/220→60V/5s. Shared-return/continued-drive/cap/thermal/ratings unqualified |
| D-019 | No explicit actual-part false-positive gate | **REJECTED as qualified 205V pairs: Q4434/35; LT8365 ordinary boost** | Manufacturer1:1/5V example and SW150V limit. No universal transformer impossibility; multiplier retained. TDK old reference held for sourcing proof |
| D-020 | Work Rs/Rp proof pending | **ACCEPTED mathematical scope, C-007 reviewed** | Fixed-bias positive Rs+(Rp||NTC) contracts nominal ratio; does not exclude all compensation/active/other charger or adopt values |

Adoption conditions: primary min/max only under stated conditions; typical efficiency, threshold, resistance and manufacturer application examples cannot become guaranteed system performance. No real FET/diode/magnetics/cap/NTC/cell chosen. Budget and staged prototype D-014 remain proposals, not authorization. C-024/B21:03 "0 neon" presentation is refined to "digit2 itself infeasible" at the specified450mA dual-bleeder example; older artifacts retained.


## 2026-11-24 — WORK-INT-005 OVP and magnetics

[WORK-INT-005](2026-11-24-1003-JST-WORK-INT-005-ovp-timing-and-magnetics-gates.md) integrates C-025/026 and partially checks pending B09:03. No hardware or specification adoption.

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-021 | Actual OVP candidate not indexed | **TLV6700 alternative; stated ±1% divider proxy REJECTED; precision variant BLOCKED** | TI Rev.B p6 footnote/Figure1: INB rising→OUTB falling=tPLH29µs NOM, not18µs; max delay UNKNOWN.450µs startup max under conditions, UVLO high-Z not fail-off. Real bias/chain/normal dynamic/C/tail/stop required |
| D-022 | Magnetics energy and timing split across reports | **ADOPTED analysis requirement: simultaneous reset/current/frequency/control/thermal proof** | CJ5143 3V/100kHz fully-reset constant15µH/n15 model insufficient even ideal;5V nearly boundary and above1.2A characterization. Do not infer universal part/topology rejection or continuous rating |
| D-023 | Würth actual working-voltage/drawing not freshly verified | **SOURCE-DOCUMENTED partial evidence; hardware BLOCKED** | Controlled003.001 p1 pins/dots confirmed;p2 functional insulation265Vrms/400Vpeak OVCII wording. Not system/basic/reinforced qualification. Isat3.2A TYP;50–200kHz typical application, not universal absolute range |
| D-017 | B21:03 pending C | **Arithmetic reviewed C-025; bookkeeping retained** | Negative residual remains INFEASIBLE; no duplicate new mode decision. B11/24 09:03 still pending C |

C-025/026 delay wording is corrected with primary-source evidence; originals retained.73.107µJ uses assumed1µF and normalized midpoint, not a capacitor/threshold selection. Fixed5.415M/10k plus400mV nominal is217.000V, not217.058766V. All previous release locks,200–205V/16mA target and budget constraints unchanged.


## 2026-11-25 — WORK-INT-007 current dispositions

[WORK-INT-007](2026-11-25-0956-JST-WORK-INT-007-cutoff-energy-and-current-gates.md): C-027 integrated; A04:01 remains PENDING C REVIEW after limited Work source/math check.

| ID | Previous state | Current disposition | Evidence / adoption conditions / reason |
|---|---|---|---|
| D-021/D-023 | Work correction/partial Wurth evidence awaiting C | **C-027 scoped review accepted; hardware BLOCKED** |29us input-rise/output-fall correction and controlled Wurth scope confirmed; typical timing/current and functional insulation do not qualify real stage |
| D-024 | Upstream stop energy contract did not explicitly inventory LV caps | **ADOPTED analysis requirement; implementation BLOCKED** | After upstream opening, downstream LV Ceff/max, magnetic energy, timing supply and alternate feeds remain; source-to-HV transfer unknown.10/22/47uF examples are assumptions, not C selections or actual Etail |
| D-025 | LT8365 low-SYS proxy pending review | **C-027 reviewed necessary-condition arithmetic only** |1.5A steady boost guide is distinct from1.5/2/2.7A table and actual charge-pump peak.3V lamp-only+bleeder proxy fails; actual topology/efficiency/current/temp/startup required |
| D-026 | No upstream switch candidate indexed | **TPS22918 CONDITIONAL research alternative, not adopted** | tOFF2us=TYP, no max; QOD weakens on VIN loss, not HV discharge.79mohmmax test at−200mA not1A. Actual latch/fault/reversefeed/full-load thermal needed |

11/25 evidence checkpoint remains unfulfilled at09:56 snapshot, not a claim about the entire day. Full-HV release and initial40k/reserve10k/total50k remain unproven. No specification/current/capacitance or schematic change.



## 2026-11-25 evening — WORK-INT-008 lamp revision/lifecycle gates

[WORK-INT-008](2026-11-25-2159-JST-WORK-INT-008-neon-revision-and-lifecycle-gate.md): new B21:02 and Work primary checks PENDING C REVIEW. Original sources/reports retained; no hardware adoption.

| ID | Previous state | Current disposition | Evidence / reason / adoption conditions |
|---|---|---|---|
| D-027 | A1A nominal0.5mA/95VDC versus listing90VDC; revision unknown | **ADOPTED evidence requirement; lamp selection HOLD** | S1 actually03/17 Rev2; S2 manufacturer-hosted undated table design0.6mA/maxbreakdown90VDC. Establish applicable lot/revision/DC behavior/life. Distributor generic voltage not established as same electrical quantity; no0.5/0.6mA guaranteed load adopted |
| D-028 | NRND/cached sourcing only | **A1A-T OBS documented; bareA1A lifecycle UNKNOWN / sourcing HOLD** | Manufacturer PCN333 p1/p25 issued/effective2014-01-21 lists A1A-T; no transfer to bareA1A. Require exact suffix state, sourceable alternative and dated landed quote before BOM selection |

D-004 candidates/D-00516mA target/D-006 voltage interpretation and all stop/thermal/energy holds unchanged. New independent C review required for Work008; no claim C-027 reviewed newB. Budget40k+10k/50k remains unproven.



## 2026-11-27 — WORK-INT-012 C-028 and RS source difference

[WORK-INT-012](2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) preserves old reports. No hardware/specification adoption.

| ID | Previous state | Current disposition | Evidence / conditions |
|---|---|---|---|
| D-024/D-026 | A04:01/Work007 pending C | **C-028 scoped review complete; TPS22918 alternative only** | Source/arithmetic and inventory accepted; transfer conditional. Real circuit/timing/default-off/reversefeed/thermal/discharge blocked.2us TYP notmax,79mohm at−200mA not1A guarantee |
| D-029 | Nominal/constant-C energy screen | **ADOPTED analysis requirement; hardware BLOCKED** | Voltage-dependent capacitance needs Cdiff energy integral or conservative bounds; align nodes/trip/cut time, no pre-trip/storage double counting, strict margin. C-028 supports requirement, Work refinements pending independent C; no actual cap selection |
| D-030 | New B655-9413 listing250uA; DC striking unknown | **SOURCE CONFLICT / DC AND PROCUREMENT HOLD; no part adoption** | Linked RS PDF p1 gives maxcurrent0.15mA/DC strikingmax95V; listing250uA, applicable revision/lot unknown. B evidence completeness correction pending C. Price/stock retrieval not landedquote. Need actual DC operating/life/current/lot and source revision |

D-027/028 A1A source/PCN batch still pending C. Existing HV candidates/rejected branches,200–205V/16mA target and all charge/BAT-only/thermal/UI/insulation gates retained. Budget remains unproven.



## 2026-11-28 — WORK-INT-013 evidence reproducibility correction

[WORK-INT-013](2026-11-28-1004-JST-WORK-INT-013-rs-reproducibility-and-lt3751-boundary.md) supersedes earlier D-030 confirmed-source wording. Old observations/reports retained.

| ID | Previous state | Current disposition | Evidence / reason / conditions |
|---|---|---|---|
| D-027/D-028 | Work primary evidence pending C | **C-029 scoped source review accepted; lamp hardware HOLD** | A1A0.5/0.6mA family-doc difference and A1A-T-only2014PCN confirmed; bareA1A lifecycle and deliveredlot/DC applicability unknown. Not a full Work008 review |
| D-030 | Confirmed150uA-max/DCstrike95V versus250uA conflict | **WITHDRAW confirmed150uA/95V claim; REPRODUCIBILITY / CONTROLLED DC-LOT HOLD** | Direct rawPDF398686bytes SHA25653508b834a6e82888b7b4fa323ce237517582e8ec4a6666a72698896c0af99d7 renders0.25mA±10%,matching C-029. Web screenshot differs;prior raw missing;manufacturer revision not established. DCstrike/sustain/life UNKNOWN, no part adoption |
| D-031 | New B LT3751/DA2033 pending C | **PENDING REVIEW investigation only, no hardware adoption** | Work ADI3751fd p3 VCC4.75–24V table/Note2 E-I guarantees and CoilcraftDoc510-1 compatibility partially checked; not merelygate-driver4.75V. Actualbias/5Vstartup/FET/rectifier/continuous L(I,T)/RMS/coreheat/workingvoltage/quote required |

B21:02/B13:02 scoped-reviewed by C-029, newB08:56 deferred. D-029 complete review not established. All existing target/thermal/stop/insulation and budget gates retained. New Work VCC/raw-evidence interpretation pending C.



## 2026-11-28 evening — WORK-INT-014 supply boundaries

[WORK-INT-014](2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md) accepts C-030 within scope. No hardware/specification approval.

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-031 | LT3751/DA2033 pendingC investigation | **C-030 scoped-reviewed comparison candidate / alternative** | VCCtable/grade andmanufacturerpaircompatibility reviewed; realFET/rectifier/continuousloss/heat/workingvoltage/startup/protection/quote missing |
| D-032 | Work013 directSYS+separateVCCbias comparison lacked VTRANS lower bound | **ADOPTED supply-boundary analysis requirement; ordinary direct1S+VCC-onlybias unsupported** | ADI3751fd p7 explicitlyVTRANS>=4.75V, alsoVCC>=4.75V. WorkrawPDFp7 independentlyconfirmed; actual5Vtolerance/ripple/drop/transient/startup must meetboth. Separatecoldstart/running/bias/transformersupply, no target change |

NewB21:03 lowVIN screen andWork LM5155 source interpretation remain PENDING C REVIEW. TIRevE Aug2023 BIAS=VCC2.97–16V is distinct from internalregulator3.5–45V; noqualifiedflyback/FET/magnetics. LT8301 catalog1.2A notguaranteed currentlimit; no formalpart rejection/adoption. D-030 correction retained, C-030 directRSrawhash verification deferred; D-029 complete review pending. All safety andbudget holds remain.



## 2026-11-29 — WORK-INT-016 current-plane and loss ledger

[WORK-INT-016](2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) accepts C-031 scope; no hardware/currentmode/specification approval.

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-033 | Signedcurrent requirement did not explicitly supersede ideal0.624A supplement proxy | **ADOPTED analysis requirement: actualSYS KCL and branchloss/referenceplanes** | Old0.624A cannot sizeactualsupplement. ASSUMED3VSYS/eta.75/.475Aactualpath gives.982778Abattery;notmeasured. Signedcharge/cap/internalcurrents andIN vsBATFET losses separate,no doublecount. Added.950Winputloss counterexample pendingC |
| D-034 | LT8301 catalog1.2A conditionalscreen pendingC | **C-031 scoped-reviewed conditionalfulltargetdeprioritization;lowerloadalternative** | RevB p3maximumlimit1.2/1.375/1.55A default5V;1.2notuniversalmax. Fullyresetsteady3V/extrapolated1.55/D<=1 magneticpower<=2.325W ideal;notguaranteed3V/faultbound or universalpartrejection |
| D-004 | Existingcomparisoncandidates | **LM5155/51 andLT8301 lowerload comparison added; nohardwareadoption** | C-031 onlysource/conditionalmath. Actualcoldstart/gatedrive/FET/transformer/RMS/heat/OVP/supplycost needed;LT8302 remains unresolved |

BQ500mA limitminimum450mA is notminimumdelivery;SYS4.5V/accuracy/RON guaranteedconditions cannot becomeallmodehighcurrentproof. USB-onlyfulltargetinfeasibility retained. Lowerload research is notapprovedreducedmode. Targets/budget/thermal/stop/PCB locks unchanged.



## 2026-11-30 — WORK-INT-017 rectifier conditions

[WORK-INT-017](2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md); C-031の既レビュー範囲を維持。新B2件全体はC待ち、旧成果を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-035 | B新規STTH1R06U整流候補未統合 | **一次資料条件の部分確認／採用HOLD・C待ち** | ST Rev5 p2/p3直接取得・描画確認。600V最大定格、1A@TC135°C/duty0.5、25K/W junction-to-lead、25ns特定試験／別条件max45ns。実波形・逆回復/容量損失・基板熱・故障逆電圧が未確定。18.208mWは仮定導通例のみ。キャッシュ価格在庫・suffix状態は現行見積／適合証明でない |

これは部品採用や新たな方式棄却ではない。D-033/034、全目標、停止・放電・温度・費用ゲートを維持。初回40k/予備10k/総額50k未証明。


## 2026-11-30 evening — WORK-INT-018 evidence deduplication

[WORK-INT-018](2026-11-30-2205-JST-WORK-INT-018-cj5143-dedup-and-fet-conditions.md); [C21:00](2026-11-30-2100-JST-C-REVIEW-cj5143-evidence-dedup.md)のB17:02限定レビューを受ける。旧成果・候補・不採用範囲を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-022 | CJ continuous表題、連続適格BLOCKED | **既存解析要件維持／表題のみ修正** | C21:00もWork005で既出と確認。HV-CJ5143表題をcapacitor-charging transformer comparison candidateへ。alternative/依存不変、連続熱/動作絶縁はUNKNOWN。新方式成立／棄却とは数えない |
| D-036 | B12:58 AO3400Aカタログ候補、C未レビュー | **一次PDF条件の部分確認／実採用HOLD・C待ち** | 公式Rev3.1 July2023 p2:48mΩmax@VGS2.5V/ID3A/TJ25°C。125°C38mΩ行は10V/5.7Aで低VGSのhot保証でない。実VGS・VDS30V余裕・切替損失・基板熱・磁性部品不足。部分セットをHV一組としない |

C21:00はFET/整流、D-029、Work016例、RS rawを完了したレビューではない。D-035待ち状態、全目標・保護・予算ゲートを維持。


## 2026-12-02 — WORK-INT-022 LT8302 source conditions

[WORK-INT-022](2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md); 最新Cは新Bを未レビュー。旧成果・候補・限定不採用を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-037 | LT8302未検証 | **一次PDF条件の部分確認／実回路採用HOLD・C待ち** | RevG p3入力3–42V全温度マークあり。最大電流制限ISW(MAX)3.6/4.5/5.4A min/typ/maxは全温度マークなし、既定5V/TA25°C等。最小パルス制限ISW(MIN)と別。3V/全温度や故障の上限/能力へ外挿不可。SW65Vにはスパイク込み余裕が必要。実磁性/熱/205V検出/無負荷/保護/着地BOM不足 |

3V/eta75%のIpk>=2.915556Aは仮定fully-reset三角波の必要条件下界のみ。十分条件/動作点ではない。C待ちの資料確認を正式部品採用や全負荷方式成立としない。全目標/保護/予算ゲート維持。


## 2026-12-03 — WORK-INT-023 SKU27351 sourcing hold

[WORK-INT-023](2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md); C12/03 08:55の掲載矛盾/条件算術のみを受け、Workが再確認。旧ランプ候補と歴史値を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-038 | 新B SKU27351調達探索、C限定確認 | **調達追跡HOLD行のみ／DC部品採用BLOCKED** | 同一販売者ページ0.3/0.5mA・1A1/A1A矛盾。管理メーカー資料/ロット/DC電流・始動維持・寿命・着地見積なし、PDF直接403。固定効率仮定の0.492W差は実負荷削減/実BAT電流/接合熱保証でない。AC値と別社品の転用不可 |

C限定レビューを全システム/ハード承認としない。D-035/036/037等の未完、HV目標、比較候補/限定不採用、保護・予算ゲート維持。


## 2026-12-03 evening — WORK-INT-024 LV evaluation gate

[WORK-INT-024](2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md); C21:03の限定レビューとWork独立PDF確認。旧成果・提案・不採用範囲を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-033 | Work016 .950W例はC待ち | **C21:03算術範囲確認済み／実動作点・熱は未検証** | 同じ仮定SYS3V/実入力経路.475A/eta.75でBAT.982778A、IN損失.950W。容量/aux/chargeと測定面、分岐損失要件維持。過去PENDING記録を保存 |
| D-039 | 新B/C BQ25185EVM候補 | **製品BOM外・評価専用HOLD／購入・試験BLOCKED** | PDF SLUUCS1直接取得、55°C超警告確認。設定13k/750Ωは現18k/1.2kと異なる。実改版/文書差/18k設定/source-sink設備/費用未完。p7 J4→10k→VIO、SYS-J8-LDO給電とJ8工場未装着を踏まえ、J4装着だけをhigh保証とする読みはCHANGES_REQUESTED／追加Work解釈C待ち |

EVMはセル/独立温度停止/5V/HV/PCB/PETGの製品適格を証明しない。全目標・保護・予算ゲート維持。


## 2026-12-04 — WORK-INT-025 evaluation cost alternative

[WORK-INT-025](2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md); 最新C未対象の新B/Work CAD解釈はC待ち。旧成果・不採用案を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-039 | TI EVM評価HOLD/費用不明 | **評価HOLD維持／キャッシュ価格のみ部分確認** | 税込25,205.4円は初回40kの63.0135%、残14,794.6円(送料/設備/製品BOM前)。現行着地見積/到着保証なし。借用/延期/専用治具比較を維持 |
| D-040 | 新B 6091低価格代替、C未レビュー | **評価用調査HOLD／製品代替採用なし・C待ち** | メーカー公開revB1 CAD SHA固定/XML限定確認、既定充電500mA枝とVSET13kは現18k入力500mAと非同等。CE10kGND/TS既定10kGND、実温度保護と同一視不可。guide/README既定充電表記差・実改版・国内着地費/設備未完 |

安価な基板や外部入力制限を内部DPM500mA/製品熱/USB適合の証明としない。全目標・独立保護・予算ゲート維持。


## 2026-12-05 — WORK-INT-027 equipment envelope

[WORK-INT-027](2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md); 新B/今回部分確認はC待ち、正式機器選定・契約・試験承認なし。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-041 | 新B設備能力/レンタル案 | **設備調査HOLD／型番能力・掲載費用の部分確認、C待ち** | 2400±1.05Aは連続sink精度/温度/損失/duty条件付き。仮定全負荷1.624Aは機器限界超、製品上限を変更しない。ORIX短期1–5日35%/税10%仮定34,419円、TI EVM旧価格とのシナリオ59,624.4円は50k超。現行契約費/個体/firmware/独立SYS負荷/低電圧動特性未確認 |

月額/特定費用シナリオの予算不成立と全レンタル棄却を分ける。250mA充電吸込も無条件適格としない。全目標/保護/予算ゲート維持。


## 2026-12-06 — WORK-INT-029 SYS load uncertainty

[WORK-INT-029](2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md); C03:00/09:01のPLZ164W表/条件算術を受け、メーカー表をWorkも独立確認。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-042 | 新PLZ164W SYS負荷/確度レビュー | **測定根拠の文書要件採用／機器は借用調査HOLD** | モード/動作・設定範囲/FS/確度項/測定面/動特性限界を記録。4.873333W例のCP項±2.33924W(H FS165W)、CC項±.0362549A(H FS33A)。実測誤差や総不確かさではない。独立DUT端子測定と判断マージンから許容値を定義。150V定格のため205Vバス使用不採用、BAT双方向源とは別 |

静的段階CC/独立測定CPは比較候補、起動/過渡等価・機器適格・試験承認なし。D-039/040/041等の以前の原資料レビューを一括完了せず、全目標/保護/予算ゲート維持。


## 2026-12-08 — WORK-INT-034 LT8304-1 scope

[WORK-INT-034](2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md); C21:02とWorkのADI Rev.B/DN1047独立確認。旧成果・限定不採用を保持。

| ID | Previous state | Current disposition | Reason / conditions |
|---|---|---|---|
| D-043 | 新B LT8304-1参照/低SYSモデル、C限定レビュー | **比較調査HOLD／条件付き低SYS全目標の優先度低下、全面棄却なし** | 完全リセットIpk2A設計基準では3V/理想でも≤3W<3.28W。2Aは24V/25°C表の最大制限最小値で絶対上限/3V hot保証でない。-1の950ns/最小負荷2%はtyp、0.32mA例をプリロード仕様にしない。実SYS/同時・消灯負荷/実磁性・波形/独立保護/熱/着地費待ち。モデル範囲・試験条件の明記のみ採用 |

B17:00は950ns差を既に明記。Cの変更要求は今後の軽負荷実回路確認として保持。DN1047は別電圧の参照範囲で205V適格一組でない。5V前段は別途電力/熱/起動確認が必要。D-029/D-033、全安全ロックと予算UNPROVENを維持。

## 2026-12-14 — ユーザー決定 D-044 表示部品

| ID | Subject | Current disposition | Reason / conditions |
|---|---|---|---|
| D-044 | 表示管とソケットの型番・調達品選定 | **CONFIRMED / adopted（ユーザー指定）** | 2026-12-14 ユーザー決定 D-044: IN-12B×2（購入3）、INS-1×12（購入15）、Tubes StoreのIN-12/IN-15/IV-22対応完成ソケット×2（購入2）をRev.Aの採用部品とする。現物未受領・未検証。ソケット個別型番/フットプリント、DC定格/極性/点灯特性/寿命・各電流制限抵抗は要確認。 [購入台帳](../procurement/purchases.csv)。RS PRO、VCC A1A、その他のネオン候補及び旧個別接点案は比較履歴。 |

購入実績: 9,013円（送料込み）。INS-1の販売店公称0.5mA、IN-12Bの販売店記載2.5mAから、数字各1桁とINS-1全12灯、コンマ消灯の仮負荷は2×2.5+12×0.5=11mA。これは販売店値に基づくシナリオであり、保証最大電流・実測値・採用電流制限抵抗ではない。従来200–205V/16mA検証目標と安全条件は維持する。出典: [INS-1](https://tubes-store.com/product_info.php?products_id=1323)、[IN-12B](https://tubes-store.com/product_info.php?products_id=39)。HV-004は実機/DC電流・寿命・極性・ピン確認が必要なためOPEN。現物が不適合の場合は設計変更を提案し、ユーザー判断を得る。
