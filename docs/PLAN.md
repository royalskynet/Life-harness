# Life-harness 計畫書（v3）

日期：2026-11-29（台灣時間）　狀態：P1–P4 已實作並通過驗收；P0 已實測（issue #1：排程可跑腳本、tarball 安裝可、靜默 best-effort）；P5 正式試用待進行

v3 改了什麼：
1. 使用者就是 repo 擁有者本人，Muse 與 Hermes 都由本人操作；移除所有「需要別人配合」的依賴。
2. 試用提前：P0 當天開始量基線；只寫完一個領域就試用，其餘領域依試用結果再寫。
3. 指標改成「完成率＋成果相對基線的變化」；原本的回應率把「跳過」算成功，全部跳過也是 100%。
4. 加入規則畢業：做得穩的規則要退場，系統應該越用越小。
5. 法務領域 v1 暫緩。
6. 資料模型拆成定義（`state.json`）與事件（`events.jsonl`），統計一律從事件重算（3.4）。
7. 守衛型規則必須宣告資料來源；沒資料算「未知」，不算通過（3.5）。
8. 同一時間只有一個 agent 當主場，避免兩邊各發各的（第 1 節、5.1）。
9. 加入排程心跳，排程默默停掉時會被發現（5.1）。
10. 回報方式定成一個字；起步最多 3 條規則（5.2）。
11. 輪子卡補上 hermes-life-os 的複核結果，有三處與原卡不符（第 2 節）。

v2 改了什麼：加入四層目標拆解、四個生活領域包、Muse 封裝與安裝做法；Muse 改為主要交付對象。研究原文在 [research/](research/)。

## 1. 一句話

一個放在 GitHub 的 Agent Skill。使用者先講幾個人生大目標（例：健康、財務、法務、事業），skill 帶使用者拆成原則、里程碑、短期實驗，最後落到「情境 → 提醒 → 回饋」規則，交給 agent 的原生排程執行，再用每週與每季檢討修正整套東西。

主要使用情境：Meta Muse（手機 app，Muse 有自己的雲端電腦），在對話裡講一句話安裝。Hermes Agent 共用同一份 skill，兼作本機測試環境。兩個 agent 是同一個人在用。同一時間只有一個當主場：建排程、發提醒、存紀錄。另一個只裝 skill，不建排程。兩邊同時跑會讓每日上限失效，完成紀錄也對不上。預設主場是 Muse；開發期間 Hermes 只用假資料測試。要換主場就匯出再匯入。

## 2. 輪子卡

```
輪子：借鏡｜設定 Lethe044/hermes-life-os（tripwire、14 天實驗、週檢討的語法）＋ RAINDONGDRY/sleep-routine-coach（克制規則）；排程與目標用 agent 原生功能
深度：Full＋逆向（逆向對象：jacobwell/muse-skills，Muse 內建 72 份 playbook 的公開副本）
降級：gh search 第二批 10 組被限流未取得；Reddit 原帖多數只讀到彙整；Meta 官方 skill 撰寫文件未取得原文
術語：JITAI｜implementation intentions（if-then）｜GTD Horizons of Focus｜PARA 的 Area／Project｜tripwire（狀態守衛）
候選：hermes-life-os ★247 MIT 2026-11-26 ｜ seandavi/lifeos-template ★47 CC BY 4.0 ｜ sleep-routine-coach ★1 MIT ｜ okooo5km/life-coach-skill ★2 MIT
淘汰：hermes-life-os 不直接採用（只能跑在 Hermes，50 多個指令，存 SQLite，Muse 用不了）；
      danielmiessler/LifeOS ★20434（整套應用，不是 skill）；edrisranjbar/lifeos ★129（PHP＋MySQL 網頁）；
      tandem-gtd、obsidian-example-lifeos（無授權）；RUOK（AGPL）
官方：Hermes cron https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
      Muse 排程 https://meta.com/help/superintelligence/1484325780075655
      Agent Skills 規格 https://agentskills.io/specification
社群共識：系統死在維護成本；週檢討最常被跳過也最關鍵；提醒一多就變噪音
      https://news.ycombinator.com/item?id=10765634 ｜ https://garnet.md/blog/why-i-stopped-using-notion-life-os ｜ https://www.reddit.com/r/Habits/comments/1wo6id2/
警示：Muse 上三項能力仍是推測（排程跑腳本、不通知的方法、地點觸發）；jacobwell/muse-skills 無授權，只摘事實不複製
```

stars、授權、push 日期由 Devin 用 `gh api` 查；我另外重查了 hermes-life-os、jacobwell/muse-skills、career-ops、ai-job-search 四個，數字相符。其餘未逐一重查。

如果只需要 Hermes，直接裝 hermes-life-os 會比自己寫省事。本計畫不採用它，唯一理由是要在 Muse 上用。

2026-11-29 複核 hermes-life-os（讀的是 GitHub 網頁上的 README，分兩段讀完），與上面卡片有出入：

| 項目 | 卡片 | 網頁 README |
|---|---|---|
| 儲存 | SQLite | `~/.hermes/life-os/` 底下的 JSON 檔與 `memory.jsonl` |
| 星數 | ★247 | 191 |
| 規模 | 50 多個指令 | README 自列 27 個以上工具 |
| 執行環境 | 只能跑在 Hermes | pip 或 Docker 安裝，可接 Anthropic、OpenAI、OpenRouter、Ollama |
| `add_tripwire`、`start_experiment` | 已抽查存在 | 兩段都沒找到 |

哪一邊對：沒查清。網頁讀取是摘要式的，可能漏；卡片的數字來自 `gh api`。在用 `gh api` 重讀 raw README 之前，tripwire 與 14 天實驗的語法一律當成本專案自訂，設計不依賴它存在。

## 3. 四層模型

上三層給人看、也給 LLM 對照；最下層給腳本執行。

| 層 | 名稱 | 內容 | 上限 | 檢討 |
|---|---|---|---|---|
| L0 | 領域與原則 | 生活領域，每個領域一句理想狀態＋幾條原則（「當…就…」） | 4–7 個領域 | 每季重新打分（0–10）；原則在出事後立刻改 |
| L1 | 里程碑 | 12 週到 1 年、可量測的目標 | 每領域 ≤3 個 | 每月看進度，每季評分 |
| L2 | 專案與實驗 | 有終點的專案，或 14–30 天的實驗 | 同時進行 ≤3 個 | 每週 |
| L3 | 情境規則 | `cue → action`，每條綁回 L0、L1 或 L2 | 每日提醒合計 ≤5 則 | 腳本每日判定；每週回饋 |

出處：L0 的領域對應 PARA 的 Area 與 GTD 的 H2；原則寫法取自 Ray Dalio；L1 取個人 OKR 與 12 Week Year；L2 的實驗取 hermes-life-os 的 `start_experiment`。細節見 [research/A-goal-decomposition.md](research/A-goal-decomposition.md)。

### 3.1 兩種規則

| 型態 | 來自 | 寫法 | 例（虛構） |
|---|---|---|---|
| 推進型 | L1、L2 的目標 | 如果〈情境〉，就〈30 秒內能開始的第一步〉 | 平日 20:30 晚餐後，出門走 10 分鐘 |
| 守衛型（tripwire） | L0 的原則 | 當〈違反原則的狀態〉出現，提醒一句 | 連續 3 天睡眠紀錄低於 7 小時，提醒今晚 23:00 關螢幕 |

目標是「維持」而不是「達成」的領域（例如健康維持）用守衛型，不硬訂數字目標。依據：Ordóñez 等 2009「Goals Gone Wild」https://www.hbs.edu/faculty/Publication%20Files/09-083.pdf 。

### 3.2 一條 L3 規則的欄位

| 欄位 | 說明 |
|---|---|
| `id` | 不變的代號；改規則內容不換 id，紀錄才接得上 |
| `status` | `active`、`paused`、`graduated`、`retired` |
| `type` | `advance` 或 `tripwire` |
| `cue` | 時間窗、工作日或假日、使用者訊息、紀錄達到門檻、期限倒數 |
| `anchor` | 綁定的既有動作；同一個 anchor 只綁一條規則 |
| `action` | 30 秒內能開始的小動作 |
| `guard` | 不提醒的條件（已完成、靜音時段、額度用完） |
| `outcome` | 怎樣算做到、怎麼回報 |
| `source` | 守衛型必填：判定要用的紀錄欄位（見 3.5） |
| `ref` | 對應的 L0 原則、L1 里程碑或 L2 專案 |
| `area` | 所屬領域 |

### 3.3 拆解範例（虛構）

1. L0 健康：「平日精神夠用到晚上」。原則：平日睡眠不低於 7 小時。
2. L1：12 週內靜息心率降到 62。
3. L2：14 天實驗「晚餐後不坐沙發」。
4. L3：一條推進型（晚餐後走 10 分鐘）＋一條守衛型（連 3 天睡不滿 7 小時就提醒）。

### 3.4 資料模型

| 檔案 | 內容 | 誰能改 |
|---|---|---|
| `state.json` | L0–L3 的定義、上限設定、靜音時段 | 使用者同意後才寫入 |
| `events.jsonl` | 只增不改，一行一件事：提醒送出、回報、每日紀錄、排程心跳、規則變更 | 腳本 |

完成率、連續天數、降頻與畢業的判定，全部每次從 `events.jsonl` 重算，不另存衍生數字。理由：算錯可以重算；改規則不會毀掉歷史；匯出就是複製兩個檔。

### 3.5 守衛型規則的資料從哪來

v1 不接連接器，所以「連續 3 天睡眠低於 7 小時」這類規則沒有現成資料。不處理的話，守衛永遠不會響，卻看起來一切正常。

1. 每條守衛型規則用 `source` 指明要看哪個紀錄欄位。`validate` 會拒絕沒有 `source`、或 `source` 指向不存在欄位的規則。
2. v1 唯一的資料來源是晚間檢查點的每日紀錄：最多 3 個欄位，30 秒內答得完。欄位由啟用中的守衛型規則決定，沒有規則用到的欄位不問。
3. 沒資料不等於沒違反。連續 3 天沒有紀錄，該規則狀態是「未知」，週檢討要列出來。
4. 每日紀錄本身不佔提醒額度，但它是維護成本。守衛型規則同時啟用上限 3 條。

## 4. 四個領域包

每個領域一份 `references/domains/<領域>.md`，內容是拆解框架、情境範例、成果量法、邊界。只在使用者啟用該領域時才讀。完整研究見 [research/B-domains.md](research/B-domains.md)。

v3：v1 只寫健康一份。財務、事業等健康試用滿 2 週後再決定寫哪個。法務暫緩（見第 11 節第 6 點），下表與 4.1、4.2 的法務內容保留作日後參考。

| 領域 | 拆解框架 | 情境觸發例 | 量什麼 | 不做的事 |
|---|---|---|---|---|
| 健康 | FITT 原則、漸進超負荷、行為改變階段 | 晚餐後、連續幾天沒運動、睡眠低於門檻 | 做了幾次（領先）；體重、靜息心率（落後） | 胸痛、受傷、飲食失調跡象、失眠超過兩週 → 轉醫師或營養師 |
| 財務 | 50/30/20 當護欄、緊急預備金 3–6 個月、短中長期分桶 | 結帳後記一筆、月初分配預算、某類別超過門檻 | 記帳天數、儲蓄率（領先）；預備金月數、淨值（落後） | 報稅疑義、個股買賣、保險與遺產、債務協商 → 轉會計師或理財顧問 |
| 法務 | 期限倒推 | 期限前 14、7、1 天；收到文件後歸檔；與律師通話後記待辦 | 期限零漏失、文件齊全度 | 任何「該不該和解、怎麼解釋條文」→ 一律回「問你的律師」 |
| 事業 | 求職漏斗（投遞 → 面試 → 錄取）、現職每週成果紀錄、斜槓用小實驗驗證 | 週一訂本週三件成果、投遞後 7 天追蹤、每週五記成果 | 投遞數、訪談數（領先）；面試率、錄取（落後） | 勞資糾紛、競業條款 → 轉律師或勞工局；重大轉職只幫整理不下結論 |

斜槓與創業的評估沒有查到權威框架（Devin 標未查證），先用 L2 的 14–30 天實驗處理。

### 4.1 法務領域的資料限制

Muse 跑在雲端。公開討論指出，把案件內容輸入商用雲端 AI，可能使律師與當事人間的保密特權失效：
- https://www.americanbar.org/groups/litigation/resources/newsletters/intellectual-property/generative-ai-privilege-practical-lessons/
- https://www.aoshearman.com/en/insights/ao-shearman-on-tech/legal-privilege-in-the-age-of-ai-what-lawyers-and-clients-risk-in-the-pro

以上是美國法的討論。台灣法怎麼看：沒查。

所以法務領域包只存三樣：日期、自訂的代號標籤（例：「A 案補件」）、待辦是否完成。不存案情、策略、文件內容、對造姓名。SKILL.md 會在啟用法務領域時先講這條。

### 4.2 領域之間的衝突

| 狀況 | 規則 |
|---|---|
| 優先序 | 法務期限 ＞ 健康危險訊號 ＞ 財務門檻 ＞ 事業與健康的日常規律 |
| 每日上限 | 四個領域合計 5 則；法務期限提醒不佔額度，每案每天最多一則 |
| 搶同一時段 | 睡眠與法務期限不讓；事業與財務減量不減頻率 |
| 搶同一個 anchor | 第二條規則換別的 anchor |

## 5. 回饋

| 節奏 | 做什麼 | 誰做 |
|---|---|---|
| 每則提醒 | 記錄完成、延後、跳過、未回應 | 腳本 |
| 單則調整 | 連續 3 次未回應，間隔加倍；第 6 次停用並排進週檢討 | 腳本 |
| 畢業 | 一條規則連續 4 週完成率 ≥ 80%，改成每週抽查一次；抽查再連續 4 週做到就停用並記為「已養成」。之後紀錄顯示退步，由守衛型規則接手 | 腳本提議，使用者同意 |
| 每週（≤5 分鐘） | agent 先用紀錄填好本週摘要，使用者只回答 3 題：哪條有用、哪條煩、下週改什麼 | LLM＋使用者 |
| 每週稽核 | 列出 14 天沒動的 L2、沒有任何 L3 的 L1、被忽略的領域 | 腳本 |
| 每季 | 各領域重新打 0–10 分，調整 L0 與 L1 | LLM＋使用者 |

週檢討壓在 5 分鐘內，原因是它最常被跳過（HN 討論 https://news.ycombinator.com/item?id=10765634 ）。稽核借自 seandavi/lifeos-template 的 `/audit`。

所有對 L0–L3 的修改都要使用者同意才寫入。

### 5.1 寫死在腳本的規則

1. 每條規則每個時間窗最多一則未回應提醒，不追問。
2. 每日提醒上限 5 則，可改。
3. 靜音時段與「今天別吵我」優先於所有規則。
4. 安裝 skill 不建立排程、不存資料；訪談結束並同意後才建立。
5. 一次只啟用一個領域；用滿 2 週再開下一個。理由：維護成本是這類系統最常見的死因。
6. 時區、跨午夜、工作日、期限倒數由腳本算。
7. 畢業與停用分開記。畢業是成功退場，停用是規則沒用；兩者在週檢討裡的處理不同。
8. 單一主場：`state.json` 記錄主場是哪個 agent；`decide` 在非主場執行時輸出為空。
9. 心跳：每次檢查點執行都寫一筆。週檢討開頭先報「本週應跑幾次、實跑幾次」。使用者開啟對話時，距上次心跳超過 36 小時就先講排程可能停了。

畢業門檻（4 週、80%）是起始值，沒有文獻出處，試用後調整。

### 5.2 回報與起步

- 提醒併在檢查點發送：每天 2–3 個固定時點，一則訊息列出當下到期的規則並編號。每日上限 5 則算的是規則條數，不是訊息數。
- 回報用一個字：做、延、跳，前面加編號。下一個檢查點前沒回，記為未回應。
- 第一次訪談 15 分鐘內結束，最多產出 3 條 L3 規則。第一週 `validate` 不接受超過 3 條啟用中的規則。

## 6. 兩邊 agent 的能力

Muse 欄的依據是 playbook 逆向閱讀，見 [research/C-muse-packaging.md](research/C-muse-packaging.md)。沒有任何一項在真的 Muse 上實測過。

| 項目 | Hermes Agent（本機 v0.23.0） | Meta Muse |
|---|---|---|
| Skill 位置 | `~/.hermes/skills/<分類>/life-harness/` | `~/workspace/skills/life-harness/`（Muse 雲端電腦上）。`~/.config/muse/skills` 是另一個產品 Muse Code 的路徑 |
| 安裝 | `npx skills add <owner>/Life-harness --agent hermes-agent`，或手動複製 | 無官方安裝器。對話裡叫 Muse 把目錄抓下來放好；抓不到就貼 SKILL.md 全文 |
| 時間排程 | `hermes cron create`；`--no-agent --script` 可零 token | 對話建立；每次都是一次 agent 執行，沒有零 token 模式；建立排程要使用者授權 |
| 排程跑腳本 | 可 | **實測可**（2026-11-29 issue #1，runonce 成功執行 Python 寫檔） |
| 讀寫檔案 | 可 | 可，`~/workspace/` 持久（playbook 明載） |
| 不該發時不發 | 空輸出或 `[SILENT]` | 無旗標；task text 約束實測 best-effort 有效（issue #1），不保證每次靜默 |
| 目標介面 | 無 | `user_goal.create`／`get`／`update`，對應 app 的 Goals 分頁 |
| 外部資料 | 自己接 | 有現成連接器：Apple Health、Health Connect、Google 日曆與 Tasks、Plaid。Plaid 支不支援台灣的銀行：沒查 |
| 地點觸發 | 無 | 官方說明頁寫有「靠近某地點時提醒」；playbook 裡找不到對應指令。兩者不一致，要實測 |
| 提醒送到哪 | Telegram 等 | 只回到建立排程的那個對話；不能轉發到 Messenger |

## 7. 封裝

```
skills/life-harness/
  SKILL.md                    進入點；name: life-harness
  references/
    interview.md              訪談（一次一題；WOOP 把願望轉成 if-then）
    model.md                  四層模型與欄位
    feedback.md               第 5 節的規則
    domains/health.md  finance.md  legal.md  career.md
    adapter-hermes.md         Hermes 的排程指令
    adapter-muse.md           Muse 的排程說法、user_goal 用法、純對話降級版
    safety.md                 非專業建議聲明、轉介條件、資料查看與刪除
  scripts/lh.py               validate／decide／record／stats／audit／export／import
  templates/                  areas.md、state.json 範本；events.jsonl 首次寫入時建立
tests/test_lh.py
docs/PLAN.md  docs/research/
```

- frontmatter 只用規格內欄位：`name`、`description`、`license`、`metadata`。`metadata.hermes` 與 `metadata.includeInPrompt` 並存，沒有衝突。
- 腳本只用 Python 標準函式庫。機器讀的檔用 JSON。
- 使用者資料放 skill 目錄外：Hermes `~/.life-harness/`，Muse `~/workspace/life-harness/`。資料不進 repo。
- Muse 上 L1 里程碑同時寫進 `user_goal`，使用者在 app 的 Goals 分頁看得到。

給 Muse 的安裝說法（草稿，P0 實測後定稿）：

> 幫我安裝一個 skill：到 https://github.com/royalskynet/Life-harness 把 `skills/life-harness/` 整個目錄抓下來，放進 `~/workspace/skills/life-harness/`。之後我講到生活目標或生活規律時，照它的 SKILL.md 做。

Muse 能不能抓私有 repo：沒查到。repo 現在是 private，所以這句話目前多半行不通。見第 11 節第 1 點。

## 8. 階段與驗收

| 階段 | 做什麼 | 驗收（能失敗的檢查） |
|---|---|---|
| P0 探測＋基線 | 把 [P0-probe.md](P0-probe.md) 的探測指令貼給 Muse；Hermes 端驗 `--no-agent` 空輸出不發訊息。同一天選定領域的一個落後指標，開始每天記一筆，不建任何規則 | 第 6 節表格裡每個「推測」「未知」都改成「可」或「不可」並附 Muse 的原始回覆；Muse 不能跑腳本就啟用純對話降級版。基線到 P6 開始時至少有 10 天資料 |
| P1 規格 | SKILL.md、訪談、四層模型、範本 | 用一段虛構自述跑訪談，產出的 `state.json` 通過 `lh.py validate`，exit 0；超過每領域 3 個 L1、或守衛型規則沒有 `source` 時 validate 失敗 |
| P2 觸發與紀錄 | `decide`、`record`；Hermes adapter | `tests/test_lh.py` 涵蓋跨午夜、靜音、每日上限、期限倒數、已完成不再提醒、非主場輸出為空；把上限判斷改錯時測試失敗；刪掉衍生結果後從 `events.jsonl` 重算，數字相同 |
| P3 回饋 | 降頻、停用、畢業、`stats`、`audit`、週與季檢討流程 | 餵 6 次未回應的假紀錄，`decide` 輸出為空且 `audit` 列出該規則；餵連續 4 週完成率 80% 以上的假紀錄，`decide` 把該規則改成每週一次；餵 3 天沒有每日紀錄的假資料，守衛型規則狀態為「未知」且 `audit` 列出；餵缺心跳的假資料，`stats` 報出缺幾次 |
| P4 健康領域包 | 只寫健康一份 | 有框架、6 條以上情境範例、領先與落後指標、轉介條件 |
| P5 Muse | 照 P0 結果寫 adapter；接 `user_goal` | 在真的 Muse 上：安裝成功、建立一條規則、收到一次提醒、完成一次回報、Goals 分頁出現一個里程碑 |
| P6 試用 | 健康領域用 2 週 | 第 9 節指標 |
| P7 其餘領域 | 依 P6 的紀錄決定下一個領域；每寫完一份就試用 2 週再開下一個 | 同 P4；法務若恢復，另須通過「不含案情欄位」的 schema 檢查 |

P1–P4 在本機用 Hermes 就能驗完。P0 與 P5 由本人在 Muse 上做，不用等別人。

P1–P5 的時間盒是 2 週（起始值）。超過就先用純對話降級版開始 P6，腳本之後再補。

## 9. 成效指標

- 完成率＝完成 ÷ 已送出 ≥ 50%。這是主要的過程指標。
- 噪音率＝（跳過＋未回應）÷ 已送出。單條規則高於 50% 就排進週檢討。
- 成果：啟用領域的落後指標相對 P0 基線的變化，每 4 週看一次。12 週沒有動，改的是 L2 實驗或 L1 里程碑，不是加提醒。
- 每日實際提醒數不超過上限。
- 週檢討完成率 ≥ 75%（4 週做到 3 次）。
- 畢業規則數與停用規則數，分開計。

門檻是我訂的起始值，沒有文獻出處，試用後調整。

## 10. 風險

| 風險 | 處理 |
|---|---|
| Muse 排程不能跑腳本 | 純對話降級版：規則寫在 `adapter-muse.md`，由 Muse 的排程與記憶執行。5.1 的規則會變成「請模型遵守」，保證變弱，文件要寫明 |
| Muse 每次排程都花模型用量、也沒有不通知的旗標 | 把多條規則併成每天 2–3 個固定檢查點，一次判斷全部規則，不要每條規則各建一個排程 |
| 建立每個排程都要使用者按同意 | 同上，排程數壓到最少；訪談結束時一次列出要建哪幾個 |
| 蓋系統取代了改變本身 | 基線從 P0 當天開始量，不等程式寫完；P1–P5 有 2 週時間盒；成果指標看的是生活有沒有變，不是系統有沒有在跑 |
| 排程默默停掉，使用者以為一切正常 | 5.1 第 9 條的心跳 |
| 兩個 agent 各發各的 | 5.1 第 8 條的單一主場 |
| 守衛型規則沒資料，永遠不響 | 3.5 |
| 一次開四個領域，維護不動 | 5.1 第 5 條：一次一個領域 |
| 健康、財務、法務涉及專業判斷 | 每個領域檔有轉介條件；skill 只追蹤與提醒，不給診斷、投資或法律意見 |
| 資料敏感 | 存在使用者自己的 agent 空間；提供查看、匯出、刪除；法務依 4.1 只存日期與代號 |
| 逆向來源是第三方轉錄的 playbook，可能過期 | 一律以 P0 在真的 Muse 上的結果為準 |

## 11. 我先替你定的事（要改請說）

1. repo 目前維持 private。Muse 很可能抓不到私有 repo，所以 P5 之前要二選一：把 repo 公開，或改用「貼 SKILL.md 全文」安裝。我建議公開，因為內容只有通用架構、不含任何人的資料。公開是對外發布，要你說好我才會做。
2. Muse 是主要交付對象；開發與測試先在 Hermes 上做，因為本機能完整驗證。
3. 第一個領域先做健康。理由：現成資料來源最多，轉成提醒規則最直接，專業風險比法務與財務低。
4. v1 情境只做時間窗、工作日或假日、使用者訊息、紀錄門檻、期限倒數。地點觸發等 P0 實測結果。
5. v1 不接 Apple Health、Plaid 這類連接器，全部靠對話回報。試用後再決定接哪個。
6. 法務領域 v1 暫緩，期限提醒先放日曆。理由：它實質上只是期限倒數，日曆做得到；而「零漏失」要靠通知一定送達，Muse 的通知行為在 P0 之前都是推測。P0 證實排程與通知可靠後再評估。
7. P4 只寫健康領域包。其餘在試用後寫，理由同 5.1 第 5 條。

## 12. 需要你提供的

- 你要先啟用的領域（預設健康）、那個領域的 1–2 個大目標，以及一個每天量得到的落後指標。
- 把 [P0-probe.md](P0-probe.md) 的探測指令貼給 Muse，再把 Muse 的回覆傳回來。

## 13. 研究紀錄

| 檔案 | 內容 | 執行者 |
|---|---|---|
| [research/A-goal-decomposition.md](research/A-goal-decomposition.md) | 12 個拆解方法、17 個開源專案、8 條社群經驗 | Devin（swe-2-high） |
| [research/B-domains.md](research/B-domains.md) | 四個領域的工具、框架、情境範例、邊界 | Devin |
| [research/C-muse-packaging.md](research/C-muse-packaging.md) | Muse 安裝路徑、20 份 playbook 摘要、能力表、可攜性 | Devin |

三份都通過工單的驗收指令（章節齊全、連結數達標）。驗收只檢查結構與數量；內容正確性我只抽查了第 2 節列的四個 repo、hermes-life-os README 裡的 `add_tripwire` 與 `start_experiment`、Muse goals playbook 裡的 `user_goal`。其餘引用沒有逐條重查。
