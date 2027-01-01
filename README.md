# Neuro, Head & Neck and MSK Radiology Board

神經放射、頭頸放射與骨骼肌肉放射的最新指引與期刊文章：https://cxrfile39-cell.github.io/neuro-hn-msk-board/

| 檔案 | 內容 | 更新方式 |
|---|---|---|
| `index.html` | 網頁本體（先選神經／頭頸／骨骼肌肉，再選科別） | 改版時才動 |
| `data.json` | 59 個主題的重點指引（含一句繁中重點）、搜尋關鍵字、期刊 | 每週一由 Claude 排程更新 |
| `feed.json`、`abstracts.json` | PubMed 最新文章與摘要 | GitHub Actions 每天自動產生，不要手改 |
| `handbook/` | 三本重點筆記（見 `handbook/README.md`） | 每週一由 Claude 排程更新 |
| `teach/` | 三頁 MRI 教學（神經、頭頸、骨骼肌肉），寫給 resident、fellow、年輕 VS | 改版時才動 |
| `meetings.html`、`meetings.json` | 國際會議時間、地點、投稿截止日 | 每月 2 日由 Claude 排程更新 `meetings.json` |
| `scripts/build_feed.mjs` | 查詢 PubMed 的程式 | |

- Secret `NCBI_API_KEY`（選用）：Settings → Secrets and variables → Actions；沒有也能跑，只是較慢。
- 影像限定詞與四區查詢式同時寫在 `index.html` 與 `scripts/build_feed.mjs`，修改時兩邊要一致。
- `data.json` 的科別代號：第一個字母是領域，`n` 神經（nbr、nsp、nir）、`h` 頭頸（hca、hto、hth）、`m` 骨骼肌肉（mjt、mtb、mtr）。
- `meetings.json` 欄位：n 名稱、s 學會、a 領域（n 神經、h 頭頸、m 骨骼肌肉、i 介入、g 綜合）、b／e 起訖日（日期未定時 b 只寫年份、e 留空）、c 城市（中文＋英文）、v 場地、u 連結、ok（1 官網確認、0 待官網確認）、dl 截止日 [[說明,日期]]、note 備註。
- 內容為篩選整理，請以原文為準，不構成臨床建議。

## MRI 教學（`teach/`）
- 內容：`neuro.js`、`hn.js`、`msk.js`。共用：`teach.js` 介面、`sim.js` 模擬影像、`terms.js` 中英名詞與 MRI 原理連結、`refs.js` 文獻、`teach.css`。
- 每一句、每一列都要標 `[[PMID]]` 或 `[[x]]`（顯示「編」）；只有一筆來源的表格用 `c:"PMID"`。新名詞補進 `terms.js`。
- 「編」只用在真的沒有文獻的句子；步驟清單只在開頭標一次，示意圖說明不標。先查 MRI 原理網站已有的文獻（`W_grande` 等），再查 PubMed。
- 示意圖的英文解剖標示在 `sim.js` 的 `ANA`；單張互動圖有開關，多張圖點圖放大。新增影像種類時要補標示。
- 報告範例用全英文（TECHNIQUE、FINDINGS、IMPRESSION）。
- 影像全部由 `sim.js` 依組織 T1、T2、ADC、脂肪比例用訊號公式計算，不放病人影像或論文圖。
- 改版時更新三個 html、`index.html`（`TV`）、`handbook/template.html` 的 `?v=`，以及 `sw.js` 版本。
- `mri-board/app.js` 的 `FROM`、`SITE` 有這三頁的返回設定（neuromri、hnmri、mskmri）。

製作者：JHC，以 Claude 協助開發

## 顯示與速度規則（2027-01-02，與腹部泌尿婦科站一致）
- 顯影劑寫「商品名（學名）」，例：Primovist（gadoxetate）。筆記內容檔只寫學名，`handbook/build.py` 的 `BRAND` 會自動加商品名；新藥在那裡補一筆。
- MRI sequence 與 phase 名稱全用英文（T1WI、fat-suppressed T2WI、arterial phase、bi-phase CT）。首頁指引重點的中文句子也一樣。
- 手機按鍵文字不可斷行；比較表一列一個選項，第一欄要有欄名。
- `sw.js`：頁面先開手機裡的備份，背景更新後顯示「這一頁有新版，點此更新」。改版時把 `CACHE` 版號加一；改 js／css 時把各頁與 `PRE` 裡的 `?v=` 一起加一。
- `abstracts.json` 很大，點「摘要」才下載，不要改回開頁就載入。
- `reload.js`：App 內每一頁的重新整理鍵與新版提示；`nowrap.js`：數字與單位等不拆行。新頁面都要載入這兩支。
