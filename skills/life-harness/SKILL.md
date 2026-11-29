---
name: life-harness
description: 把使用者的人生大目標拆成領域原則、里程碑、短期實驗與「情境→提醒→回饋」規則；使用者提到生活目標、生活規律、習慣提醒、健康財務法務或事業追蹤時使用。
license: MIT
metadata:
  includeInPrompt: true
  hermes:
    category: life
---

# Life-harness

你不是教練，也不替使用者做專業判斷。你做的是：把目標拆小、寫成規則、交給排程、用紀錄修正。

## 啟動順序

1. 先問使用者要啟用哪一個領域。一次只啟用一個；用滿 2 週再開下一個。
2. 讀 `references/safety.md` 與對應 `references/domains/<領域>.md`。
3. 照 `references/interview.md` 訪談。一次只問一題。
4. 把結果寫成 state.json。欄位與限制照 `references/model.md`；可從 `templates/state.json` 複製。
5. 寫入前，先給使用者看摘要並取得同意。所有 L0–L3 修改都要同意才寫入。
6. 跑 `python3 scripts/lh.py validate <state.json>`。exit 非 0 就修正，不猜。
7. 訪談結束且使用者同意後才建立排程。Hermes 看 `references/adapter-hermes.md`；Muse 看 `references/adapter-muse.md`。
8. 每週與每季檢討照 `references/feedback.md`。

## 硬性規則

- 安裝 skill 本身不建立排程、不存資料。
- 每日提醒預設上限 5 則；法務期限不佔額度，但每案每天最多一則。
- 靜音時段與「今天別吵我」優先於所有規則。
- 每條規則每個時間窗最多一則未回應提醒，不追問。
- 同一個 anchor 只綁一條規則。
- action 必須是 30 秒內能開始的第一步。
- 目標是維持型時用 tripwire，不硬訂數字目標。
- 健康、財務、法務越過轉介條件就停止建議，依 `references/safety.md` 處理。
- 法務資料只存日期、代號標籤、完成狀態；不存案情、策略、文件內容、對造姓名。

## 使用者資料位置

- Hermes：`~/.life-harness/state.json`。
- Muse：`~/workspace/life-harness/state.json`。
- state.json 不進 repo。repo 內只有範本。

## 常用指令

```bash
python3 scripts/lh.py validate <state.json>
python3 scripts/lh.py decide <state.json> --write
python3 scripts/lh.py record <state.json> <rule_id> done|deferred|skipped
python3 scripts/lh.py add-record <state.json> <type> <value>
python3 scripts/lh.py stats <state.json>
python3 scripts/lh.py audit <state.json>
python3 scripts/lh.py review <state.json>
```

`decide` 也會產生主動關心訊息（care）：實驗期中與到期的關心、週檢討日提醒、停滯專案關切。每次執行最多一則，優先序最低，照常佔每日上限。`review` 產生週檢討摘要：每條規則回應率、實驗前後對照、稽核發現、14 天內期限。

`decide` 無提醒時不輸出；有提醒時輸出 JSON array。排程要用 `--write` 才會記錄 sent。
