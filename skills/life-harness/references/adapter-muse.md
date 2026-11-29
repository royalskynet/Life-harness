# Muse adapter

Muse 是主要交付對象，但 P0 前能力有未知數。先用最少排程；不能跑腳本時用純對話降級版。

## 安裝說法（P0 實測後定稿，2026-11-29）

> 幫我安裝一個 skill。步驟：先 `mkdir -p ~/workspace/skills`，再用 `curl -sL --max-time 90 https://codeload.github.com/royalskynet/Life-harness/tar.gz/refs/heads/main -o /tmp/lh.tar.gz` 下載，`tar -xzf /tmp/lh.tar.gz -C /tmp`，最後把 `/tmp/Life-harness-main/skills/life-harness/` 整個目錄移到 `~/workspace/skills/life-harness/`。之後我講到生活目標或生活規律時，照它的 SKILL.md 做。

注意：Muse VM 上 `git clone` 實測會 TLS 中斷，不要用；tarball、raw 單檔、GitHub API 都實測可用。抓不到時降級為貼 SKILL.md 全文，叫 Muse 存檔，再分批貼 references 與 scripts。

## P0 實測結果（2026-11-29，issue #1）

| 能力 | 結果 |
|---|---|
| `~/workspace/skills/` | 預設不存在，安裝前先 `mkdir -p` |
| Python | 3.12.3 可用 |
| 排程跑 Python 腳本 | 可，runonce 實測成功寫檔 |
| 無變化不通知 | best-effort 可，靠 task text 約束，無保證旗標 |
| 地點提醒 | 未測；需開 iPhone 背景定位權限並指定地點，v1 不做 |

排程 task text 範式：「執行 `python3 ~/workspace/skills/life-harness/scripts/lh.py decide ~/workspace/life-harness/state.json --write`，若有輸出就把提醒內容通知我；若無輸出，什麼都不要通知。」

## 排程原則

- 每天只建 2–3 個固定檢查點，不要每條規則一個排程。
- 建立前排成清單，請使用者一次確認；Muse 建立 schedule 是 sensitive action。
- task text 明寫：先跑 `python3 ~/workspace/skills/life-harness/scripts/lh.py decide ~/workspace/life-harness/state.json --write`；無輸出就只記錄、不通知（實測此約束有效但屬 best-effort）。
- Muse 沒有零 token `--no-agent` 或確定的 `[SILENT]` 旗標；靠「無新事不打擾」與 PROACTIVE_PREFERENCES 近似，不保證。
- 提醒只能回建立排程的 chat，不能轉 Messenger。

## user_goal

L1 里程碑經使用者同意後同步到 `user_goal.create`；變更用 `user_goal.update`。state.json 仍是唯一執行來源，Goals 分頁是可視化副本。

## 純對話降級版

若 P0 證明排程不能跑腳本：

1. 規則仍寫入 state.json，供查看與未來恢復。
2. 每個檢查點的 task text 直接寫明各條 cue、guard、action 與「無符合就不要通知」。
3. 回饋由對話記錄，隔次由 Muse 整理寫入 state.json。
4. 文件與回覆都要說明：降級版靠模型遵守 5.1 規則，保證比腳本弱。

## P0 探測指令

請 Muse 使用者貼：

> 幫我做 life-harness 能力探測，逐項回覆可或不可並附原始輸出：1) 列出 `~/workspace/skills/`；2) 回報 `python3 --version`；3) 試抓 https://github.com/royalskynet/Life-harness 的 `skills/life-harness/`；4) 建一個 5 分鐘後一次性排程，執行一支只寫 `~/workspace/lh-probe.txt` 的 Python 腳本；5) 建一個排程，task text 要求無變化就只記錄不通知；6) 試建一個靠近某地點時提醒。不要輸入任何私人資料。
