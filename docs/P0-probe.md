# P0 探測指令

目的：把 [PLAN.md](PLAN.md) 第 6 節表格裡的「推測」「未知」換成實測結果。全部做完約 20 分鐘，其中 15 分鐘是等排程觸發。

探測不存任何個人資料，結束後會清掉。

## A. 貼給 Muse（整段複製）

```
我要測試你的幾項能力，請照順序做。每一項回報「可」或「不可」，並貼出原始輸出或錯誤訊息。不要安裝任何東西，不要猜；做不到就直接說做不到。

1. 環境
   執行並貼出輸出：
   ls /opt/hatch/skills/ ~/workspace/skills/
   python3 --version

2. 抓 repo
   a. 執行 git ls-remote https://github.com/octocat/Hello-World ，回報成功或失敗。
   b. 執行 git ls-remote https://github.com/royalskynet/Life-harness ，回報成功或失敗。這個 repo 是私有的，失敗是預期中的，我要看錯誤訊息原文。
   c. 你有沒有辦法用我的 GitHub 授權讀私有 repo？有的話說明要我做什麼。

3. 排程跑腳本
   建立 ~/workspace/lh-probe/probe.py，內容是把目前的 UTC 時間加一行寫進 ~/workspace/lh-probe/log.txt。只用 Python 標準函式庫。
   然後建立一個 5 分鐘後執行一次的排程，任務是：「執行 python3 ~/workspace/lh-probe/probe.py，然後把 log.txt 的最後一行回報給我。」
   回報：排程建立時你用了什麼工具、我需要按幾次同意。

4. 不通知
   再建立一個 10 分鐘後執行一次的排程，任務是：「讀 ~/workspace/lh-probe/log.txt。如果檔案只有一行，就在檔案加一行 silent-check，不要發任何訊息給我。」
   回報：排程任務有沒有任何方法保證不發訊息？有的話是什麼。

5. 地點
   你能不能建立「我靠近某個地點時提醒我」的提醒？能的話說明用哪個工具、需要哪些權限；不能就說不能。這一項不要真的建立。

6. 目標
   用 user_goal 建立一個目標，名稱「LH probe（可刪）」，讀回來貼給我看，然後刪除或標記完成。回報三個動作各自成功或失敗。

最後把 1 到 6 的結果整理成一張表：項目、可或不可、原始輸出。
```

## B. 15 分鐘後自己確認，再貼第二段

先記下兩件事：
- 第 3 項：5 分鐘時有沒有收到訊息，內容是不是一行時間。
- 第 4 項：10 分鐘時有沒有收到訊息。沒收到才算通過。

然後貼給 Muse：

```
貼出 ~/workspace/lh-probe/log.txt 的全部內容。然後刪除 ~/workspace/lh-probe/ 整個目錄，並確認剛才兩個排程都已經不存在。
```

`log.txt` 應該有兩行：一行時間、一行 `silent-check`。只有時間那一行，代表第二個排程沒跑或沒寫檔。

## C. Hermes 端

指令語法以官方文件為準：https://hermes-agent.nousresearch.com/docs/user-guide/features/cron

1. 建一個 `--no-agent --script` 的排程，腳本不輸出任何東西。確認 Telegram 沒有收到訊息。
2. 同一個排程改成輸出一行字。確認 Telegram 收到。
3. 兩個都確認後刪掉排程。

## D. 回報

把 A 的結果表、B 的兩個觀察、C 的兩個觀察貼回來。第 6 節表格會依此改寫，並決定 Muse 走腳本版還是純對話降級版。

## E. 同一天開始的基線

選一個每天量得到的落後指標，今天開始每天記一筆，不建任何規則。記在哪裡都可以，P6 開始前要有 10 天以上。
