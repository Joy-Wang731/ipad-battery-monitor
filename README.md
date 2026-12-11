# iPad 電量監控站 — 南美國小版

每 30 分鐘自動從 Jamf Pro 讀取全校 iPad 電量，找出可能「充電線沒插好或壞掉」的平板。不用每天登入 Jamf，打開網頁就知道今天要去檢查哪幾台。

- 學校：南美國小（資訊組），GitHub 帳號：Joy-Wang731
- Jamf：https://twmoetyc034772.jamfcloud.com（放進 Secrets 時結尾不要加 `/`）
- 原專案：https://github.com/cagoooo/ipad-battery-monitor（MIT 授權，石門國小阿凱老師）
- 開源授權：MIT（可以自由使用、修改、分享，請保留 `LICENSE` 裡的原作者標示）
- 不用架主機、不用付費：GitHub Actions 抓資料，GitHub Pages 放網頁，Google Apps Script 當鬧鐘

> 注意：原專案預設是每 30 分鐘抓一次。你上傳的版本寫每 15 分鐘，兩者不同，本版先跟原專案一樣用 30 分鐘。如果要改成 15 分鐘，把 `gas/Code.gs` 的 `EVERY_MINUTES` 改成 15，並在 GitHub Variables 把 `JAMF_UPDATE_INTERVAL_MIN` 設成 15。

## 它會做什麼

1. **每 30 分鐘**登入 Jamf，讀全校平板的電量與回報時間。
2. 每次抓資料時，也請所有平板立刻回報一次電量（選用，開機又連上 Wi-Fi 的平板幾分鐘內就會回報，下一輪就看得到）。
3. 依下表標出有問題的平板，整理成「今天要去檢查的平板」清單和「充電車總覽」。
4. 有新問題時推播到 Google Chat 聊天室（選用）。
5. 點任何一台平板，詳情窗有「🔧 到 Jamf 排查這台」按鈕，另開分頁直接跳到這台在 Jamf 的資產頁。登入由網管自己輸入帳密，監控站不存任何帳密。

| 標記 | 條件（數字都可以在 `config.json` 改） |
|---|---|
| 電量危險 | 低於 20% |
| 電量偏低 | 20–49% |
| 半夜沒充飽 | 學生車平板在 0:00–7:30 回報時不到 80%，而且之後沒有回升到 80%；只要之後電量開始上升（比途中最低點多 2% 以上，代表線插好了），之後的下一輪更新（通常約 30 分鐘）就會自動從清單消失 |
| 連續低電量 | 最新一次回報和「至少 2 小時前」的那次回報都低於 50%，而且沒有回升 |
| 失聯 | 超過 72 小時沒有回報電量，而且也超過 72 小時沒跟 Jamf 聯絡 |
| 電量沒更新 | 超過 72 小時沒有回報電量，但 72 小時內還有跟 Jamf 聯絡 |

## 南美國小的分車

共 14 台車，A 到 N 車，每車 30 格，老師機 8 台：

| 車 | 範圍 | Jamf 名稱例子 |
|---|---|---|
| A車 | A01-A30 | NMPS-A01 |
| B車 | B01-B30 | NMPS-B01 |
| C車 | C01-C30 | NMPS-C29、NMPS-C30 |
| D車 | 1-30 | iPad 003、iPad 011 |
| E車 | 31-60 | iPad 031、iPad 038 |
| F車 | 61-90 | iPad 061 |
| G車 | 91-120 | iPad 091 |
| H車 | 121-150（28 片散借） | iPad 121 |
| I車 | 151-180 | iPad 151 |
| J車 | 181-210 | iPad 201 |
| K車 | 211-240 | iPad 211 |
| L車 | 241-270 | iPad 241 |
| M車 | 271-300 | iPad 271 |
| N車 | 301-330 | iPad 301、iPad 330 |
| 老師機 | T01-T08 | NMPS-T01、NMPS-T08 |

特殊備註（仍列入待檢查，不排除）：
- 011 無法用充電車充電，需另用插座單獨充才充得進去
- 038 無法充電，但已過保
- 201 無法用充電車充電，需另用插座單獨充才充得進去

## 南美國小版改了什麼

原專案的分車只認 `代號-數字`，例如 `STU3-12`。南美國小的名稱是 `NMPS-C29`（無連字號）、`iPad 003`（空格），D 車以後又只有數字範圍，所以只改了分車那一小段程式，其他判斷、推播、歷史紀錄邏輯都沒動：

- `config.json`：校名改成南美國小，`carts` 放字母代號 `NMPS-A`、`NMPS-B`、`NMPS-C`、`NMPS-T`，另加 `numberCarts` 放 D 車到 N 車的數字範圍，`cartOrder` 放 A 到 N 車、老師機的顯示順序。
- `scripts/fetch_jamf.py`：`classify()` 先認字母代號，再認數字範圍，字母優先，避免 `NMPS-C29` 被誤分到 D 車；支援 `NMPS-C29`、`iPad 003`、`NMPS-A-01` 三種寫法。
- `gas/Code.gs`：`REPO` 改成 `Joy-Wang731/ipad-battery-monitor`。
- `site/index.html`：標題和描述改成南美國小，頁尾仍保留原作者致謝。
- 分車測試見 `TESTING.md`，30 例全部通過，測試方式見 `tests/test_classify.py`。

## 列印巡車單

網頁右上角按「🖨️ 列印巡車單」（或直接按 Ctrl+P），會印出 A4 的巡車單：第一頁是今天要檢查的平板清單，附「換線後會充、換一格會充、平板充電孔」勾選欄；後面是每一台充電車的格子圖。要檢查的格子是粗框加 □，電量很久沒更新的是虛線框，每格也用一個字標出問題（危、低、夜、續、久），黑白印表機也看得懂。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `config.json` | **學校名稱、分車規則、判斷門檻。南美國小版已改好** |
| `scripts/fetch_jamf.py` | 從 Jamf 抓資料、判斷問題、推播（只用 Python 標準函式庫） |
| `.github/workflows/monitor.yml` | GitHub 自動流程：抓資料 → 發布網頁 |
| `site/` | 網頁（純 HTML／CSS／JS，讀 `data.json`） |
| `gas/Code.gs` | Apps Script 鬧鐘：每 30 分鐘叫 GitHub 跑一次 |
| `tests/test_classify.py`、`TESTING.md` | 南美國小版分車測試 |

---

## 套用步驟（南美國小）

大約需要 30～60 分鐘。需要：GitHub 帳號 Joy-Wang731、Jamf Pro 管理權限、（選用）一個 Google 帳號。

### ⚠️ 開始前先確認：平板名稱不能有學生姓名

GitHub 免費帳號的網頁一定是**公開的**，知道網址的人都看得到（已設定不讓搜尋引擎收錄）。網頁會顯示 Jamf 裡的**裝置名稱**和**使用者名稱**。

- ✅ 可以：`NMPS-C29`、`iPad 003`、`NMPS-T01`
- ❌ 不行：`王小明的 iPad`、使用者欄位填學生姓名或學號

南美國小目前給的名稱都沒有學生姓名或學號，可以用。

### 步驟 1：複製這個專案

到 https://github.com/cagoooo/ipad-battery-monitor 按右上角綠色的 **Use this template → Create a new repository**，名稱 `ipad-battery-monitor`，選 **Public**，帳號選 Joy-Wang731。

> 用 Fork 也可以，但 Fork 出來的專案預設會關掉自動流程，要到 **Actions** 分頁按「I understand my workflows, go ahead and enable them」。

建立好之後，把本資料夾裡改好的檔案（`config.json`、`scripts/fetch_jamf.py`、`gas/Code.gs`、`site/index.html`、`README.md`、`TESTING.md`、`tests/`）覆蓋／上傳到新 repo，取代範本裡的舊檔。不要改原作者的 repo。

### 步驟 2：Jamf 帳號 — 先用學校管理帳號

南美國小的 Jamf 看不到「設定 → 系統 → API 角色與用戶端」，這是教育部／教育局統一建置的 Jamf 常見情況，學校拿到的管理帳號通常不能自己新增帳號。

所以先用學校的管理帳號密碼。之後如果教育局願意幫忙建一個只讀 API 用戶端，權限只給「讀取行動裝置」和「傳送清查要求」，再改用 `JAMF_CLIENT_ID`／`JAMF_CLIENT_SECRET`，程式會優先用用戶端。

帳密不要貼到對話裡，也不要寫進程式碼。

### 步驟 3：把帳密放進 GitHub Secrets

到你的專案 **Settings → Secrets and variables → Actions**：

**Secrets 分頁**（機密，放進去後沒有人看得到內容）：

| 名稱 | 填什麼 |
|---|---|
| `JAMF_URL` | `https://twmoetyc034772.jamfcloud.com`（結尾不要加 `/`） |
| `JAMF_USER` / `JAMF_PASSWORD` | 學校管理帳號密碼，由你自己貼上 |
| `JAMF_CLIENT_ID` / `JAMF_CLIENT_SECRET` | 之後教育局幫忙建好才填，有設定就優先使用 |
| `GCHAT_WEBHOOK` | 選填：Google Chat 聊天室的 Webhook 網址（步驟 7） |

**Variables 分頁**（一般設定，選用）：

| 名稱 | 填什麼 |
|---|---|
| `JAMF_SEND_UPDATE_INVENTORY` | 填 `1` 就會每隔一段時間請所有平板立刻回報電量 |
| `JAMF_UPDATE_INTERVAL_MIN` | 多久請一次，預設 `30`（分鐘） |

### 步驟 4：改 `config.json`

本版已經改好了，重點是：

- `school`：shortName 南美國小、fullName 目前先用「南美國小」（完整縣市全名日後可改）、team 資訊組。
- `carts`：字母代號 `NMPS-A`、`NMPS-B`、`NMPS-C`、`NMPS-T`。
- `numberCarts`：D 車 1-30、E 車 31-60、F 車 61-90、G 車 91-120、H 車 121-150、I 車 151-180、J 車 181-210、K 車 211-240、L 車 241-270、M 車 271-300、N 車 301-330。
- `thresholds`、`night`：判斷門檻和半夜的時間範圍，不確定就先不要改。

### 步驟 5：開啟網頁發布

到 **Settings → Pages**，**Source** 選 **GitHub Actions**。

### 步驟 6：第一次執行

到 **Actions** 分頁 → 左邊選「iPad 電量監控（每 30 分鐘）」→ **Run workflow**。全新架站第一次執行時，勾選「首次架站且資料檔不存在時，建立空白紀錄」；只有網站的資料檔回應 404 才會建立空白紀錄。大約 1 分鐘後變綠色勾勾，網頁就在：

```
https://Joy-Wang731.github.io/ipad-battery-monitor/
```

變紅色叉叉的話，點進去看是哪一步失敗。最常見的是 Jamf 網址、帳密打錯，或步驟 5 沒開。

### 步驟 7（選用）：Google Chat 推播

在 Google Chat 建一個聊天室 → 聊天室名稱旁的選單 → **應用程式與整合 → Webhook** → 新增，複製網址，存成步驟 3 的 `GCHAT_WEBHOOK`。之後學生機有新問題（電量危險、半夜沒充飽、連續低電量）就會推播。同一台平板只有出現新的問題標記才會再通知，問題解除後又出現也會再通知，不會因為平板每小時回報就重複推播。「半夜沒充飽」每晚各算一次。

要不要推播、推到哪個聊天室，還沒確認，請你決定後再做。

### 步驟 8（建議）：用 Google 鬧鐘取代 GitHub 排程

GitHub 內建的定時執行常常晚好幾個小時才跑，所以原專案改用 Google Apps Script 當鬧鐘：

1. **建 GitHub 金鑰**：GitHub 右上角頭像 → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**
   - Repository access：**Only select repositories**，只選這個專案
   - Permissions：**Actions** 設 **Read and write**，其他都不用
   - 複製產生的金鑰（`github_pat_` 開頭）
2. **建 Apps Script**：到 https://script.google.com 新增專案，把 `gas/Code.gs` 的內容貼進去，`REPO` 已經改成 `Joy-Wang731/ipad-battery-monitor`，不用再改。
3. **存金鑰**：左邊齒輪「專案設定」→ 最下面「指令碼屬性」→ 新增屬性，名稱 `GITHUB_TOKEN`，值貼上金鑰。
4. **啟動**：回到編輯器，上方函式選 `setup` → 執行 → 照畫面按「審查權限 → 允許」。

之後每 30 分鐘會自動觸發。如果金鑰過期，Google 會寄「啟動失敗 HTTP 401」的通知信，到 GitHub 換一把新金鑰、更新指令碼屬性就好。

要不要做這一步，也請你決定後再做。

---

## 隱私與安全

- 帳密只放在 GitHub Secrets 和 Apps Script 指令碼屬性，程式碼裡沒有任何密碼。
- 網頁只顯示裝置名稱、使用者名稱、機型、電量和回報時間，不顯示序號、網路位址、UDID。
- 「到 Jamf 排查」按鈕需要 Jamf 主機網址，所以公開的 `data.json` 會帶有 Jamf 網址（取自 Secret `JAMF_URL`）；這只是登入頁網址，沒有帳密進不去。
- 每台電量紀錄保留 14 天：最近 48 小時的回報全部保留，更舊的每 3 小時留一筆。

## 授權

MIT License，詳見 [`LICENSE`](LICENSE)。原專案歡迎各校改成自己的版本，也歡迎回饋改進建議。

---

Made with ❤️ by [阿凱老師](https://cagoooo.github.io/Akai/)・原專案：桃園市龍潭區石門國民小學；南美國小套用版
