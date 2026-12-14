# PROJECT-NIXIDORO — Research Tech Tree

Status snapshot: **2026-12-14 JST**. Canonical data: [tech-tree.yaml](tech-tree.yaml).
Evidence: [WORK-INT-034](verification/2026-12-08-2201-JST-WORK-INT-034-lt8304-low-sys-and-light-load.md), [WORK-INT-029](verification/2026-12-06-1003-JST-WORK-INT-029-sys-load-accuracy-and-reference-planes.md), [WORK-INT-027](verification/2026-12-05-1004-JST-WORK-INT-027-instrument-envelope-and-rental-scope.md), [WORK-INT-025](verification/2026-12-04-1003-JST-WORK-INT-025-evaluation-cost-and-6091-boundaries.md), [WORK-INT-024](verification/2026-12-03-2204-JST-WORK-INT-024-lv-evm-settings-and-ce-supply.md), [WORK-INT-023](verification/2026-12-03-1003-JST-WORK-INT-023-neon-27351-sourcing-hold.md), [WORK-INT-022](verification/2026-12-02-2204-JST-WORK-INT-022-lt8302-table-boundary.md), [WORK-INT-018](verification/2026-11-30-2205-JST-WORK-INT-018-cj5143-dedup-and-fet-conditions.md), [WORK-INT-017](verification/2026-11-30-0956-JST-WORK-INT-017-rectifier-conditions-and-prototype-holds.md), [WORK-INT-016](verification/2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md), [WORK-INT-014](verification/2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md), [WORK-INT-013](verification/2026-11-28-1004-JST-WORK-INT-013-rs-reproducibility-and-lt3751-boundary.md), [WORK-INT-012](verification/2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md), [WORK-INT-008](verification/2026-11-25-2159-JST-WORK-INT-008-neon-revision-and-lifecycle-gate.md), [WORK-INT-007](verification/2026-11-25-0956-JST-WORK-INT-007-cutoff-energy-and-current-gates.md), [decisions](verification/decisions.md), [open issues](verification/open-issues.md).

Views below partition the canonical dependency edges. Repeated IDs denote the same node; all incoming prerequisites apply together, including MILE-02 parts A and B. Alternative nodes are candidates, not adopted hardware. Locked release gates do not prohibit research. No node count implies percentage complete or permission to buy/test/fabricate.

States: documented = artifact exists; in_progress = exit evidence incomplete; alternative = comparison candidate; rejected = rejected in stated scope; locked = release gate incomplete; verified = only a precisely passed scope. There are no newly verified hardware nodes.

## 1. Requirements and draft baseline

```mermaid
flowchart TB
  N_REQ_001["REQ-001 Requirements baseline documented (documented)"]
  N_NET_001["NET-001 Rev.A net spec proposed (documented)"]
  N_PWR_DR["PWR-DR PWR Rev.A schematic draft (documented)"]
  N_CTRL_DR["CTRL-DR CTRL schematic draft (documented)"]
  N_HV_DR["HV-DR HV logic/interface draft (documented)"]
  N_HV_OLD["HV-OLD MAX668 non-coupled single-inductor boost rejected (rejected)"]
  N_NET_001 --> N_CTRL_DR
  N_NET_001 --> N_HV_DR
  N_NET_001 --> N_HV_OLD
  N_NET_001 --> N_PWR_DR
  N_REQ_001 --> N_NET_001
  classDef documented fill:#18794e,color:#fff
  class N_CTRL_DR,N_HV_DR,N_NET_001,N_PWR_DR,N_REQ_001 documented
  classDef rejected fill:#991b1b,color:#fff
  class N_HV_OLD rejected
```

## 2. HV comparisons and voltage protection

```mermaid
flowchart TB
  N_HV_DR["HV-DR HV logic/interface draft (documented)"]
  N_HV_COUPLED["HV-COUPLED MAX668 coupled-inductor boost comparison candidate (alternative)"]
  N_HV_001["HV-001 Proven HV power stage or approved reduced-current alternative (in_progress)"]
  N_HV_002["HV-002 HV regulation tolerance and OVP window (in_progress)"]
  N_HV_003["HV-003 Independent OVP hard-off and discharge (locked)"]
  N_HV_004["HV-004 IN-12B and neon lamp current budget (in_progress)"]
  N_HV_DIRECT["HV-DIRECT Direct SYS HV controller and magnetics alternative (alternative)"]
  N_HV_001 --> N_HV_002
  N_HV_002 --> N_HV_003
  N_HV_DR --> N_HV_001
  N_HV_DR --> N_HV_004
  N_HV_DR --> N_HV_COUPLED
  N_HV_DR --> N_HV_DIRECT
  classDef documented fill:#18794e,color:#fff
  class N_HV_DR documented
  classDef in_progress fill:#a16207,color:#fff
  class N_HV_001,N_HV_002,N_HV_004 in_progress
  classDef locked fill:#475569,color:#fff
  class N_HV_003 locked
  classDef alternative fill:#2563eb,color:#fff
  class N_HV_COUPLED,N_HV_DIRECT alternative
```

## 3. Supply and operating modes

```mermaid
flowchart TB
  N_PWR_DR["PWR-DR PWR Rev.A schematic draft (documented)"]
  N_CTRL_DR["CTRL-DR CTRL schematic draft (documented)"]
  N_THERM_001["THERM-001 Charge and battery-only thermal enforcement interface (in_progress)"]
  N_HV_001["HV-001 Proven HV power stage or approved reduced-current alternative (in_progress)"]
  N_HV_004["HV-004 IN-12B and neon lamp current budget (in_progress)"]
  N_PWR_001["PWR-001 5V regulator power and thermal feasibility (in_progress)"]
  N_BAT_001["BAT-001 Protected cell and NTC specification (in_progress)"]
  N_PWR_002["PWR-002 Charger and battery-assist loss and thermal validation (in_progress)"]
  N_SYS_001["SYS-001 Mode-specific HV PWR CTRL power contract (in_progress)"]
  N_CTRL_DR --> N_THERM_001
  N_PWR_DR --> N_THERM_001
  N_THERM_001 --> N_BAT_001
  N_BAT_001 --> N_SYS_001
  N_HV_001 --> N_SYS_001
  N_HV_004 --> N_SYS_001
  N_PWR_001 --> N_SYS_001
  N_PWR_002 --> N_SYS_001
  N_PWR_DR --> N_BAT_001
  N_PWR_DR --> N_PWR_001
  N_PWR_DR --> N_PWR_002
  classDef documented fill:#18794e,color:#fff
  class N_PWR_DR,N_CTRL_DR documented
  classDef in_progress fill:#a16207,color:#fff
  class N_BAT_001,N_HV_001,N_HV_004,N_PWR_001,N_PWR_002,N_SYS_001,N_THERM_001 in_progress
```

## 4. Shared capacitor energy contract

```mermaid
flowchart TB
  N_HV_002["HV-002 HV regulation tolerance and OVP window (in_progress)"]
  N_HV_003["HV-003 Independent OVP hard-off and discharge (locked)"]
  N_PWR_001["PWR-001 5V regulator power and thermal feasibility (in_progress)"]
  N_HV_CUT_TPS["HV-CUT-TPS TPS22918 upstream cutoff comparison candidate (alternative)"]
  N_SYS_002["SYS-002 Joint HV capacitance OVP startup and discharge contract (in_progress)"]
  N_HV_002 --> N_SYS_002
  N_HV_003 --> N_HV_CUT_TPS
  N_HV_003 --> N_SYS_002
  N_PWR_001 --> N_SYS_002
  classDef in_progress fill:#a16207,color:#fff
  class N_HV_002,N_PWR_001,N_SYS_002 in_progress
  classDef locked fill:#475569,color:#fff
  class N_HV_003 locked
```

## 5. Physical interfaces and HV bench review

```mermaid
flowchart TB
  N_NET_001["NET-001 Rev.A net spec proposed (documented)"]
  N_HV_001["HV-001 Proven HV power stage or approved reduced-current alternative (in_progress)"]
  N_HV_003["HV-003 Independent OVP hard-off and discharge (locked)"]
  N_HV_004["HV-004 IN-12B and neon lamp current budget (in_progress)"]
  N_MILE_01["MILE-01 HV bench prototype safety review (locked)"]
  N_SYS_002["SYS-002 Joint HV capacitance OVP startup and discharge contract (in_progress)"]
  N_MECH_001["MECH-001 Physical HV interfaces insulation and enclosure thermal evidence (in_progress)"]
  N_HV_001 --> N_MILE_01
  N_HV_003 --> N_MILE_01
  N_HV_004 --> N_MILE_01
  N_MECH_001 --> N_MILE_01
  N_NET_001 --> N_MECH_001
  N_SYS_002 --> N_MILE_01
  classDef documented fill:#18794e,color:#fff
  class N_NET_001 documented
  classDef in_progress fill:#a16207,color:#fff
  class N_HV_001,N_HV_004,N_MECH_001,N_SYS_002 in_progress
  classDef locked fill:#475569,color:#fff
  class N_HV_003,N_MILE_01 locked
```

## 6. Integrated release prerequisites, part A

```mermaid
flowchart TB
  N_PWR_001["PWR-001 5V regulator power and thermal feasibility (in_progress)"]
  N_MILE_01["MILE-01 HV bench prototype safety review (locked)"]
  N_MILE_02["MILE-02 Integrated prototype approval (locked)"]
  N_PWR_002["PWR-002 Charger and battery-assist loss and thermal validation (in_progress)"]
  N_SYS_001["SYS-001 Mode-specific HV PWR CTRL power contract (in_progress)"]
  N_MILE_01 --> N_MILE_02
  N_PWR_001 --> N_MILE_02
  N_PWR_002 --> N_MILE_02
  N_SYS_001 --> N_MILE_02
  classDef in_progress fill:#a16207,color:#fff
  class N_PWR_001,N_PWR_002,N_SYS_001 in_progress
  classDef locked fill:#475569,color:#fff
  class N_MILE_01,N_MILE_02 locked
```

## 7. Integrated release prerequisites, part B and CTRL

```mermaid
flowchart TB
  N_CTRL_DR["CTRL-DR CTRL schematic draft (documented)"]
  N_BAT_001["BAT-001 Protected cell and NTC specification (in_progress)"]
  N_CTRL_001["CTRL-001 CTRL reverse-feed, HV gating and RTC (in_progress)"]
  N_MILE_02["MILE-02 Integrated prototype approval (locked)"]
  N_SYS_002["SYS-002 Joint HV capacitance OVP startup and discharge contract (in_progress)"]
  N_BAT_001 --> N_MILE_02
  N_CTRL_001 --> N_MILE_02
  N_CTRL_DR --> N_CTRL_001
  N_SYS_002 --> N_MILE_02
  classDef documented fill:#18794e,color:#fff
  class N_CTRL_DR documented
  classDef in_progress fill:#a16207,color:#fff
  class N_BAT_001,N_CTRL_001,N_SYS_002 in_progress
  classDef locked fill:#475569,color:#fff
  class N_MILE_02 locked
```

## 8. Parts, cost and manufacturing gate

```mermaid
flowchart TB
  N_NET_001["NET-001 Rev.A net spec proposed (documented)"]
  N_BOM_001["BOM-001 Fully costed parts list (in_progress)"]
  N_MILE_02["MILE-02 Integrated prototype approval (locked)"]
  N_MILE_03["MILE-03 PCB manufacturing release (locked)"]
  N_PROTO_001["PROTO-001 Traceable staged prototype BOM and sourcing (in_progress)"]
  N_BOM_001 --> N_MILE_03
  N_MILE_02 --> N_MILE_03
  N_NET_001 --> N_BOM_001
  N_NET_001 --> N_PROTO_001
  N_PROTO_001 --> N_BOM_001
  classDef documented fill:#18794e,color:#fff
  class N_NET_001 documented
  classDef in_progress fill:#a16207,color:#fff
  class N_BOM_001,N_PROTO_001 in_progress
  classDef locked fill:#475569,color:#fff
  class N_MILE_02,N_MILE_03 locked
```

## 9. Flyback sourcing and scoped rejection

```mermaid
flowchart TB
  N_HV_DR["HV-DR HV logic/interface draft (documented)"]
  N_HV_FLYBACK["HV-FLYBACK LT3757 controller with qualified HV magnetics candidate (alternative)"]
  N_HV_LT3751["HV-LT3751 LT3751 with DA2033 reviewed comparison candidate (alternative)"]
  N_HV_LM5155["HV-LM5155 LM5155 LM51551 low-VIN flyback comparison candidate (alternative)"]
  N_HV_LT8301["HV-LT8301 LT8301 lower-load comparison candidate (alternative)"]
  N_HV_Q44["HV-Q44 Q4434 Q4435 qualified 205V pair claim rejected (rejected)"]
  N_HV_DR --> N_HV_LM5155
  N_HV_DR --> N_HV_LT8301
  N_HV_DR --> N_HV_LT3751
  N_HV_DR --> N_HV_FLYBACK
  N_HV_FLYBACK --> N_HV_Q44
```

## 10. Multiplier and ordinary boost distinction

```mermaid
flowchart TB
  N_HV_DR["HV-DR HV logic/interface draft (documented)"]
  N_HV_MULT["HV-MULT LT8365 multiplier adaptation candidate (alternative)"]
  N_HV_LT8365_BOOST["HV-LT8365-BOOST LT8365 ordinary boost to 205V rejected (rejected)"]
  N_HV_DR --> N_HV_MULT
  N_HV_DR --> N_HV_LT8365_BOOST
```

## 11. Comparator and actual magnetic candidates

```mermaid
flowchart TB
  N_HV_002["HV-002 HV regulation tolerance and OVP window (in_progress)"]
  N_HV_OVP_TLV["HV-OVP-TLV TLV6700 precision OVP comparison candidate (alternative)"]
  N_HV_002 --> N_HV_OVP_TLV
```

```mermaid
flowchart TB
  N_HV_FLYBACK["HV-FLYBACK LT3757 controller with qualified HV magnetics candidate (alternative)"]
  N_HV_CJ5143["HV-CJ5143 CJ5143 capacitor-charging transformer comparison candidate (alternative)"]
  N_HV_WE839["HV-WE839 Wurth 750315839 continuous flyback comparison candidate (alternative)"]
  N_HV_FLYBACK --> N_HV_CJ5143
  N_HV_FLYBACK --> N_HV_WE839
```

## Current integration notes

[WORK-INT-016](verification/2026-11-29-2203-JST-WORK-INT-016-linear-path-and-current-ledger.md) integrates C-031: actualSYS signedKCL/referenceplane andbranchloss replaceoldideal.624Aforactualsupplement sizing;assumed.983Aexample isnotpredictedcurrent. BQnominal4.5V/limit/RON condition scope retained. LM5155/51 andLT8301 lowerload addedasalternatives only;LT8301fulltargetdeprioritized conditionally,LT8302unresolved.36nodes55edges,noreleaseunlock/nohardwareadoption,landedbudgetunproven;D-029/RSrawhash deferred.

[WORK-INT-014](verification/2026-11-28-2203-JST-WORK-INT-014-dual-supply-and-low-vin-gates.md) integrates C-030: LT3751/DA2033 becomes reviewed comparison alternative; bothVCC/VTRANS require4.75V minimum. Direct1S+separateVCCbias unsupported, regulatedrail minimum/startup/transient/continuousheat still unqualified. NewLM5155/LT830x exploration pendingC, nohardwareadoption; D-029/RSrawhash review deferred.34nodes/53edges, release locks retained andbudget unproven.

[WORK-INT-013](verification/2026-11-28-1004-JST-WORK-INT-013-rs-reproducibility-and-lt3751-boundary.md) supersedes Work012 confirmed RS150uA/95V wording: rawPDF hash/localrender shows250uA±10%,matching C-029; retrieval path mismatch/controlled revision and DC/lot HOLD. D-027/028 source scopes and lampB arithmetic now C-029 reviewed; no hardware approval. LT3751/DA2033 newB and Work VCCtable4.75V/grade correction pending C, no formal part/node adoption. All33 nodes/52 dependencies/states preserved, release locked; landed budget unknown. Older notes below retain historical scope.

[WORK-INT-012](verification/2026-11-27-2202-JST-WORK-INT-012-cutoff-review-and-rs-source-conflict.md) integrates C-028 scoped review of A04:01/Work007 and conditional energy bookkeeping. Actual stop/default-off/timing/Cdiff-node/transfer/fault proof missing; TPS22918 remains alternative. New RS655-9413 linkedPDF max0.15mA/DCstrike95V versus listing250uA creates an applicability HOLD; Work008/lamp B/newRS evidence pending C. No hardware candidate adopted/new node, all33 nodes/52 dependencies and release locks preserved; budget unproven.

[WORK-INT-008](verification/2026-11-25-2159-JST-WORK-INT-008-neon-revision-and-lifecycle-gate.md) adds A1A revision/DC current and exact-suffix lifecycle gates (D-027/D-028).03/17 Rev2 nominal0.5mA/95VDC differs from undated manufacturer design0.6mA/90VDC; no applicable lot established. PCN333 lists A1A-T obsolete2014, not bareA1A. New B/Work evidence pending C; all node states/dependencies unchanged. Landed budget/11/25 evidence incomplete at examined HEAD; no adoption/release.

[WORK-INT-007](verification/2026-11-25-0956-JST-WORK-INT-007-cutoff-energy-and-current-gates.md) integrates C-027 and partially checks still-pending A04:01. D-024 inventories downstream LV cap energy after upstream opening, magnetic storage, timing supply and alternate feeds with same actual HV Cmin/Cmax. TPS22918 candidate is alternative,2us is typical,no maximum, LV QOD weakens atVIN loss and is notHV discharge.
C-027 confirms Work005 timing/Wurth scope and B09:03 arithmetic. D-025 keeps LT8365 lowSYS proxy distinct from actual charge-pump SW current. No real topology/parts or safety gate qualified.11/25 09:56 evidence and landed budget remain incomplete; no hardware/spec change.


[WORK-INT-005](verification/2026-11-24-1003-JST-WORK-INT-005-ovp-timing-and-magnetics-gates.md) integrates C-025/026. TI p6 Figure1 correction: INB rising→OUTB falling=tPLH29us NOM, not18us;maximum stop unknown. Precision-divider arithmetic is not OVP proof; TLV candidate stays alternative.
CJ5143 1.2A is L characterization, not continuous rating. Würth003.001 pins/dots and functional-insulation wording partially verified;typ3.2A and50–200kHz typical application do not guarantee target. New candidate nodes are alternatives, no hardware verification/gate unlock.
B11/23 21:03 arithmetic subsequently reviewed by C-025. B11/24 09:03 subsequently reviewed by C-027 within arithmetic/source scope. All whole-system, temperature/thermal, actual lamp and budget holds below still apply.


[WORK-INT-004](verification/2026-11-23-2201-JST-WORK-INT-004-power-discharge-topology-integration.md) integrates C-007〜024 and independently checks manufacturer conditions. No hardware node verified or release gate unlocked.
D-017 canonical load accounting separates lamps/bleeder/OVP-divider/driver-leakage, consistent voltage nodes, overhead and signed BAT current. 16mA lamp/bus boundary remains undecided. Single330k and dual300k discharge are separate alternatives; negative budget means INFEASIBLE. Example dual bleeder/450mA cannot support two digits alone. No real lamp current, resistor, capacitor or mode adopted.
D-018 retains passive/switched/hybrid discharge alternatives with same actual Cmin/Cmax, tail, startup, common-return and no-power fault proof. D-019 records manufacturer1:1 false-positive sourcing and LT8365 ordinary-boost exclusion while retaining multiplier/controller candidates.
THERM-001 remains independent charge and battery-only load enforcement plus separate HV residual discharge. C-007 reviewed the restricted Rs/Rp ratio theorem only. B11/23 21:03 arithmetic was subsequently reviewed by C-025; no physical mode qualified.
Current landed budget UNKNOWN; initial40k/reserve10k/total50k unproven. Real drawings/MPNs/thermal/fault/quotes take priority over repeated hypothetical tables. Historical reports and rejected branches preserved. YAML/Mermaid IDs, states and all dependency edges must be validated before and after commit.








2026-11-30 D-035: STTH1R06Uの一次資料条件を部分確認。実採用HOLD／新B2件C待ち。25K/Wはjunction-to-lead、25nsは指定試験のみ。キャッシュ価格は現行見積でない。HV-001/PROTO-001/BOM-001の根拠を追加し、36ノード／55辺の状態・依存は変更なし。


2026-11-30 evening: C21:00の指摘によりHV-CJ5143表題をコンデンサ充電用トランスの比較候補へ訂正。連続適格不足はD-022/Work005既出、alternative・依存維持。AO3400AはPDF条件部分確認のみ／C待ち・実採用HOLD。36ノード／55辺の状態は変更なし。


2026-12-02 D-037: LT8302 RevG入力/電流制限の一次表条件を部分確認。新B/Work解釈はC待ち、実205V回路は未検証。正式候補ノード追加なし。HV-001/SYS-001/PROTO-001に根拠追加のみ、36ノード/55辺の状態・依存を維持。


2026-12-03 D-038: Jameco SKU27351の掲載矛盾をC/Work確認、調達追跡HOLD行のみ、DC採用なし。仮定負荷差を実削減としない。HV-004/SYS-001/PROTO-001/BOM-001根拠追加、36ノード/55辺の状態/依存を維持。


2026-12-03 evening D-039: BQ25185EVMは製品BOM外・評価専用HOLD。設定/実改版/双方向設備/費用未確認、J4 highのVIO/J8供給条件は追加C待ち。D-033の仮定.950W例はC21:03算術確認のみ。36ノード/55辺の状態/依存と安全ロックを維持。


2026-12-04 D-039/040: TI EVMキャッシュ費用を部分確認、6091公開CADの限定確認はC待ち・調査HOLD。安価な製品代替採用なし。SYS-001/PROTO-001/BOM-001根拠追加、36ノード/55辺の状態/依存維持。


2026-12-05 D-041: 設備能力/短期レンタル費用の部分確認のみ/C待ち・調査HOLD。計測器限界を製品仕様にしない。SYS-001/PROTO-001/BOM-001根拠追加、36ノード/55辺の状態/依存維持。


2026-12-06 D-042: PLZ164WのC限定レビューを統合、確度/FS/独立測定面の文書要件採用、借用調査HOLD。CP設定値だけで正確なSYS負荷・起動等価を証明しない。SYS-001/PWR-002/PROTO-001根拠追加、36ノード/55辺の状態/依存維持。


2026-12-08 D-043: LT8304-1は比較調査HOLD。2A/完全リセット3V必要条件不成立は普遍的不採用でない。-1最小on/最小負荷のtypと実最小SYS/消灯台帳を分け、実磁性/熱/独立保護/着地費待ち。HV-001/SYS-001/HV-DIRECT/PROTO-001根拠追加、36ノード/55辺の表題/状態/依存維持。

2026-12-14 D-044: IN-12B×2、INS-1×12、購入済み対応完成ソケット×2をユーザー設計採用。11mAは販売店値に基づく仮負荷。HV-004は実個体/DC/ピン/抵抗定格の確認を継続し、36ノード/55辺と状態・安全ゲートを維持。[決定記録](verification/decisions.md#2026-12-14--ユーザー決定-d-044-表示部品)。
