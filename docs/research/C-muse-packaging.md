# 工單 C：Meta Muse skill 封裝、安裝、排程與目標功能

日期：2026-11-29。主要逆向來源：jacobwell/muse-skills（https://github.com/jacobwell/muse-skills ，72 份官方 SKILL.md playbook 的可讀副本，無 LICENSE，只能借鏡）。

## 安裝路徑與流程

- 個人 Muse agent 的 skill 路徑是 `~/workspace/skills/<name>/`，runtime 自動發現。來源：microsoft/apm issue #3109 引述 runtime 官方 skill-authoring 文件（https://github.com/microsoft/apm/issues/3109 ），且 skill-creator playbook 明寫目標路徑 `~/workspace/skills/<name>/`（https://github.com/jacobwell/muse-skills/blob/main/skills/skill-creator/SKILL.md ）。
- `~/.config/muse/skills` 是 **Muse Code**（CLI 產品）的路徑，與個人 agent 是不同產品；第三方管理員把兩者搞混。來源：issue #3109 留言中 dsayling 的澄清（https://github.com/microsoft/apm/issues/3109 ）。
- `~` 指 Muse 雲端 runtime 的家目錄，不是使用者本機；Muse 桌面 app 是否把本機 `~/workspace/skills/` 同步進 runtime，公開文件無法確認（同 issue）。
- 內建 skill 放在 `/opt/hatch/skills/`；自建的放 `~/workspace/skills/`。self-awareness playbook 的探測指令同時列兩個路徑：`ls /opt/hatch/skills/ ~/workspace/skills/`（https://github.com/jacobwell/muse-skills/blob/main/skills/self-awareness/SKILL.md ）。
- Muse runtime 有自己的 Linux 電腦：terminal、瀏覽器、filesystem、internet。來源：muse-agent-loopy-instructions.md 第 5 節（https://github.com/jacobwell/muse-skills/blob/main/muse-agent-loopy-instructions.md ）。
- 建立 skill 有原生工具 `skill_creator`：「if the workflow is reusable I can save it as a workspace skill via `skill_creator`」（同檔第 21 節）。`muse.skill_search` 用來找已裝 skill。
- 安裝做法（對話）：使用者貼 repo URL 或 SKILL.md 內容，叫 Muse 把檔案建到 `~/workspace/skills/<name>/`。Muse 能否自己 `git clone`：未在 playbook 明載，但有 terminal 與 internet，推測可行。
- 私有 repo：未查到 Muse 端 git 認證文件。runtime 有 `credentials.request_api_access` 憑證流程（skill-creator playbook），能否用於 git remote 未查證。建議 repo 先 public。
- 更新：重新叫 Muse 覆蓋同目錄即可；無官方版本／lockfile 機制。APM 的 `--target muse` 提案被 deferred，無原生 installer（https://github.com/microsoft/apm/issues/3109 ）。
- 社群目前做法（無官方安裝流程時）：把 SKILL.md 全文貼進對話加「請記住這個 skill」。來源：awesome-muse-skills README Quickstart（https://github.com/aicodedecode/awesome-muse-skills ）。
- Meta 官方說明頁（排程）：https://meta.com/help/superintelligence/1484325780075655 — 抓取時被瀏覽器檢查擋住，內容未讀到，僅存 URL。

## 官方 playbook 摘要

以下全部讀自 https://github.com/jacobwell/muse-skills 樹下檔案。frontmatter 慣例：`name`、`description` 必填；選填 `title`、`icon`、`category`、`metadata: {"includeInPrompt": true|false}`（includeInPrompt 控制是否注入系統提示）。

| skill | frontmatter 欄位 | 呼叫的工具／指令 | 限制與注意 |
|---|---|---|---|
| skill-creator | name, description, metadata.includeInPrompt | `skill_creator`；`credentials.request_api_access`；`/opt/hatch/skills/skill-creator/bin/scaffold-connector-skill --provider <p>` | 版位規範：操作核心留 SKILL.md， bulky 文件進 `references/`，helper 進 `bin/`；Python CLI 交付前跑 `python3 -m py_compile ~/workspace/skills/<name>/bin/*.py` |
| goals | name, description, metadata.includeInPrompt | `user_goal.create`、`user_goal.get`、`user_goal.update` | Goals-tab 建立回合 runtime 注入建立 contract，該回合不得再讀 `/opt/hatch/skills/goals/creation/<category>.md`；既有 goal 改讀 `guides/<category>/scaffold.md` |
| forget | name, description, metadata.includeInPrompt | `forget.plan`、`forget.confirm`；`memory_explain`、`memory_search`；`exec` `rm -- <exact-path>` | 兩段式（規劃→使用者確認→執行）；收尾寫 `~/workspace/memory/forget/pending.json` 供 runtime 回收 memory claim；不刪外部服務與他人副本 |
| self-awareness | name, description, metadata.includeInPrompt=false | `read`、`exec`；probe `~/IDENTITY.md ~/SOUL.md ~/AGENTS.md ~/TOOLS.md ~/USER.md ~/MEMORY.md` | 每次重讀檔案，不從快取回答 |
| muse_db | name, description | `muse.db`（單句 SELECT，唯讀） | 優先用 purpose-built 產品工具（Feed、Ideas、chat、goals、artifact、memory、**scheduler**、connector）；不能讀憑證與 reasoning |
| device-data | name, title, description, metadata.includeInPrompt | `device-data` CLI：`contacts status/search/--delete-all`、`calendar search/--delete-all` | 讀的是 Muse 快取副本，不碰裝置；calendar 讀 `time` 物件不自算 weekday |
| places-search | name, title, description | `browser.search`；`muse.exec` 跑 `places details`、`places detect`；`widget.create` `local_map` | 無 directions、無 travel time；`places detect` 用 captured frames＋GPS＋可選 Wi-Fi BSSID 猜所在場所 |
| muse-mail | name, description, metadata.includeInPrompt | `/opt/hatch/bin/muse-mail mailbox get/create`、read、send | Muse Mail 是 agent 自己的收件匣；使用者信箱走已連接的 Gmail/Outlook |
| messenger | name, title, icon, category, description, metadata.includeInPrompt | `hatch_messenger_cli`（send/search/read） | **Companion 禁止送 assistant 通知、cron/monitor 結果、提醒**；背景 worker 用 `muse.notify_main_agent` 回報，由主 agent 決定如何送達 |
| google-calendar | name, description, icon | `hatch_gws_cli calendar ...`；`connect_url`／`scope_add_url` 連結流程 | 建立含 guests 的事件要二次確認；`sendUpdates` 控制通知 |
| outlook-calendar | name, description | `hatch_gws_cli`（同系列） | 同上 |
| google-tasks | name, description, icon | `hatch_gws_cli tasks tasks/tasklists <method>` | `due` 只有日期無時刻，Tasks 不發提醒；要定時提醒改走 Calendar |
| apple-healthkit / google-health-connect | name, title, description, metadata.includeInPrompt | `device.list`；`health-cli` | 讀同步進來的指標、睡眠、workout |
| healthex / function-health / withings / peloton | name(, title, icon), description | 各自 CLI（`/opt/hatch/bin/` 下）＋ `widget.create` | 各走 connector 連接流程 |
| plaid | name, title, icon, description, metadata.includeInPrompt | `plaid` CLI（balances、transactions、liabilities、investments）；`connect_url` | 唯讀金融資料；連接走 OAuth 頁面 |
| booking | name, description, metadata.includeInPrompt | booking 工具群 | 交易入口；訂票/訂位/訂房先走這裡再進 provider skill |

非 playbook 但同 repo 的 runtime 文件：
- `muse-agent-loopy-instructions.md`：§8 crons（clock）與 hooks（event）；「scheduled results go back to the chat they came from」；「creating schedules」列入需使用者授權的 sensitive action（§17）；§12 `~/workspace/` 持久、goal 文件放 `~/workspace/goals/<slug>/files/`。
- `prompt-hierarchy.md`：USER.md/MEMORY.md/PROACTIVE_PREFERENCES.md 是 user standing files（第 4 層）。
- `how-muse-learns.md`：記憶寫 `~/MEMORY.md` 與 `~/memory/*.md`，claim 有 salience/confidence/lineage，`memory_explain` 可溯。
- `db-struct.md`：`scheduler.jobs` 有 `schedule_kind`、`schedule_expr`、`timezone`、`enabled`、`delivery_targets_json`、`max_retries`；`scheduler.delivery_outbox` 有 `state`、`delivered_at_utc`；`scheduler.job_definitions.task_text` 存排程任務原文（https://github.com/jacobwell/muse-skills/blob/main/db-struct.md ）。

## Muse 可用能力表

| 能力 | 結論 | 依據（狀態／檔案） |
|---|---|---|
| 建立排程任務 | 對話建立一次性或週期 cron；另有 event hook。任務原文存 `job_definitions.task_text` | 明載：loopy §8 crons/hooks；db-struct.md scheduler 表。工具原名未出現在 playbook（推測是產品內建 scheduler tool，muse_db playbook 提及 scheduler tools 存在） |
| 排程執行時跑 skill 內 Python 腳本 | 推測可行：cron 是一次 agent run，run 裡有 terminal/exec；`bin/` helper 是官方 skill 慣例 | 推測：loopy §5（terminal）＋ skill-creator `bin/` 慣例；未見「cron 可否 exec」明文 |
| 排程讀寫 `~/workspace` 檔案 | 可。`~` 持久，`~/workspace/` 是工作區 | 明載：loopy §12 filesystem |
| 地點提醒 | 部分支援：location 來源有 live message location、paired device、last seen、home on file；`places detect` 用 GPS/Wi-Fi。地點觸發排程（geofence cron）未在 playbook 明載 | 推測：loopy §19 contextual awareness；places-search playbook。PLAN.md 引官方說法稱原生支援地點提醒，但 playbook 無對應指令 |
| Goals 可寫介面 | 有：`user_goal.create`/`get`/`update` | 明載：goals playbook |
| 提醒送到哪裡 | 送回發起排程的那個 chat（含 side chat）；`delivery_outbox` 是送達佇列 | 明載：loopy §5 chats、§8；db-struct.md |
| 靜默不發的方法 | 無確定旗標。規則是「unrequested background results 只在 meaningfully new 時打擾」＋ `~/PROACTIVE_PREFERENCES.md` 控制主動推送 | 推測：loopy §8、§9。無 `[SILENT]` 類旗標的明文 |
| 每個排程的審批 | 建立 schedule 本身是 sensitive action 需使用者授權；cron scope 以核准的 task_text 為限，yes 一次不授權重複 | 明載：loopy §8、§17 security policy |
| 背景結果送 Messenger/外部 | 不可。Companion 禁止送 cron/通知類訊息；背景 worker 只能 `muse.notify_main_agent` | 明載：messenger playbook |

## 社群 skill 結構慣例

- aicodedecode/awesome-muse-skills（★91, MIT, 2026-10-10）：`skills/<name>/SKILL.md`＋`skills-imported/`（1,749 個轉換來的第三方 skill）；README 明說 Meta 尚無官方安裝流程，用法是把 SKILL.md 貼進對話。frontmatter 例：`name`、`description`、`source`（標註來源與授權）。https://github.com/aicodedecode/awesome-muse-skills
- jasonbitsmith/muse-skills（★697, 2026-10-20）：300 條中文 prompt 式「技能」，內容集中在 README，非 SKILL.md 目錄結構。https://github.com/jasonbitsmith/muse-skills
- Git-FED/MuseAi-Skill-video-editing（★4, MIT, 2026-10-16）：完整專案式 repo（GOVERNANCE/SECURITY/Makefile/網站資產），不是單一 SKILL.md 輕量結構。https://github.com/Git-FED/MuseAi-Skill-video-editing
- nikships/muse-cli（★133, MIT, 2026-11-27）：Python package（PyPI `muse-cli`），用終端操作 muse.ai agent；附帶的 agent skill 在 `skills/muse-cli/SKILL.md`，install.sh 把它複製到 `~/.agents/skills/muse-cli`（通用 agent 路徑，不是 Muse runtime 路徑）。https://github.com/nikships/muse-cli
- muse-skill-collection/muse-skills-collection（★18, 2026-11-27）：293 個轉換 skill，打包成 10 個 group archive 釋出。https://github.com/muse-skill-collection/muse-skills-collection
- 其他命中：obra/muse-skills ★28、sneakers-the-rat/muse-skills ★28（每小時 snapshot 官方 skill/prompt）、inuro/muse-chat-relay ★11（單一 SKILL.md）、fahmi0812/muse-rsi ★5。
- 慣例歸納：單一技能 repo 用 `skills/<name>/SKILL.md`；frontmatter 多數只帶 `name`+`description`；附腳本的比例低，多數社群 skill 是純文字 playbook；帶腳本的學官方放 `bin/` 或 `scripts/`。

## 跨 agent 可攜性

- Agent Skills 開放規格（https://agentskills.io/specification ）：必填 `name`（≤64 字元，小寫 a-z0-9 與 hyphen，不得連續 hyphen，必須等於目錄名）與 `description`（≤1024）；選填 `license`、`compatibility`、`metadata`（任意 key-value map）、`allowed-tools`（實驗性）；`scripts/`、`references/`、`assets/` 是慣例目錄；建議 SKILL.md <500 行、漸進揭露。
- 潛在差異：Muse 官方 playbook 的 `name` 用 snake_case（`skill_creator`、`messenger_read`、`apple_healthkit`），規格要 hyphen。Life-harness 用 `life-harness`（hyphen）兩邊都可接受；Muse 未見強制 snake_case 的規則（推測）。
- frontmatter 衝突：`metadata` 是任意 map，`metadata.hermes`（Hermes 用）與 `metadata.includeInPrompt`（Muse 用）可並存同一 frontmatter，無衝突。Muse 額外欄位（`title`、`icon`、`category`、`devices`）在規格外但放 `metadata` 外層是 Muse 自家慣例；保守做法是把非規格欄位收進 `metadata`。
- `npx skills add`（vercel-labs/skills，★41,339）：支援 `hermes-agent`（安裝到 `~/.hermes/skills/`），**不支援 muse**（支援清單無 muse）。https://github.com/vercel-labs/skills/blob/main/docs/agents.md
- Hermes 目標路徑（PLAN.md 已查）：`~/.hermes/skills/<分類>/<name>/SKILL.md`，frontmatter 帶 `metadata.hermes`。
- 結論：同一個 `SKILL.md`＋`references/`＋`scripts/` 目錄可同時給兩邊用；安裝指令不同，文件各寫一句。

## 建議

repo 結構（依 PLAN.md §5.5，符合 agentskills.io 規格與 Muse skill-creator 慣例）：

```
skills/life-harness/
  SKILL.md            # name: life-harness（hyphen）；description 寫清觸發時機；metadata 帶 includeInPrompt 與 hermes 子鍵
  references/         # interview.md、rule-schema.md、feedback-protocol.md、adapter-hermes.md、adapter-muse.md、safety.md
  scripts/lh.py       # 只依賴標準函式庫；交付前 python3 -m py_compile 驗證
  templates/          # ideal-state.md、routines.json 範本
```

- 給 Muse 的一句安裝指令（使用者在手機對話說）：「幫我安裝一個 skill：到 https://github.com/<owner>/life-harness 把 `skills/life-harness/` 整個目錄抓下來放進 `~/workspace/skills/life-harness/`，以後我提到生活規律時照它的 SKILL.md 做。」若 Muse 無法抓 URL，降級為貼上 SKILL.md 全文再叫它存檔（awesome-muse-skills 的現行做法）。
- 給 Hermes 的安裝指令：`npx skills add <owner>/life-harness --agent hermes-agent`（https://github.com/vercel-labs/skills ），或手動複製到 `~/.hermes/skills/life/life-harness/`。
- 私有 repo：未查證 Muse 能否認證 clone；先 public 或貼上安裝。
- Muse 無法保證、要降級的項目：
  1. 排程跑 `scripts/lh.py`：推測可行未驗證 → 規則同時寫一份純對話版進 references/adapter-muse.md（對應 PLAN §8 風險）。
  2. 零-token 檢查：Muse cron 每次都是 agent run，無 `--no-agent` 等價物 → 用「無新事不打擾」＋PROACTIVE_PREFERENCES.md 近似。
  3. 靜默旗標：無 `[SILENT]` 等價明文 → 在 task_text 裡寫「無變化時只記錄不通知」。
  4. 地點觸發：playbook 無 geofence cron 明文 → v1 地點規律只做「對話中問到才查」或留給實測（P0）。
  5. 提醒不能送 Messenger 等外部管道，只能回原 chat。

## 查詢紀錄

- `gh api repos/microsoft/apm/issues/3109` ＋ `/comments`：命中 4 則留言，確認兩種路徑說法的來源與 Muse/Muse Code 區分。
- `gh api repos/jacobwell/muse-skills/git/trees/HEAD?recursive=1`：列出全樹，72 個 SKILL.md＋db/runtime 文件。
- `gh api repos/jacobwell/muse-skills/contents/<path>` raw 讀取：README、how-muse-learns、muse-agent-loopy-instructions、prompt-hierarchy、db-struct、20 份 SKILL.md（skill-creator、goals、forget、self-awareness、muse_db、device-data、places-search、muse-mail、messenger、google-calendar、outlook-calendar、google-tasks、apple-healthkit、google-health-connect、healthex、function-health、withings、peloton、plaid、booking 等）。
- `gh search repos "muse skill"`：命中 10；`gh search repos "muse skills"`：命中 10（重疊高）。
- `gh api` 讀 aicodedecode/awesome-muse-skills、Git-FED/MuseAi-Skill-video-editing、nikships/muse-cli、muse-skill-collection、jasonbitsmith/muse-skills 的 metadata、tree、README／SKILL.md。
- `gh api` 讀 vercel-labs/skills README 與 docs/agents.md：確認支援清單有 hermes-agent、無 muse。
- webfetch https://agentskills.io/specification ：讀到完整 frontmatter 與目錄規格。
- webfetch https://meta.com/help/superintelligence/1484325780075655 ：被瀏覽器版本檢查擋住，未讀到內容。
- 想查但沒查到：Muse 官方 skill-authoring 文件原文（ai.meta.com/muse、dev.meta.ai、ai.developer.meta.com 均未取得可讀頁面，路徑說法以 issue #3109 轉述與 playbook 內文為據）；Muse 端 git clone 私有 repo 的認證流程；geofence 排程的明文規格。
