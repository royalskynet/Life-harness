# Life-harness 計畫書

日期：2026-11-29（台灣時間）　狀態：只有計畫，尚未實作

## 1. 一句話

一個 Agent Skill。使用者先講清楚想要的生活規律與理想狀態，skill 把它轉成「情境 → 提醒 → 回饋」三段規則，交給 agent 的原生排程執行，再用回饋修正整套規則。Meta Muse 與 Hermes Agent 共用同一份 skill。

## 2. 輪子卡

```
輪子：借鏡｜設定 RAINDONGDRY/sleep-routine-coach（同形狀的 skill，只做睡眠；排程用兩邊 agent 原生功能）
深度：Standard　降級：HN 無相關討論；Reddit 兩串只讀到搜尋摘要，一串讀到全文
術語：JITAI（just-in-time adaptive intervention）｜implementation intentions（if-then 計畫）｜Fogg B=MAP
候選：sleep-routine-coach ★1 MIT 2026-07 ｜ okooo5km/life-coach-skill ★2 MIT ｜ SongMarco/hermes-life-coach-agent ★1 MIT
淘汰：hermes-life-coach-agent（固定時間 cron，沒有回饋調整，只能裝成 Hermes profile）；
      peiyaoh/time-fit（要 MongoDB＋Fitbit，研究用框架）；zfzhe/fogg-habit-agent（LangChain 獨立程式，無授權）；
      puyuan-yang-ai/habit-agent ★201（其實是 React 習慣記錄網頁，無授權）
官方：Hermes cron https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
      Muse 排程 https://meta.com/help/superintelligence/1484325780075655
社群共識：提醒一多就被當背景噪音；有效的做法是綁在既有動作上、把提醒寫成 30 秒內能做完的第一步
      https://www.reddit.com/r/Habits/comments/1wo6id2/ （全文）
      https://reddit.com/r/ADHD/comments/1wcp2v7/ （只讀到摘要）
警示：三個候選採用量都很低（★1–2），品質未知，所以只借設計不當依賴
```

查詢方式：`gh search repos` 9 組關鍵字（每組取前 6）、TinyFish 網搜 4 次、讀 8 個 repo 頁與 3 份官方文件。沒查：npm／PyPI 套件、ClawHub 與 Agensi 市集。

## 3. 研究依據

| 來源 | 拿來用的部分 |
|---|---|
| Nahum-Shani & Murphy 2026，Annual Review of Psychology，JITAI 回顧 https://www.annualreviews.org/content/journals/10.1146/annurev-psych-121024-044244 | 規則的五個欄位：決策點、情境變數、介入選項、決策規則、近端成果 |
| Haag 等 2025，CHI，「The last JITAI?」https://dl.acm.org/doi/abs/10.1145/3706598.3713307 | LLM 可以負責產生當下的介入內容；本計畫只讓 LLM 寫措辭與做週檢討 |
| Gollwitzer 的 implementation intentions（本次未重查原文） | 每條規律寫成「如果〈情境〉，就〈一個小動作〉」 |
| Fogg B=MAP（本次未重查原文） | 被忽略時先縮小動作或換提示時機，不加強催促 |
| sleep-routine-coach README | 每階段最多一則未回應提醒；連續被忽略自動降頻；安裝不建立排程；時間計算交給腳本 |
| life-coach-skill README | 訪談用 WOOP；一次只問一題；有危機訊號轉介真人 |

## 4. 兩邊 agent 的現況

| 項目 | Hermes Agent（本機 v0.23.0，已查 `hermes cron create --help`） | Meta Muse（只查文件，未實測） |
|---|---|---|
| Skill 位置 | `~/.hermes/skills/<分類>/<名稱>/SKILL.md` | `~/workspace/skills/<名稱>/SKILL.md`（來源是 microsoft/apm issue #3109 引述 runtime 文件；另有第三方說 `~/.config/muse/skills`） |
| 時間觸發 | `hermes cron create`，支援 cron 語法、`--timezone`、`--skill` | 對話建立一次性或週期任務，跑在雲端機器上 |
| 地點觸發 | 無原生功能 | 原生支援「靠近某地點時提醒」 |
| 零 token 檢查 | `--no-agent --script`：腳本輸出原樣送出，空輸出就不發訊息 | 未知，P0 要驗 |
| 不該發時靜默 | 回覆含 `[SILENT]` 就不送 | 設計文件說只在有新內容時通知，細節未知 |
| 送達 | `--deliver telegram` 等 | 送到與 Muse 的對話 |
| 跨次狀態 | 檔案＋`hermes cron notepad` | 檔案＋記憶功能，能否給排程任務讀寫未知 |

## 5. 設計

### 5.1 三層

```
規格層   ideal-state.md（理想狀態、目標）＋ routines.json（規律清單）
           │  訪談產生，使用者確認後才生效
觸發層   決策腳本在每個決策點讀規格＋最近紀錄，判斷要不要提醒
           │  Hermes：cron 無 LLM 腳本　Muse：原生週期任務／地點提醒
提醒層   一則訊息，內容是 30 秒內能做的第一步，附「完成／延後／跳過／關掉」
           │
回饋層   每次結果記進 events.jsonl
           ├ 單則：連續被忽略就降頻、換時機或縮小動作
           └ 整體：每週檢討對照 ideal-state，提出規格修改，使用者同意才改
```

「回饋整體」的意思：回饋改的是規格層那份清單，不只調單一提醒的時間。

### 5.2 一條規律的欄位（對應 JITAI 五件事）

| 欄位 | 說明 | 例 |
|---|---|---|
| `cue` | 情境：時間窗、工作日或假日、使用者訊息（如「晚安」）、地點（限 Muse） | 工作日 22:30–23:00 |
| `anchor` | 綁定的既有動作 | 手機插上充電 |
| `action` | 30 秒內能開始的小動作 | 關掉電腦螢幕 |
| `guard` | 不提醒的條件 | 今天已回報完成；靜音時段；今日額度用完 |
| `outcome` | 怎樣算做到、怎麼回報 | 回「晚安」即記錄 |
| `goal_ref` | 對應 ideal-state 的哪一條 | 「平日 23:30 前睡」 |

### 5.3 固定規則（寫進腳本，不交給模型判斷）

1. 每條規律每個時間窗最多一則未回應提醒，不追問。
2. 全部規律合計每日提醒上限，預設 5 則，使用者可改。
3. 同一規律連續 3 次未回應：提醒間隔加倍；第 6 次停用並排進週檢討。
4. 靜音時段與「今天別吵我」優先於所有規則。
5. 安裝 skill 不建立任何排程、不存任何資料；訪談結束並得到同意才建立。
6. 時區、跨午夜、工作日判斷由腳本算（Hermes 已有 `tw-workday` skill 可接）。

### 5.4 分工

| 工作 | 誰做 |
|---|---|
| 訪談、把願望轉成 if-then、提醒措辭、週檢討的解讀與建議 | LLM（照 SKILL.md） |
| 要不要提醒、額度、降頻、紀錄、統計 | Python 標準函式庫腳本，無第三方依賴 |
| 排程與送達 | agent 原生功能 |

### 5.5 repo 結構（預定）

```
skills/life-harness/
  SKILL.md                    進入點：何時用、流程、邊界
  references/
    interview.md              訪談流程（WOOP、一次一題）
    rule-schema.md            routines.json 欄位
    feedback-protocol.md      單則與每週回饋規則
    adapter-hermes.md         Hermes 排程建立指令
    adapter-muse.md           Muse 排程建立說法
    safety.md                 非醫療聲明、危機轉介、資料刪除
  scripts/lh.py               decide／record／stats 三個子指令
  templates/                  ideal-state.md、routines.json 範本
tests/test_lh.py
docs/PLAN.md
```

使用者資料放 skill 目錄外：Hermes `~/.life-harness/`，Muse `~/workspace/life-harness/`。資料不進 repo。

## 6. 階段與驗收

| 階段 | 做什麼 | 驗收（能失敗的檢查） |
|---|---|---|
| P0 查未知 | Muse：skill 實際路徑、週期任務能否執行 skill 腳本與讀寫檔案。Hermes：`--no-agent` 空輸出是否真的不發訊息、本機已設定哪個送達管道。讀 sleep-routine-coach 的 `scripts/` 原始碼，決定是改用還是只借設計 | 每一項寫下「可／不可」與證據；Muse 不能跑腳本就把 P4 改成純對話版 |
| P1 規格 | SKILL.md、訪談流程、欄位定義、範本 | 用一段假的使用者自述跑訪談，產出的 `routines.json` 通過 `lh.py validate`，exit 0 |
| P2 觸發＋紀錄 | `lh.py decide`／`record`；Hermes 排程建立說明 | `tests/test_lh.py` 涵蓋跨午夜、靜音時段、每日上限、已完成不再提醒；把上限判斷改錯時測試會失敗 |
| P3 回饋 | 降頻與停用、`lh.py stats`、週檢討流程 | 餵 6 次未回應的假紀錄，`decide` 輸出為空且 `stats` 列出該規律待檢討 |
| P4 Muse | 照 P0 結果寫 adapter | 在 Muse 上建一條規律，收到一次提醒並完成一次回報 |
| P5 試用 | 使用者自己用 2 週 | 見第 7 節指標 |

P1–P3 只需要 Hermes，可以在本機全部驗完。P4 需要一個可用的 Muse 帳號。

## 7. 成效指標（P5 用）

- 提醒回應率（完成＋延後＋跳過）÷ 已送出，目標 ≥ 60%。
- 每日實際提醒數不超過上限。
- 每條規律的達成率對照使用者在訪談訂的目標。
- 2 週後仍啟用的規律數 ÷ 初始規律數。

門檻是我訂的起始值，沒有文獻出處，試用後調整。

## 8. 風險

| 風險 | 處理 |
|---|---|
| Muse 排程任務不能跑腳本或讀檔 | 改成純對話版：規則寫在 SKILL.md，由 Muse 的排程任務與記憶執行；固定規則的保證會變弱，文件要寫明 |
| Muse skill 路徑有兩種說法 | P0 實測，以實測為準 |
| 提醒被忽略變成噪音 | 5.3 的上限與降頻 |
| 涉及睡眠、情緒、健康 | 明寫不是醫療工具；出現危機訊號時轉介真人，不繼續教練 |
| 生活紀錄是個資 | 只存本機或使用者自己的 agent 空間；提供查看、匯出、刪除指令；不送外部服務 |
| 地點情境只有 Muse 有 | v1 的 Hermes 版只做時間與訊息觸發 |

## 9. 我先替你定的事（要改請說）

1. repo 先設為 private。要公開時另外確認，並先檢查不含個人資料。
2. v1 情境只做三種：時間窗、工作日或假日、使用者訊息。行事曆、穿戴裝置、手機狀態留到試用後再決定。
3. 先做 Hermes，再做 Muse。理由：Hermes 在本機可完整驗證，Muse 的能力有三項未知。
4. 機器讀的檔用 JSON，不用 YAML，因為 Python 標準函式庫沒有 YAML。

## 10. 需要你提供的

- 開始 P1 訪談時，你想先納入的 2–3 條生活規律。
- 一個可操作的 Muse 帳號，P0 與 P4 要用。本機沒有 Muse（已查 `which muse` 與 `~/.muse*`）。
