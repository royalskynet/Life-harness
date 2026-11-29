# A：大目標拆解成短期目標與原則——方法論與現成專案

日期：2026-11-29。所有 stars、授權、最後 push 日期以 `gh api repos/<owner>/<repo>` 實查為準（2026-11-29 查詢）。

## 方法論

每項寫：定義／層級／檢討週期／適合與不適合／來源。

1. **GTD Horizons of Focus（David Allen）**——把工作切成六個「海拔」：Ground 行動、H1 專案、H2 責任領域、H3 一到兩年目標、H4 三到五年願景、H5 目的與原則。Ground 與 H1 每週檢討（weekly review），越高層越久檢討一次。適合：承諾很多、需要全景的人。不適合：只想管一兩個習慣的人，維護成本高。來源：https://gettingthingsdone.com/2011/01/the-6-horizons-of-focus/
2. **個人 OKR**——Objective 一句定性方向，配 3–5 個可量測的 Key Results，一季一循環。檢討週期：季末評分＋每週對進度。適合：想要可量測里程碑的人。不適合：目標是「維持」而非「達成」的領域（如健康維持），KR 強行量化會變假指標。來源：https://www.whatmatters.com/faqs/okr-meaning-definition-example；社群實況見 https://news.ycombinator.com/item?id=25613187
3. **PARA（Tiago Forte）**——資訊與承諾分四類：Projects（有終點的成果）、Areas（無終點、要維持標準的責任領域）、Resources、Archives。檢討週期：作者建議每月或每季對照 Areas 看要不要開新 Project。適合：檔案與任務混在一起的人；Area 對應「原則／維持型目標」這一層的概念最乾淨。不適合：它管的是「東西放哪」，不產生提醒。來源：https://fortelabs.com/blog/para/
4. **Wheel of Life**——把人生切成 6–10 個領域，各打 0–10 分，看哪裡凹陷。檢討週期：每月或每季重新評分。適合：剛開始、不知道優先順序的人，一頁就做完。不適合：它只做診斷不產生行動，打完分要接別的方法。佐證：hermes-life-os 內建 `log_life_wheel` 指令（https://github.com/Lethe044/hermes-life-os）；方法介紹 https://positivepsychology.com/wheel-of-life/（反爬蟲回 403，未讀到內文）
5. **Agile Results（J.D. Meier）**——Rule of 3：每年、每月、每週、每天各訂 3 個成果（outcomes 不是 tasks）；週一是 Monday Vision、週五是 Friday Reflection，配合 Hot Spots（生活領域熱區）檢查失衡。適合：想要輕量節奏、不喜歡 GTD 清單量的人。不適合：它刻意不碰「十年願景」層。來源：https://gettingresults.com/（書全文免費）
6. **12 Week Year（Brian Moran）**——把一年壓成 12 週：訂 12 週目標→拆成每週 tactics→每週打分數（執行率）→WAM 週 accountability 會議。檢討週期：每週計分＋第 13 週總結。適合：年度目標總是拖到年底的人，用縮短期限製造急迫感。不適合：12 週內看不到進度的長期型目標（如復健）。來源：https://12weekyear.com/
7. **WOOP／MCII**——Wish → Outcome → Obstacle → Plan；先做心理對比（想像成果再想像障礙），再寫一條 if-then（遇到障礙 X 就做 Y）。檢討週期：無固定，一個願望寫一次。適合：把單一願望轉成可執行規則——正好是 PLAN 的訪談層。不適合：不處理多目標排序。來源：https://woopmylife.org/；實證回顧 https://pmc.ncbi.nlm.nih.gov/articles/PMC8893137/
8. **Ray Dalio 式原則**——每次踩雷後把「下次怎麼判斷」寫成一條原則，形式是情境→行動的規則，持續修訂。檢討週期：事件驅動，犯錯後立刻寫或改。適合：把反覆犯的錯變成自動檢查點——原則層的直接原型。不適合：沒記錯誤習慣的人寫不出來。來源：https://www.principles.com/
9. **systems vs goals（James Clear／Scott Adams）**——目標是二元輸贏（沒達成＝失敗），系統是每天可重複的流程；贏家與輸家常設同樣目標，差別在系統。檢討週期：系統本身每週檢視。適合：解釋為什麼規則層（cue→action）比目標層更需要自動化。不適合：純系統沒有方向感，方向還是要靠上面幾層。來源：https://jamesclear.com/goals-systems；HN 討論 https://news.ycombinator.com/item?id=7084825
10. **SMART 與其批評**——目標要 Specific／Measurable／Assignable／Realistic／Time-bound。批評：Ordóñez 等 2009「Goals Gone Wild」指出過度具體的目標會窄化注意力、誘發作弊與短期主義。適合：把模糊願望改寫成可檢查的句子。不適合：探索型與維持型目標。來源：https://en.wikipedia.org/wiki/SMART_criteria；批論文 https://www.hbs.edu/faculty/Publication%20Files/09-083.pdf
11. **Locke & Latham 目標設定理論（額外找的）**——50 年實證：具體且困難的目標配上回饋，表現優於「盡力就好」；五個條件是清晰度、承諾、回饋、任務複雜度、情境資源。適合：解釋「為什麼里程碑要可量測且要有回饋管道」。不適合：原本設計是工作情境，搬到生活領域要打折。來源：Locke & Latham 2002 綜述 DOI 10.1037/0003-066X.57.9.705（URL 未實開，引用 DOI）
12. **Fogg Behavior Model／Tiny Habits（額外找的）**——B=MAP：行為＝動機×能力×提示同時成立才發生；做法是把動作縮到「小到不會失敗」再錨在既有行為之後。檢討後。檢討週期：習慣養成期每天看。適合：規則層的 action 怎麼寫（30 秒能做完的第一步）——PLAN 已採用。不適合：不處理上層目標排序。來源：https://www.behaviormodel.org/；https://www.tinyhabits.com/

## 開源專案

依「對 Life-harness 的實用程度」排序：同平台（Hermes／Agent Skill 形狀）且含提醒或回饋機制的排最前，其次是層級模型可借的，純清單工具排最後。

1. **Lethe044/hermes-life-os** — https://github.com/Lethe044/hermes-life-os ｜★247｜MIT｜push 2026-11-26。資料存本機 SQLite（可加密），local-first。層級：mood／sleep／habits／tasks／day planning，加 `log_life_wheel` 六領域評分與 `add_project`。有主動機制：`add_tripwire` 讓使用者講「睡眠連續 3 天低於 6 小時就警告我」，`start_experiment` 做 14 天習慣實驗，`start_weekly_review` 收一週。可借：tripwire 就是「原則→cue」的現成語法（一條條件＋一條警告），直接對應 PLAN 的 guard/outcome 欄位。缺點：功能太多（50+ 指令），採用量低，提醒實際遞送仍依賴 Hermes cron 自己排。
2. **RAINDONGDRY/sleep-routine-coach** — https://github.com/RAINDONGDRY/sleep-routine-coach ｜★1｜MIT｜push 2026-07-29。OpenClaw Agent Skill，只做睡眠；資料存本機。層級：單一領域的 routine→cue→check-in。有主動提醒與回饋：每階段最多一則未回應提醒、說完晚安就靜音、安裝不建排程。可借：克制規則（一次一則、不追問）——PLAN 5.3 已採用。缺點：單一領域，★1 品質未驗證。
3. **seandavi/lifeos-template** — https://github.com/seandavi/lifeos-template ｜★47｜CC BY 4.0｜push 2026-11-05。Claude Code 用的 markdown vault＋skills：/morning、/weekly-review、/audit、/quarterly。層級五層加一條回饋迴路。回饋機制是重點：/audit 會抓 stale goals、斷掉的連結、到期未回訪的 decisions，寫進 audit log 追蹤趨勢。可借：作者明說「公開 vault 模板都在 2–3 個月內爛掉，因為缺回饋層」——回饋層即週期性審計＋強制重寫。缺點：綁 Claude Code＋Obsidian（Bases＋Tasks），提醒靠使用者自己叫 skill，沒有主動推。
4. **okooo5km/life-coach-skill** — https://github.com/okooo5km/life-coach-skill ｜★2｜MIT｜push 2026-08-31。Agent Skill（SKILL.md 規格），把 MI／GROW／SFBT／WOOP 寫成對話紀律：先理解再建議、一次一題、危機轉介真人。無資料儲存（只有 USER_CONTEXT／SESSION_STATE 模板）。可借：訪談紀律與「把宏大目標拆成小實驗」的問句庫。缺點：沒有持久化與排程，純對話。
5. **courtemancheatelier/tandem-gtd** — https://github.com/courtemancheatelier/tandem-gtd ｜★15｜無 LICENSE → 只能借鏡｜push 2026-04-20。自架 GTD app，六層 Horizons of Focus 是一等物件，guided weekly review 走 Get Clear→Get Current→Get Creative，會浮出 stale projects 與 neglected areas；另有 next-action 連鎖與能量／時間篩選。可借：horizons 做成資料模型而非文件、週檢討主動列出「被忽略的領域」。缺點：無授權、整個 web app 太重，只能抄概念。
6. **edrisranjbar/lifeos** — https://github.com/edrisranjbar/lifeos ｜★129｜MIT｜push 2026-11-28。PHP＋MySQL 自架儀表板，10 個 workspace＋內建 MCP server（15 tools）。層級最完整：六個 life dimensions → long-term goals → SMART goals → habits → tasks，habits 會回填 goal 進度，Overview 出每日分數；有 weekly/monthly/quarterly guided reviews。可借：「goal→habit→task 連起來、每日分數由下往上算」這條資料鏈。缺點：整套 web app＋資料庫，跟 skill 形狀差太遠。
7. **quanru/obsidian-lifeos** — https://github.com/quanru/obsidian-lifeos ｜★595｜MIT｜push 2026-11-23。Obsidian 外掛，PARA×Periodic Notes（日／週／月／季／年記事），quick capture＋主題筆記；查詢靠 Dataview。無主動提醒（Obsidian 生態本來就沒有推播）。可借：periodic notes 的時間層級就是檢討週期表，直接映射到檢討節奏設計。缺點：綁 Obsidian＋Dataview，週期筆記要自己寫。
8. **davekilleen/Dex** — https://github.com/davekilleen/Dex ｜★522｜MIT｜push 2026-11-23。「AI Chief of Staff」starter kit：一個你自己擁有的資料夾（priorities／people／meetings／tasks），任何 AI app 都能讀。可借：vault 與 agent 解耦——換 agent 不換資料，正好對應 PLAN 的 Hermes/Muse 共用同一份 skill。缺點：偏職場優先級管理，沒有目標層級與提醒機制。
9. **chrisvel/tududi** — https://github.com/chrisvel/tududi ｜★3586｜MIT｜push 2026-11-28。自架 task manager：tasks／projects／notes／areas，area 是一等物件。無主動提醒或目標回饋。可借：areas 作為第一層分類的資料設計。缺點：本質是待辦 app，沒有目標拆解。
10. **danielmiessler/LifeOS** — https://github.com/danielmiessler/LifeOS ｜★20434｜MIT｜push 2026-11-18。TypeScript/Bun 的通用 AI harness，核心概念是 Current State→Ideal State，捕捉你是誰、要去哪，再讓 AI 陪跑。可借：Current vs Ideal 兩檔對照的框架——PLAN 的 ideal-state.md 同型。缺點：它是整套應用不是 skill，安裝與概念都重；星數高但同領域可比性低。
11. **quanru/obsidian-example-lifeos** — https://github.com/quanru/obsidian-example-lifeos ｜★1159｜無 LICENSE → 只能借鏡｜push 2026-10-16。上面外掛的範例 vault，PARA 目錄＋週期筆記的完整資料夾範本。可借：資料夾命名與筆記結構。缺點：無授權，只是模板。
12. **scottnonnenberg/thoughts-system** — https://github.com/scottnonnenberg/thoughts-system ｜★47｜MIT｜push 2022-01-19。shell＋node 腳本與文字模板做日誌與日／週／月目標追蹤。可借：純文字檔＋小腳本的最小主義，與 PLAN「Python 標準函式庫無依賴」同路線。缺點：四年沒動、無提醒。
13. **Pamela-Wang/Obsidian-Starter-Vaults** — https://github.com/Pamela-Wang/Obsidian-Starter-Vaults ｜★127｜MIT｜push 2022-06-25。自動化 weekly review 的 Obsidian vault 範本。可借：週檢討的 checklist 項目。缺點：Obsidian-only、停止維護。
14. **jonathanabennett/projectwarrior** — https://github.com/jonathanabennett/projectwarrior ｜★16｜MIT｜push 2023-05-03。Common Lisp CLI：專案追蹤＋引導式 GTD weekly review，專案帶 `area:<領域>` 標籤對回 PARA，資料存 `~/.projects/active.json`。可借：`area:` 標籤把專案綁回生活領域的做法。缺點：taskwarrior 掛鉤已 deprecated、維護停滯。
15. **zli117/RUOK** — https://github.com/zli117/RUOK/ ｜★5｜AGPL → 只能借鏡｜push 2026-05-11。自架個人 OKR＋AI 分析。可借：OKR 樹狀呈現。缺點：AGPL、極小眾。
16. **fitchmultz/pi-codex-goal** — https://github.com/fitchmultz/pi-codex-goal ｜★210｜MIT｜push 2026-11-27。給 pi agent 的 Codex 式目標追蹤與續跑。可借：把「目標」存成可跨 session 恢復的狀態檔。缺點：針對寫程式任務，不是人生目標。
17. **EntangledQuantum/Life_OS** — https://github.com/EntangledQuantum/Life_OS ｜★40｜無 LICENSE → 只能借鏡｜push 2026-11-10。ADHD 取向執行 OS，Hermes/MCP 整合，本機 SQLite。可借：低摩擦設計取向。缺點：無授權、文件少。

其他查到未列：GothenburgBitFactory/taskwarrior（★6191 MIT，純 task CLI 無目標層）、dongdongbh/Mindwtr（★2493 AGPL GTD app）、ZeeshanAdilButt/goalslot-mcp（★0 MIT，goals/tasks/weekly schedule 的 MCP server）、hichana/goalstory-mcp（★18 無授權）。

## 社群經驗

「為什麼用不久」與「什麼撐得久」的反覆說法，各附來源：

1. 系統層最大的死因是維護成本變成正業。Reddit 彙整：「花三個月把 Notion 弄得很漂亮，四個任務都沒做完」——蓋系統本身變成逃避做事的「productive procrastination」。https://funtasking.com/reddit/notion-overwhelm-reddit.html
2. 資料庫型 life OS 的維護會變成一個專案，個人檔案搬到 local-first 才活得下去（作者停用 Notion Life OS 的自述）。https://garnet.md/blog/why-i-stopped-using-notion-life-os
3. GTD 的落地障礙是量：50–100 個 open loop 造成 overload，而 weekly review 是大家最常跳過的部分；撐過去的人說 GTD 要數月到一年才「click」。https://news.ycombinator.com/item?id=10765634
4. 「systems not goals」串：支持方說流程導向讓每天都有小成功；反方說系統不保證結果，只講系統會變成自我感覺良好。兩邊都同意的點是每天重複的儀式比年度目標有效。https://news.ycombinator.com/item?id=7084825
5. 個人 OKR 串的共識：一個人做 OKR 缺少組織裡的 alignment 功能，有用的部分是量測與反思；撐得住的做法是 objective ≤3 個、找 accountability partner、KR 加明確時限（否則排不上行事曆）。https://news.ycombinator.com/item?id=25613187
6. Atomic Habits 失效串：生活一變忙（生子、大改版）習慣就整排倒，撐過六個月的不是意志力而是「寫下來檢視」這個 meta-habit（日記或冥想）。https://news.ycombinator.com/item?id=34839197；另一串 https://news.ycombinator.com/item?id=41609139
7. 「Goals Gone Wild」論文在 HN 的討論：過度具體的目標帶來副作用（窄化、作弊），所以原則層要用「狀態守衛」而不是「數字 KPI」來寫。https://news.ycombinator.com/item?id=7897662（論文 https://www.hbs.edu/faculty/Publication%20Files/09-083.pdf）
8. 提醒一多就被當背景噪音；有效的做法是綁在既有動作上、把提醒寫成 30 秒內能做完的第一步（PLAN.md 已收錄的 Reddit 證據）。https://www.reddit.com/r/Habits/comments/1wo6id2/（全文）；https://reddit.com/r/ADHD/comments/1wcp2v7/（只讀到摘要）

## 建議的層級模型

四層。上面三層是「給人看與給 LLM 對照」的規格層，最下面一層是機器可執行的規則。

| 層 | 名稱 | 內容 | 檢討週期 | 欄位 |
|---|---|---|---|---|
| L0 | 領域＋原則（areas & principles） | 4–7 個生活領域（健康、財務、法務、事業…）＋每領域的長期原則（Dalio 式 if-then） | 每季對 Wheel of Life 重評分；原則在犯錯後即改 | `area`、`statement`、`principles[]`（每條 = `when`→`do`） |
| L1 | 中期目標（milestones） | 每領域 ≤3 個、12 週～1 年尺度的可量測目標（OKR 的 KR 或 SMART 句） | 每季評分、每月看進度 | `goal`、`metric`、`target`、`deadline`、`area_ref` |
| L2 | 專案／實驗（projects & experiments） | 有終點的專案，或 14–30 天的習慣實驗（借 hermes-life-os 的 `start_experiment`） | 每週檢討 | `title`、`done_when`、`goal_ref`、`status` |
| L3 | 情境規則（cue→action，即 PLAN 的 routines.json） | 每條綁一條 L1/L2 或一條 L0 原則 | 每日由腳本判定；每週檢討回饋 | `cue`、`anchor`、`action`、`guard`、`outcome`、`goal_ref`（PLAN 5.2 已定） |

兩種型態怎麼轉成 cue→action：

- **目標型（L1/L2）**：拆成「進度檢查點」與「推進動作」兩種 cue。推進動作寫成 if-then（如果〈情境〉，就〈30 秒第一步〉）；進度檢查是週期性 cue（每週五問一次「這週 X 做了幾次」），答案回填該目標的 metric。
- **原則型（L0）**：不排進度，寫成 tripwire——一條「狀態守衛」cue（當〈違反原則的狀態〉出現，就提醒一句）。借 hermes-life-os 的 `add_tripwire` 語法；加上 PLAN 的降頻規則避免變噪音。

虛構完整例子：

1. L0 領域「健康」，原則「平日不讓睡眠低於 7 小時」。
2. L1 目標「12 週內把靜息心率降到 62」（metric=靜息心率、target=62、deadline=12 週）。
3. L2 專案「每天走滿 8000 步」＋ 14 天實驗「晚餐後不坐沙發」。
4. L3 規則兩條：
   - 推進型：`cue` 平日 20:30、`anchor` 晚餐後、`action` 出門走 10 分鐘、`outcome` 回「走了」即記錄、`goal_ref` 靜息心率目標。
   - tripwire 型：`cue` 連續 3 天睡眠紀錄 <7h、`action` 提醒「今晚 23:00 關螢幕」、`guard` 已回報過不發。

## 查詢紀錄

- `gh search repos` ×10 組（life os／lifeos／personal operating system／goal tracker／weekly review／obsidian life／habit tracker cli／gtd／okr／goals mcp），各取前 8，命中約 60 個 repo。
- `gh search repos` 第二批 ×10 組（claude code skill／second brain／para method／12 week year／quantified self／life coach／personal crm／obsidian para／agent goals／daily notes）：全部 403 rate limit，未取得。
- `gh api repos/<o>/<r>` ×22 個逐一核實 stars／license／pushedAt，全部成功。
- `gh api repos/<o>/<r>/readme`（raw）×10 個（LifeOS、lifeos-template、hermes-life-os、Dex、obsidian-lifeos、edrisranjbar/lifeos、tandem-gtd、projectwarrior、sleep-routine-coach、life-coach-skill）。
- HN Algolia `api/v1/search` ×16 組關鍵字（life operating system、productivity system、goal setting、GTD、12 week year、personal OKR、new years resolution、habit tracking、weekly review、systems not goals、why I quit GTD、notion life os、life dashboard、reminder fatigue、atomic habits、woop），各取 8 筆；`api/v1/items` 讀了 4 個討論串的前 8 則留言。
- 方法論網址驗證：curl 12 個 URL 看 status code；`positivepsychology.com/wheel-of-life/` 回 403（反爬蟲，列為未讀到內文）；`en.wikipedia.org/wiki/Goal_setting_theory` 與 `Wheel_of_life_(coaching)` 回 404，改引 DOI 與其他來源。
- web_search ×1（Reddit 放棄 life OS 的經驗），命中 funtasking 彙整、Obsidian forum、garnet.md 等。
- 想查但沒查到：GitHub issues 內的「weekly review 放棄」討論（gh search 被 rate limit 擋）；Reddit 原帖全文（用彙整與 PLAN 已收錄連結替代）；`goalstory-mcp`、`story-goal-mcp` 的 README 細節（太小眾未深入）。
