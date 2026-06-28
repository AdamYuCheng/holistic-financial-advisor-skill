# 全方位財務健診 Skill

這是一個可安裝到 Codex 的繁體中文財務規劃 skill。它會引導使用者整理人生目標與家庭財務資料、辨識風險與資料缺口、進行情境分析，最後產出可列印的單檔 HTML 行動報告。

本專案提供的是教育與規劃輔助，不是持牌投資、保險、稅務或法律意見，也不應取代合格專業人士的個案判斷。

## 功能

- 支援互動訪談、Markdown 盤點表與 Excel 盤點表。
- 涵蓋現金流、資產負債、緊急預備金、債務、信用、保障、投資、退休、房產、稅務、傳承與企業主風險。
- 區分已確認資料、估算、假設、推論與缺失資料。
- 內建六種自包含 HTML 報告模板，可離線開啟及列印成 PDF。
- 內建 Markdown／JSON 完整度檢查工具及虛構示範報告產生器。
- 涉及可能變動的法規、稅率、制度與商品條款時，要求查核最新官方來源與日期。

## 專案結構

```text
holistic-financial-advisor-skill/
├── README.md
├── LICENSE
└── holistic-financial-advisor/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/
    │   ├── intake-template.md
    │   ├── intake-template.xlsx
    │   └── report-template*.html
    ├── references/
    └── scripts/
```

`holistic-financial-advisor/` 是完整 skill 目錄；根目錄文件是給 GitHub 使用者閱讀，不會增加 skill 的執行上下文。

## 安裝

需求：Codex Desktop 或 Codex CLI、Python 3.10 以上。若要直接分析 Excel，執行環境還需要可讀取 `.xlsx` 的試算表能力；沒有時可改用內附 Markdown 模板。

將儲存庫中的 skill 目錄複製到個人 Codex skills：

```bash
mkdir -p ~/.codex/skills
cp -R holistic-financial-advisor ~/.codex/skills/
```

若只想在單一專案使用，放到該專案：

```bash
mkdir -p .codex/skills
cp -R holistic-financial-advisor .codex/skills/
```

安裝後重新開啟 Codex 工作階段，並用下列方式觸發：

```text
使用 $holistic-financial-advisor 引導我完成全方位財務健診。
```

## 建議使用流程

1. 請 Codex 從 `assets/intake-template.md` 或 `assets/intake-template.xlsx` 複製一份空白模板到目前專案。
2. 在副本中填資料；不知道的項目保留「待填」或標成 `missing`，不要為了完整而猜數字。
3. 不要填姓名、身分證字號、帳號、完整地址、保單號碼、條碼或其他不必要的識別資料。
4. 將填好的檔案交給 skill，先做完整度與急迫風險檢查，再確認一頁式摘要。
5. 要求產出 HTML 報告，並指定報告風格；未指定時使用「課程編輯風」。
6. 對稅務、保險、退休制度、信用與法規結論，確認報告附有最新官方來源及查核日期。

範例：

```text
使用 $holistic-financial-advisor 讀取 ./我的財務盤點.xlsx。
先列出資料完整度、矛盾與最重要的 3 至 5 個缺口；我確認摘要後，再以證據帳本風產出 output/財務健診報告.html。
```

## 內附工具

以下命令皆使用 Python 標準函式庫，不需另外 `pip install`：

```bash
# 檢查 Markdown 盤點表
python3 holistic-financial-advisor/scripts/check_markdown_intake.py path/to/intake.md

# 檢查符合 references/intake-schema.md 的 JSON
python3 holistic-financial-advisor/scripts/check_intake.py path/to/intake.json

# 以虛構資料產生六種 HTML 範例與比較頁
python3 holistic-financial-advisor/scripts/build_demo_report.py --all --output-dir ./output
```

示範資料只用於檢查模板，不應當成真實個案建議或目前法規依據。

## 報告風格

- 課程編輯風
- 專業儀表板風
- 溫暖顧問風
- 證據帳本風
- 深夜決策台風
- 人生規劃書風

所有模板均為單檔 HTML，不依賴 CDN、遠端字型或 JavaScript 套件。

## 隱私與安全

- 財務資料預設只應留在使用者控制的工作區。
- 上傳任何附件前，先遮蔽識別資訊；skill 也不得在報告中重現帳號、證號、保單號碼等資料。
- 不要把填寫後的盤點表、報告或附件提交到 Git。根目錄 `.gitignore` 已排除常見輸出與個人資料資料夾，但仍應在每次 commit 前人工檢查 `git diff --cached`。
- 不保證報酬、不預測短期市場，也不應直接替使用者執行交易或購買金融商品。

## 公開版本說明

本儲存庫是由原始工作區整理出的公開副本。實際個人報告、填寫後的 Excel、財務截圖、影音逐字稿、簡報、快取檔與含硬編碼個人資料的報告產生器均未納入。

## 授權

程式碼與本儲存庫原創內容採 MIT License。若你要加入第三方教材、法規資料、圖片、字型或品牌素材，請先確認各自的授權與再散布條件。
