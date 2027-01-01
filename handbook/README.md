# 神經、頭頸、骨骼肌肉放射重點筆記

個人整理，僅供參考；非任何學會或醫院的官方文件。

- 神經：https://cxrfile39-cell.github.io/neuro-hn-msk-board/handbook/neuro.html （[Markdown](HANDBOOK_neuro.md)）
- 頭頸：https://cxrfile39-cell.github.io/neuro-hn-msk-board/handbook/hn.html （[Markdown](HANDBOOK_hn.md)）
- 骨骼肌肉：https://cxrfile39-cell.github.io/neuro-hn-msk-board/handbook/msk.html （[Markdown](HANDBOOK_msk.md)）

## 修改方式

1. 內容寫在 `content_neuro.py`、`content_hn.py`、`content_msk.py`。每一條格式為 `("文字", "來源代號 來源代號")`，表格用 `T(欄名, 列, "來源", "說明")`。
   多句條目逐句標示：來源以 `|` 分組，組數須等於句數；整條只有一筆來源時不必重複寫。
2. 來源代號：純數字為 PubMed PMID（書目在 `refs.json`）；`W_` 開頭為網頁（`web_refs.json`）。
3. 執行 `python3 handbook/build.py` 產生三頁與 Markdown。沒有來源、來源不存在、有未使用的來源，都會停止。

- 只寫實際讀到的內容；數字、門檻、族群須與來源一致。`refs.json` 的 `lv` 是實際讀到的範圍（全文／全文節錄／摘要）。
- 內容用英文，句子要短；章名中英並列。各學會建議不同時要寫明是哪個學會。
- 以放射科判讀為主：章節第一節放影像判讀（檢查與掃描條件、影像表現、鑑別表、量測、報告要寫什麼），指引、試驗與治療放後面。
- `seen.json` 是已評估過的連結，避免每週更新重複處理。
- 基礎影像徵象的條目來自 `radiology-board` 的放射影像重點筆記（2026-12 版），兩邊各自更新。

更新紀錄：2026-12-31 建立。
2026-12-31 以放射科判讀為主加強：29 章補上影像鑑別表、量測與報告重點（129 條），新增 50 篇讀過全文段落的來源。
2026-12-31 補完其餘 23 章的影像判讀節；三個「先看這裡」更新表章不需要判讀節。
2026-12-31 TNM 一律採第九版：鼻咽、口咽、口腔、喉、下咽、唾液腺、甲狀腺；AJCC 仍為第八版的部位已註明。之後新增分期內容也以第九版為準。
2027-01-01 章名下方加上 MRI 原理網站的對應章節連結；對照表在 `mri_links.json`，mri-board 改章節代號時要一起改。

## 放射重點筆記補充（自動同步）
`rad_sync.py` 每週一 12:47（台北，GitHub Actions `rad-sync.yml`）比對「放射重點筆記」對應章節（設定在 `rad_sync.json`），把本筆記尚未收錄的條目連同來源寫成 `rad_<頁>.py`、`rad_refs.json`、`rad_web_refs.json`，`build.py` 會併成「放射重點筆記補充」一章。這些 rad_* 檔由程式產生，請勿手動修改；要收錄某條，直接寫進本筆記的內容檔，下次同步就會自動從補充章移除。
