# Hermes adapter

Hermes 可用零 token 腳本排程。不要每條規則各建一個 cron；每天 2–3 個固定檢查點，一次判斷全部規則。

## 安裝

```bash
npx skills add royalskynet/Life-harness --agent hermes-agent
```

或手動複製 `skills/life-harness/` 到 `~/.hermes/skills/life/life-harness/`。使用者 state 放 `~/.life-harness/state.json`。

## 建議檢查點

訪談後把實際時間給使用者確認。Hermes 的 `--script` 只接受 `~/.hermes/scripts/` 下的腳本，所以先放 wrapper：

```bash
mkdir -p ~/.hermes/scripts ~/.life-harness
cp ~/.hermes/skills/life/life-harness/scripts/lh-hermes-check.py ~/.hermes/scripts/life-harness-check.py
```

範例（schedule 是 positional argument，不是 `--schedule` 旗標）：

```bash
hermes cron create '30 8 * * *' --no-agent   --script ~/.hermes/scripts/life-harness-check.py   --timezone Asia/Taipei --name life-harness-morning
hermes cron create '30 20 * * *' --no-agent   --script ~/.hermes/scripts/life-harness-check.py   --timezone Asia/Taipei --name life-harness-evening
```

wrapper 會呼叫 `lh.py decide --write`。`decide` 無提醒時 stdout 為空；Hermes `--no-agent` 空輸出不送訊息（本機 `hermes cron create --help` 實查）。

## 回報

使用者回 `done`、`deferred`、`skipped` 時：

```bash
python3 ~/.hermes/skills/life/life-harness/scripts/lh.py record ~/.life-harness/state.json <rule_id> done
```

數值紀錄：

```bash
python3 ~/.hermes/skills/life/life-harness/scripts/lh.py add-record ~/.life-harness/state.json sleep_hours 7.2
```
