# 南美國小版分車測試紀錄

測試日期：2026-12-11
測試方式：`python3 tests/test_classify.py`，只測 `scripts/fetch_jamf.py` 的 `classify()`，用假資料，不連真實 Jamf，不放任何密碼。

## 結果

共 30 例，全部通過，失敗 0 例。

| 名稱 | 分到 | 格號 | kind |
|---|---|---|---|
| NMPS-A01 | A車 | 1 | student |
| NMPS-B15 | B車 | 15 | student |
| NMPS-C29 | C車 | 29 | student |
| NMPS-C30 | C車 | 30 | student |
| NMPS-T01 | 老師機 | 1 | teacher |
| NMPS-T08 | 老師機 | 8 | teacher |
| iPad 003 | D車 | 3 | student |
| iPad 011 | D車 | 11 | student |
| iPad 031 | E車 | 1 | student |
| iPad 038 | E車 | 8 | student |
| iPad 061 | F車 | 1 | student |
| iPad 121 | H車 | 1 | student |
| iPad 201 | J車 | 21 | student |
| iPad 301 | N車 | 1 | student |
| iPad 330 | N車 | 30 | student |
| iPad 090 | F車 | 30 | student |
| iPad 150 | H車 | 30 | student |
| iPad 180 | I車 | 30 | student |
| iPad 210 | J車 | 30 | student |
| iPad 240 | K車 | 30 | student |
| iPad 270 | L車 | 30 | student |
| iPad 300 | M車 | 30 | student |
| NMPS-C29（使用者名稱）+ iPad 029（裝置名稱） | C車 | 29 | student |
| iPad 029（使用者名稱）+ NMPS-C29（裝置名稱） | C車 | 29 | student |
| NMPS-A-01 | A車 | 1 | student |
| A01 | A車 | 1 | student |
| B01 | B車 | 1 | student |
| T01 | 老師機 | 1 | teacher |
| 未知平板 | 其他 | — | other |
| iPad 999 | 其他 | — | other |

另外檢查：`python3 -m py_compile scripts/fetch_jamf.py` 通過，`config.json` 是合法 JSON。

## 尚未實測的事

- 還沒連真實 Jamf 抓資料，第一次執行要在 GitHub Actions 上跑才算數。
- 還沒確認 Jamf 裡 A車、B車的完整名稱是否真的是 NMPS-A01、NMPS-B01（使用者已口頭確認是，第一次執行後請在網頁確認總數、各車分組、「其他」裡沒有該分到車上的平板）。
- 學校完整全名尚未確認，`config.json` 的 fullName 目前先用「南美國小」，日後可改。
