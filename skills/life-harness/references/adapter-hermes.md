# Hermes adapter

Hermes 可用零 token 腳本排程。不要每條規則各建一個 cron；每天 2–3 個固定檢查點，一次判斷全部規則。

## 安裝

```bash
npx skills add royalskynet/Life-harness --agent hermes-agent
```

或手動複製 `skills/life-harness/` 到 `~/.hermes/skills/life/life-harness/`。使用者 state 放 `~/.life-harness/state.json`。

## 建議檢查點

訪談後把實際時間給使用者確認。範例：

```bash
hermes cron create --no-agent --script \
  "python3 ~/.hermes/skills/life/life-harness/scripts/lh.py decide ~/.life-harness/state.json --write" \
  --schedule "30 8 * * *" --timezone "Asia/Taipei"
hermes cron create --no-agent --script \
  "python3 ~/.hermes/skills/life/life-harness/scripts/lh.py decide ~/.life-harness/state.json --write" \
  --schedule "30 20 * * *" --timezone "Asia/Taipei"
```

`decide` 無提醒時 stdout 為空；Hermes `--no-agent` 空輸出不送訊息。若實測仍送空訊息，改用 shell 包一層：有 stdout 才轉送。

## 回報

使用者回 `done`、`deferred`、`skipped` 時：

```bash
python3 ~/.hermes/skills/life/life-harness/scripts/lh.py record ~/.life-harness/state.json <rule_id> done
```

數值紀錄：

```bash
python3 ~/.hermes/skills/life/life-harness/scripts/lh.py add-record ~/.life-harness/state.json sleep_hours 7.2
```
