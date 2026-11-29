# 四個生活領域：現成工具與提醒模式

日期：2026-11-29。stars、授權、最後 push 皆以 `gh api repos/<o>/<r>` 實查。

## 健康

### 1. 工具

| 專案 | stars | 授權 | 最後 push | 資料來源 | 可借的設計 |
|---|---|---|---|---|---|
| [wger-project/wger](https://github.com/wger-project/wger) | 7,336 | AGPL-3.0（只能借鏡） | 2026-11-27 | 手動輸入＋REST API | 運動、營養、體重拆三個模組，各自由 API 寫入 |
| [Juxsta/wger-mcp](https://github.com/Juxsta/wger-mcp) | 6 | MIT | 2026-02-07 | wger REST API | 靜態資料（400+ 動作庫）自動快取，讀功能不需要帳號 |
| [krumjahn/applehealth](https://github.com/krumjahn/applehealth) | 471 | 無 LICENSE（只能借鏡） | 2026-11-11 | Apple Health export.xml | 匯出一次產生離線單檔 HTML 儀表板，資料不出本機 |
| [BRO3886/healthsync](https://github.com/BRO3886/healthsync) | 73 | MIT | 2026-10-28 | Apple Health export | 匯出轉成本機 SQLite，附 `skills install` 把 schema 交給 agent 查 |
| [jimmykane/quantified-self](https://github.com/jimmykane/quantified-self) | 239 | 授權無法判定（NOASSERTION，只能借鏡） | 2026-11-29 | FIT/GPX/TCX/JSON/SML 匯入＋連接健身服務 | 同一活動多裝置紀錄可並排比對 |
| [jameno/Simple-Apple-Health-XML-to-CSV](https://github.com/jameno/Simple-Apple-Health-XML-to-CSV) | 199 | 授權無法判定（NOASSERTION，只能借鏡） | 2026-08-27 | Apple Health export.xml | 單一腳本只做 XML→CSV，職責最小 |

### 2. 框架

- FITT 原則：頻率、強度、時間、類型四個欄位拆開開處方，調整時一次只動一欄。來源：https://www.chp.gov.hk/archive/epp/files/DoctorsHanbook_ch4.pdf
- 行為改變階段（TTM）：precontemplation→contemplation→preparation→action→maintenance，提醒措辭依階段調整。來源：https://ncbi.nlm.nih.gov/pmc/articles/PMC5350064/
- 漸進超負荷：負荷循序增加而非跳升，包含在 ACSM 運動處方立場文件內。來源：https://pubmed.ncbi.nlm.nih.gov/21694556/

### 3. 典型情境觸發

- 時間型：如果工作日 21:30 且今天還沒回報運動，就發「換上運動鞋，做 3 分鐘暖身就好」。
- 時間型：如果 22:45 且電腦還亮著，就發「現在關螢幕，去刷牙」。
- 事件型：如果使用者回報「睡不太好」，就把明早體重與睡眠時數的紀錄提醒打開一晚。
- 事件型：如果 Apple Health 匯出檔日期比上週舊，就發「匯出資料一個月沒更新，要重新匯出嗎」。
- 地點型：如果靠近健身房且今天沒運動紀錄，就發「到門口了，進去 15 分鐘就好」。
- 門檻型：如果連續 3 天睡眠少於 6.5 小時，就把本週睡前提醒提早 30 分鐘。
- 門檻型：如果體重一週變化超過 ±1.5 公斤，就發「這週變化偏大，要不要記一下這週吃了什麼」。

### 4. 成果怎麼量

- 領先：每週運動次數、回報率（完成＋延後÷送出）、每週有幾天在睡前時段關螢幕。
- 落後：睡眠時數 7 天平均、體重 4 週趨勢（不看單日）、運動頻率的月變化。
- 最省力回報：訊息回「done」或貼 Apple Health 匯出檔，由腳本解析，不要求手打數字。

### 5. 專業邊界與安全

- 停止並轉介：提到胸痛、受傷、飲食失調傾向（如「不敢吃超過 X 卡」）、連續失眠超過兩週、想快速減重的極端方法，改說「這要找醫師或營養師」，不再給訓練或飲食建議。
- 敏感度：健康資料是個資法上的特種個資。只存本機（`~/.life-harness/`），不送外部 API；體重、睡眠原始紀錄與提醒統計分開存。

### 6. 社群經驗：為什麼放棄

- 三分之一穿戴裝置使用者六個月內停用；過半曾擁有者已不再使用，主因是「忘了戴、失去新鮮感」。https://www.mobihealthnews.com/news/survey-one-third-wearable-device-owners-stopped-using-them-within-six-months 、https://www.theguardian.com/technology/2014/apr/01/wearables-consumers-abandoning-devices-galaxy-gear
- 每餐記錄摩擦太大是最常見棄用原因；「每餐要花 23 秒以上手動找食物」就撐不久。https://whatredditthinks.com/topics/most-recommended-calorie-counters-reddit-2026/
- 過度追蹤反噬心理健康：精算每一克食物變成焦慮來源，停用後反而恢復。https://melmagazine.com/en-us/story/r-1200isplenty-reddit-1200-calorie-diet-safe

## 財務

### 1. 工具

| 專案 | stars | 授權 | 最後 push | 資料來源 | 可借的設計 |
|---|---|---|---|---|---|
| [actualbudget/actual](https://github.com/actualbudget/actual) | 30,532 | MIT | 2026-11-28 | 手動輸入＋檔案匯入＋API＋銀行同步 | local-first，同步層可拆，資料庫先在自己手上 |
| [bex-co/beancount-io](https://github.com/bex-co/beancount-io) | 809 | MIT | 2026-11-28 | 銀行對帳單匯入＋手寫 .bean | 16 個 `beancount-*` skill 給 agent 用，所有寫入都 dry_run 預覽＋confirm-gated |
| [beancount/beancount](https://github.com/beancount/beancount) | 6,216 | GPL-2.0（只能借鏡） | 2026-08-23 | 純文字帳本 | 複式記帳用純文字，可 git diff、可備份，無 lock-in |
| [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | 4,839 | GPL-3.0（只能借鏡） | 2026-11-29 | 純文字帳本＋CSV 匯入規則 | 同一份帳本同時有 CLI、TUI、Web 三種介面 |
| [ledger/ledger](https://github.com/ledger/ledger) | 6,079 | 授權無法判定（NOASSERTION，只能借鏡） | 2026-11-29 | 純文字帳本 | 查詢語言直接把帳本當資料庫問答 |
| [s-stefanov/actual-mcp](https://github.com/s-stefanov/actual-mcp) | 298 | MIT | 2026-11-28 | Actual Budget API | 把帳戶、交易、淨值暴露成 MCP 工具，`net-worth` 這類整體指標做成單一工具 |
| [vanto/beanquery-mcp](https://github.com/vanto/beanquery-mcp) | 53 | MIT | 2025-04-01 | Beancount 帳本檔 | README 明寫帳本是敏感資料，MCP 送出的東西要自己審 |
| [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) | 25,368 | AGPL-3.0（只能借鏡） | 2026-11-29 | 手動＋data-importer 批次匯入 | 獨立的 data-importer 子專案專責把銀行資料送進來 |

### 2. 框架

- 50/30/20：稅後收入 50% 需要、30% 想要、20% 儲蓄與還債；當護欄不當目標。來源：https://www.nerdwallet.com/finance/learn/nerdwallet-budget-calculator 、https://www.forbes.com/advisor/banking/guide-to-50-30-20-budget/
- Zero-based budgeting：每一元都指派用途直到收入−分配=0；適合「不知道錢花去哪」的人，缺點是維護成本高。來源：https://www.getitplanned.com/blog/zero-based-budget-vs-50-30-20
- 緊急預備金：先存 3–6 個月固定支出再談投資。來源：https://www.raisin.com/en-us/savings/important-components-of-budgeting/
- FIRE 儲蓄率數學：退休年限主要由儲蓄率決定，30% 約 28 年、50% 約 17 年。來源：https://www.futurefree.money/blog/the-50-30-20-rule-does-it-actually-work-for-fire 、https://www.mrmoneymustache.com/2012/01/13/the-shockingly-simple-math-behind-early-retirement/

### 3. 典型情境觸發

- 時間型：如果每月 1 號早上，就發「上月支出還沒分類，花 5 分鐘把未分類的掃一遍」。
- 時間型：如果週日晚上，就發「這週記了幾筆帳？回個數字就好」。
- 事件型：如果使用者貼了銀行對帳單，就回「我先把重複的剔掉再匯入，好嗎」。
- 事件型：如果使用者說「這筆是什麼」，就查同商家歷史紀錄回一筆最有可能的分類。
- 地點型：如果在常去的賣場附近且本週該類預算已用八成，就發「這類預算剩 20%，要買列個清單再進去」。
- 門檻型：如果某類支出超過預算 90%，就發一次提醒，之後本月不再重複。
- 門檻型：如果緊急預備金跌破 3 個月支出，就把「重建預備金」排進週檢討。

### 4. 成果怎麼量

- 領先：每週記帳筆數、未分類交易筆數、預算提醒的回應率。
- 落後：儲蓄率、三桶比例對照目標、緊急預備金月數。
- 最省力回報：回數字或「done」；貼對帳單檔案由匯入流程處理，手打為輔。

### 5. 專業邊界與安全

- 停止並轉介：稅務申報疑義、遺產或保險規劃、個股或衍生性商品買賣判斷、債務協商，轉會計師、理財顧問或法扶；skill 只做記帳與預算提醒。
- 敏感度：帳本含薪資、就醫、消費習慣，屬高敏感。本機純文字檔，git 管理要放 private repo；MCP 送查詢前先給使用者看會送出什麼（beanquery-mcp README 同此警告）。

### 6. 社群經驗：為什麼放棄

- 1,586 則負評分析：最大原因是銀行同步壞掉（21%）與軟體故障，「記帳太累」只佔 1%。https://www.cashjot.com/blog/why-budgeting-apps-fail
- 訂閱制反彈與產品關站：YNAB 改月費、Mint 關站讓多年資料重來，社群結論是「財務歷史不要放在不控制的 app 裡」。https://vento.money/blog/best-budget-expense-tracker-what-reddit-actually-says/ 、https://www.coastreporter.net/national-business/how-to-find-and-use-a-budgeting-app-that-works-best-for-you-9164041

## 法務

定位：只做追蹤與提醒。不做法律判斷、不寫法律意見。

### 1. 工具

| 專案 | stars | 授權 | 最後 push | 資料來源 | 可借的設計 |
|---|---|---|---|---|---|
| [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) | 667 | BSD-2-Clause | 2026-11-26 | 爬美國法院網站（opinions、oral arguments、PACER） | 每個法院一個 scraper 模組，metadata 由呼叫端挑欄位 |
| [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) | 1,080 | 授權無法判定（NOASSERTION，只能借鏡） | 2026-11-28 | 法院公開資料＋API | 判決全文檢索開放 API，可查判例是否真實存在 |
| [lawflow-boop/LawLink](https://github.com/lawflow-boop/LawLink) | 114 | MIT | 2026-11-02 | 手動輸入案件資料 | 自部署案件管理；每日自動備份＋提醒「命名卷備份跟資料同生共死」這種部署陷阱 |
| [AnikaLegal/clerk](https://github.com/AnikaLegal/clerk) | 42 | 無 LICENSE（只能借鏡） | 2026-11-26 | 手動輸入 | 非營利法律服務的案件管理實作，可看欄位怎麼切 |
| [teakesdev/corpus-open](https://github.com/teakesdev/corpus-open) | 5 | Apache-2.0 | 2026-11-29 | 本機案件資料夾 | Hermes plugin：檢查 AI 寫的引註是否真實存在、deadline 放眼前、檔案不出本機、明寫「不是律師」 |
| [agg2-lab/court-deadline-calculator](https://github.com/agg2-lab/court-deadline-calculator) | 2 | MIT | 2026-08-09 | 手動輸入觸發日＋規則 | FRCP 式倒推計算＋假日觀察日規則，結果匯出 .ics 或 Google Calendar |
| [protomated/protomated-plugins-official](https://github.com/protomated/protomated-plugins-official) | 3 | Apache-2.0 | 2026-10-21 | 本機 matter 資料夾＋Gmail＋Google Calendar | 每個案件一個資料夾，`intake-summary.md` 當所有 skill 共用的錨點檔 |
| [RosenAdvertising/filevine-mcp](https://github.com/RosenAdvertising/filevine-mcp) | 5 | MIT | 2026-11-23 | Filevine API | 憑證放 OS keyring 不經 client；matter 的 deadlines 與 appointments 是一等欄位 |

### 2. 框架

- 期限倒推（back-counting）：從觸發事件往後數，含「至少 N 天前」、例假日順延、送達加三天這類規則（FRCP Rule 6 同款邏輯）。來源：https://www.law.cornell.edu/rules/frcp/rule_6 、https://github.com/agg2-lab/court-deadline-calculator
- 雙層行事曆（docket control）：期限進系統之外，還要「reaction」檢查——到期前主動確認有人處理。來源：https://www.tlie.org/resource/scheduling-errors-and-legal-malpractice
- 期限錯誤是最大可預防風險：ABA 統計行政錯誤佔理賠 22.87%，其中「failure to calendar properly」排第一；排程相關合計曾佔全部理賠 28.49%。來源：https://minnlawyer.com/2025/10/21/legal-malpractice-trends-aba-epic-lockton-2020-2023/ 、https://www.tlie.org/resource/scheduling-errors-and-legal-malpractice

### 3. 典型情境觸發

- 時間型：如果每天早上 08:30 且 14 天內有期限，就發「今天離 X 期限還有 N 天，下一步是 Y」。
- 時間型：如果週一早上，就發一張本週所有期限清單，最多 5 行。
- 事件型：如果使用者貼了法院或律師來信，就抽出日期問「要把 YYYY-MM-DD 記成期限嗎？類型是哪種」。
- 事件型：如果使用者說「跟律師通完電話」，就發「要不要花 1 分鐘記下結論，我幫你存進案件資料夾」。
- 地點型：如果靠近法院且今天有期限或開庭，就發「帶文件清單：A、B、C」。
- 門檻型：如果期限剩 7 天且狀態還是「未處理」，就把提醒從每週改成每天。
- 門檻型：如果案件資料夾 30 天沒更新，就發「這個案件還在進行嗎？回 y/n」。

### 4. 成果怎麼量

- 領先：期限都有記進系統的比例、每次往來後 48 小時內有無紀錄、提醒回應率。
- 落後：missed deadline 數（目標 0）、找一份文件花的時間、案件狀態一週內可說明的比例。
- 最省力回報：回「done／skip」；貼信件或判決文字由抽取流程產生候選期限，使用者只按確認。

### 5. 專業邊界與安全

- 停止並轉介：任何「我該不該和解／認罪／簽這份東西／這條法律怎麼解釋」一律回「這要問你的律師」；沒有律師就給法扶或律師公會轉介資訊。
- 保密特權風險（有公開討論）：把當事人資料輸進雲端 AI 可能造成保密特權的 inadvertent waiver，關鍵是使用者對輸入內容是否保有合理隱私期待。來源：https://www.aoshearman.com/en/insights/ao-shearman-on-tech/legal-privilege-in-the-age-of-ai-what-lawyers-and-clients-risk-in-the-prompt-box 、https://calawyers.org/business-law/avoiding-waiver-of-the-attorney-client-privilege-and-work-product-protection-when-using-generative-ai-tools/
- ABA Formal Opinion 512：律師把委託相關資訊輸入生成式 AI 前，必須評估外洩風險並確認工具的保密與安全措施。來源：https://www.acc.com/sites/default/files/2024-08/2024.07.29-ABA-formal-opinion-512.pdf
- 加州律師公會實務指引：不得把客戶機密輸入無足夠保密保護的 AI，且應匿名化。來源：https://www.calbar.ca.gov/sites/default/files/2025-09/Generative-AI-Practical-Guidance.pdf
- ABA Litigation 摘兩件早期判決（Heppner 等）：在商用非沙箱 AI 輸入法律策略，效果接近用搜尋引擎，不構成保密溝通。來源：https://www.americanbar.org/groups/litigation/resources/newsletters/intellectual-property/generative-ai-privilege-practical-lessons/
- 儲存建議：案件資料只存本機；要給 AI 處理的文件先去識別化；雲端 AI 預設只碰「不含當事人識別資訊」的欄位（日期、狀態、文件類型）。

### 6. 社群經驗：為什麼放棄

- 案件管理軟體「shelfware」普遍：初始建檔要填太多欄位，律師乾脆繞過系統，結果期限散在系統外。https://docketmob.com/blog/no-one-uses-case-management-software-and-they-hate-it-when-they-do/
- 功能複雜度超過單人需求：Clio 這類給多人律所的功能對 solo 是負擔，月費也難攤。https://ustechautomations.com/resources/blog/clio-alternatives-for-solo-lawyers-2026
- 沒有 IT 支援又沒時間學：需要設定或顧問才能上線的系統在單人執業撐不久。https://sweetbeanlegal.com/resources/simple-case-management-solo-law-firm

## 事業

### 1. 工具

| 專案 | stars | 授權 | 最後 push | 資料來源 | 可借的設計 |
|---|---|---|---|---|---|
| [Gsync/jobsync](https://github.com/Gsync/jobsync) | 1,564 | MIT | 2026-11-29 | 手動＋自動職缺發現＋AI 媒合 | 自架、資料不出伺服器；追蹤＋AI 履歷建議＋新職缺發現合一 |
| [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | 85,444 | MIT | 2026-11-29 | 掃職缺板＋CV 比對 | 不適合的職缺直接標「do not apply」並給理由，使用者可覆寫 |
| [ai-job-search-dev/ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | 73,894 | MIT | 2026-11-29 | 本機檔案＋職缺板 scrape | 六個指令一條流水線：/setup→/scrape→/rank→/apply→/interview→/outcome |
| [petehawtree/job-search-tracker-skill](https://github.com/petehawtree/job-search-tracker-skill) | 12 | MIT | 2026-08-03 | 職缺警示＋Apify 爬蟲 | Fit Scorecard：deal-breaker 先擋，再 0–10 加權分，輸出 Apply/Maybe/Skip |
| [Muatasim-Aswad/job-tracker](https://github.com/Muatasim-Aswad/job-tracker) | 38 | MIT | 2026-11-25 | 瀏覽器擴充擷取＋手動 | 「追蹤機會不追蹤網址」：同職缺多個 listing 併成一筆，agent 可用 OpenAPI schema 查 |
| [bgoleno/opportun](https://github.com/bgoleno/opportun) | 5 | Apache-2.0 | 2026-11-28 | ATS API＋Gmail 職缺信＋手動 | pipeline 全生命週期：discovered→applied→interviews→offer→closed，dismissal learning 記住你跳過什麼 |
| [jsonresume/resume-cli](https://github.com/jsonresume/resume-cli) | 4,707 | MIT | 2026-06-12 | JSON Resume 格式檔 | 履歷存 JSON 純資料，主題與輸出格式分離（repo 已遷移至 jsonresume.org monorepo） |

註：career-ops 與 ai-job-search 的 stars 極高、成長很快（README 有 Trendshift 當日第一徽章），數字以 gh api 為準但採用品質仍要自行評估。

### 2. 框架

- 求職漏斗指標：投遞→面試→offer 分段換算。Stepstone：中位數 20 件投遞換 3 個面試；Huntr：錄取者 38% 在 30 件內、18% 超過 100 件；每申請面試率 11–20 件組 8–9%、100+ 件組掉到 2.6–2.9%——量會稀釋質。來源：https://www.thestepstonegroup.com/english/newsroom/press-releases/stepstone-survey-only-one-in-seven-job-applications-leads-to-an-interview/ 、https://huntr.co/research/job-search-trends-q1-2026 、https://www.applyeze.com/blog/how-many-applications-to-get-a-job
- Pipeline 單一紀錄制：一個機會一筆紀錄，狀態、筆記、文件掛上去，分散的多個職缺連結併進來。來源：https://github.com/Muatasim-Aswad/job-tracker 、https://github.com/bgoleno/opportun
- 常規化而非衝刺：每天固定時段投遞＋每週回顧轉換率，比一天海投 30 件可持續。來源：https://dev.to/shyam_48dcb5013cb431017d7/job-hunting-as-a-developer-build-a-routine-not-a-daily-sprint-35gi
- 斜槓／創業評估：用每週可投入時數與最小可行驗證（先接一單或先賣一份）評估，不在本輪查到權威來源，標「未查證」。

### 3. 典型情境觸發

- 時間型：如果工作日 18:30，就發「今天投了幾件？回個數字，沒投也回 0」。
- 時間型：如果週日晚上，就發本週漏斗三行：投了 N 件、面試邀約 M 個、待跟進 K 個。
- 事件型：如果使用者貼了面試邀約信，就把該機會狀態改 interview 並問「要不要我整理這家的筆記」。
- 事件型：如果使用者說「被刷了」，就記 outcome 並回「這件歸檔。本週轉換率我週日一起算」。
- 地點型：如果到面試地點附近，就發「面試 30 分鐘前：複習職缺一頁筆記」。
- 門檻型：如果連續 14 天沒有新投遞，就發「兩週沒投件了，要把每日目標砍半還是先停一週」。
- 門檻型：如果面試邀約率低於 3% 且投遞超過 30 件，就把「履歷或目標職缺可能要改」排進週檢討。

### 4. 成果怎麼量

- 領先：每週投遞數、每週追蹤的機會有無更新狀態、面試前一晚有無複習筆記。
- 落後：投遞→面試率、面試→offer 率、拿到 offer 所需投遞數（對照 Huntr 分布）。
- 最省力回報：回數字或狀態詞（applied/interview/rejected）；貼信件由抽取更新狀態。

### 5. 專業邊界與安全

- 停止並轉介：勞資糾紛、資遣費與竞業條款解讀轉律師或勞工局；重大職涯轉換的決策只協助整理，不替他下結論；出現憂鬱或自我傷害訊號轉介心理專業。
- 敏感度：履歷含姓名、電話、任職史與薪資期望，屬個資。投遞追蹤資料存本機；送雲端 AI 比對職缺前先去掉聯絡資訊。ai-job-search README 同此要求（tracked files 不放 contact details）。

### 6. 社群經驗：為什麼放棄

- 流程繁瑣直接放棄：92% 求職者曾因申請流程太煩而棄投，最大痛點是手動填表（30%）與逐份客製履歷（29%）。https://www.cpapracticeadvisor.com/2026/11/25/92-of-job-seekers-quit-tedious-applications/194670/
- 幽靈職缺與假面試消磨意志：多輪面試後發現職缺根本不存在，求職者直接停投。https://reddit.sentinel-team.org/posts/1qerenj/snapshots/2026-01-16T22%3A50%3A11.809664Z
- 試算表超過 200 列就失控：追蹤本身變成第二份工作，是最常聽到的中斷點。https://thedatahustle.beehiiv.com/p/how-to-treat-your-job-search-like

## 跨領域共通點

- 共用資料欄位：一條規律的 `cue／anchor／action／guard／outcome／goal_ref` 四域通用；一筆「紀錄」四域都長成 `日期＋類型＋數值或狀態＋來源（手動／匯入／API）`。
- 共用檢討週期：日提醒即時、週檢討對照目標、月檢討調門檻，三層四域一致。期限型領域（法務）在期限前 14/7/1 天加一道。
- 衝突點與優先序：
  - 求職衝刺 vs 運動時段搶同一個晚上：法務期限與健康睡眠是硬邊界，事業與財務是可壓縮項。衝突時先保睡眠與期限，事業改砍單日目標量不砍頻率。
  - 記帳與飲食記錄都想在飯後觸發：同一個 anchor 最多綁一條規律，第二條換到「結帳後」或「洗碗後」。
  - 每日提醒總量：四域合計不得超過全域上限（PLAN 預設 5 則），法務期限類提醒不佔額度但每案每天至多一則。
  - 優先序建議：法務期限（miss 有外部後果）＞健康危機訊號＞財務門檻（超支、預備金不足）＞事業與健康常規。

## 查詢紀錄

- `gh search repos`（--sort stars --limit 5–6）：`wger fitness`（6）、`apple health export`（6）、`health tracker cli`（6）、`quantified self`（6）、`plain text accounting`（6）、`budgeting app selfhosted`（0）、`beancount mcp`（7）、`personal finance cli`（6）、`docket scraper`（6）、`court deadline`（6）、`legal case management`（6）、`deadline tracker legal`（0）、`job search tracker`（6）、`job application tracker`（6）、`career`（6）、`resume cli`（6）、`actual budget`（5）、`firefly iii`（5）、`ynab alternative`（5）、`juriscraper`（5）。
- `gh search repos` 失敗兩次未再試：`courtlistener`、`law firm open source`（回傳非 JSON，疑 secondary rate limit），改用 `gh api` 直查 freelawproject。
- `gh api repos/<o>/<r>`：28 個 repo 取 stars／license／pushedAt／description；`gh api …/license` 複查 7 個 NOASSERTION／無 LICENSE 專案。
- `gh api …/readme`（raw）：24 個 repo 抓資料來源與設計細節。
- 網頁搜尋：`wearable fitness tracker abandonment rate study Endeavour Partners`、`why people stop calorie tracking app reddit`、`client confidential data generative AI attorney client privilege waiver risk`、`ABA profile legal malpractice claims failure to calendar`、`50/30/20 budget rule zero-based FIRE emergency fund`、`why people quit budgeting apps reddit`、`job search funnel applications per interview statistics`、`FITT principle ACSM transtheoretical model`、`gave up tracking job applications spreadsheet reddit`、`solo lawyers pro se abandon case management software`。
- 想查但沒查到：斜槓／創業可行性評估的權威框架來源（標「未查證」）；台灣本地法院期限計算工具（找到的都是美國 FRCP 體系）。
