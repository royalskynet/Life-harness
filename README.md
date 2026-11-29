# Life-harness

Agent Skill（Meta Muse 與 Hermes Agent 共用）：把使用者想要的生活規律與理想狀態，轉成「情境觸發 → 提醒 → 回饋」規則，交給 agent 原生排程執行。

## 內容

- `skills/life-harness/SKILL.md`：agent 進入點。
- `skills/life-harness/scripts/lh.py`：純標準函式庫的 validate／decide／record／stats／audit。
- `skills/life-harness/references/`：訪談、四層模型、回饋、兩個 adapter、安全邊界、四個領域包。
- `skills/life-harness/templates/state.json`：可 validate 的狀態範本。
- `tests/test_lh.py`：本機驗收測試。
- `docs/PLAN.md`：產品計畫與能力矩陣。

## 本機驗收

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile skills/life-harness/scripts/lh.py
python3 skills/life-harness/scripts/lh.py validate skills/life-harness/templates/state.json
```

## 安裝

Hermes：`npx skills add royalskynet/Life-harness --agent hermes-agent`。

Muse：把 `skills/life-harness/` 放到 `~/workspace/skills/life-harness/`；詳細說法與 P0 探測見 `skills/life-harness/references/adapter-muse.md`。

使用者資料不進 repo：Hermes 放 `~/.life-harness/state.json`，Muse 放 `~/workspace/life-harness/state.json`。
