# PROGRESS

## 完成
- 已 clone 倉庫並確認現況：只有計畫書與研究，無實作。

## 下一步
- 已補齊 SKILL.md、references、四個領域包與 adapter 文件。
- 修正每日上限跨檢查點計數與法務期限誤壓其他案件；18 個 unittest、py_compile、template validate 全過。
- Hermes adapter 依本機 `hermes cron create --help` 修正為 positional schedule＋`~/.hermes/scripts/` wrapper；18 個 unittest 仍全過。
- fixindex 已記 2 筆設計缺陷；wheel 使用既有有效卡，不重複登記。

## 試過失敗的
- 無。
- `lh.py` 初版與 13 個 unittest 已通過：`Ran 13 tests ... OK`。

- v1.5 大改造：主動關心 care（實驗期中/到期、週檢討、停滯專案，每次最多一則且佔每日上限）、experiments 前後對照、review 週摘要指令；顧問建議不加重金問責。24 tests OK。
