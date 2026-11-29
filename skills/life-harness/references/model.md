# 四層模型與 state.json

## 四層

- L0 領域與原則：4–7 個領域上限；每季重新打 0–10 分。原則寫「當…就…」。
- L1 里程碑：12 週到 1 年、可量測；每領域同時 active ≤3。
- L2 專案或實驗：有終點，或 14–30 天；全部領域合計 active ≤3。
- L3 情境規則：`cue → action`，每條綁回 L0、L1 或 L2；每日提醒合計預設 ≤5。

維持型領域用守衛型 tripwire，不硬訂達成型數字目標。

## L3 欄位

| 欄位 | 必填 | 說明 |
|---|---|---|
| `id` | 是 | 穩定、獨一、小寫 hyphen |
| `type` | 是 | `advance` 推進型或 `tripwire` 守衛型 |
| `area` | 是 | 對應 `areas[].id` |
| `cue` | 是 | 觸發條件，見下 |
| `anchor` | 是 | 既有動作；enabled 規則間不可重複 |
| `action` | 是 | 30 秒內能開始的小動作 |
| `guard` | 是 | `completed_today`、`once_per_day` 等抑制條件 |
| `outcome` | 是 | 怎樣算做到、怎麼回報 |
| `ref` | 是 | 對應原則、里程碑或專案 id |
| `enabled` | 否 | 預設 true |
| `priority` | 否 | 數字大者優先；法務期限建議 100 |

## cue 型態

- `time_window`：`start`、`end` 為 HH:MM，可跨午夜；`days` 可含 `weekday/workday/weekend/holiday/mon..sun/all`。`holiday` 由 `settings.holidays` 的 ISO 日期判定。
- `threshold`：`record_type`、`operator`、`value`、`consecutive_days`。用 `records[]` 判斷連續天數；缺少任何一天就中斷。
- `deadline`：`days`（例如 `[14,7,1,0]`）與可選 `area`。對 open deadline 倒數。
- `message`：`keywords`。使用者訊息含任一 keyword 才觸發。

## experiments（實驗前後對照）

`experiments[]`：`id`、`area`、`hypothesis`、`record_type`（對照用的數值紀錄）、`start`、`end`、`baseline_days`（預設 7）、`status`。active 的專案加實驗合計 ≤3。`review` 會算 baseline 平均（start 前 baseline_days 天）對 intervention 平均（start 到 end 或今天）與 delta。到期後 `audit` 標 `experiment_needs_evaluation`，直到評估並改 status。

## state.json 頂層

`version` 固定 1。`settings.review_weekday`（0=週一，預設 6=週日）決定週檢討 care 星期幾出現。頂層另有 `experiments`；`timezone` 用 IANA 名稱；`settings` 含 `max_daily_reminders`、`quiet_hours`、`mute_dates`、`holidays`；其餘是 `areas`、`milestones`、`projects`、`rules`、`records`、`events`、`deadlines`。

`records[]` 是領域資料：`date`、`type`、`value`、`source`。`events[]` 是提醒回饋：`ts`、`rule_id`、`action`；action 為 `sent/done/deferred/skipped/expired`。

## 法務資料限制

`deadlines[]` 中 `area: legal` 只允許：`id,area,label,date,status,created_at,completed_at,last_reminded_date`。多出任何欄位，validate 必須失敗。
