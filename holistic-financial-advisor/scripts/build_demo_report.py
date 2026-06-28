#!/usr/bin/env python3
"""Build clearly labeled demonstration reports from bundled HTML templates."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "assets" / "report-template.html"
VARIANTS = {
    "dashboard": (ROOT / "assets" / "report-template-dashboard.html", "示範-專業儀表板風.html"),
    "warm": (ROOT / "assets" / "report-template-warm.html", "示範-溫暖顧問風.html"),
    "evidence-ledger": (ROOT / "assets" / "report-template-evidence-ledger.html", "示範-證據帳本風.html"),
    "midnight-console": (ROOT / "assets" / "report-template-midnight-console.html", "示範-深夜決策台風.html"),
    "life-book": (ROOT / "assets" / "report-template-life-book.html", "示範-人生規劃書風.html"),
}


def metric(label, value, note, state=""):
    return f'<article class="metric {state}"><span class="label">{label}</span><strong>{value}</strong><p>{note}</p></article>'


def risk(level, title, text, high=False):
    cls = "tag high" if high else "tag"
    return f'<article class="risk"><span class="{cls}">{level}</span><div><h3>{title}</h3><p>{text}</p></div></article>'


def diagnosis(overall, good, watch, logic):
    good_items = "".join(f"<li>{item}</li>" for item in good)
    watch_items = "".join(f"<li>{item}</li>" for item in watch)
    logic_items = "".join(f"<li>{item}</li>" for item in logic)
    return (
        f"<h3>整體判斷</h3><p>{overall}</p>"
        '<div class="diagnosis-grid">'
        f'<div class="panel"><span class="tag good">做得好的地方</span><ul>{good_items}</ul></div>'
        f'<div class="panel"><span class="tag high">需要警覺的地方</span><ul>{watch_items}</ul></div>'
        "</div>"
        f'<div class="panel" style="margin-top:14px"><span class="tag">建議排序邏輯</span><ul>{logic_items}</ul></div>'
    )


def action(index, title, reason, steps):
    items = "".join(f"<li>{step}</li>" for step in steps)
    return f'<article class="action"><div><div class="action-index">{index:02d}</div><span class="tag">Priority</span></div><div><h3>{title}</h3><p>{reason}</p><ul>{items}</ul></div></article>'


def phase(label, title, text):
    return f'<article class="phase"><span class="label">{label}</span><b>{title}</b><p>{text}</p></article>'


def demo_values():
    protection_placeholder = """
      <div style="display:grid;grid-template-columns:minmax(260px,.8fr) minmax(300px,1.2fr);gap:24px;align-items:center">
        <svg viewBox="0 0 360 360" role="img" aria-labelledby="radar-title radar-desc" style="width:100%;max-width:420px;margin:auto">
          <title id="radar-title">保障雷達圖骨架</title>
          <desc id="radar-desc">示範資料未提供目前保額，因此八軸目前覆蓋率均按 0% 計算；建議需求為 100%。</desc>
          <g fill="none" stroke="currentColor" opacity=".22">
            <polygon points="180,36 282,78 324,180 282,282 180,324 78,282 36,180 78,78"/>
            <polygon points="180,72 256,104 288,180 256,256 180,288 104,256 72,180 104,104"/>
            <polygon points="180,108 231,129 252,180 231,231 180,252 129,231 108,180 129,129"/>
            <path d="M180 36V324M36 180H324M78 78L282 282M282 78L78 282"/>
          </g>
          <polygon points="180,36 282,78 324,180 282,282 180,324 78,282 36,180 78,78" fill="none" stroke="#9b3f32" stroke-width="2" stroke-dasharray="6 5"/>
          <circle cx="180" cy="180" r="4" fill="#1f684f"/>
          <text x="180" y="174" text-anchor="middle" fill="currentColor" font-size="16">目前覆蓋率 0%</text>
          <text x="180" y="198" text-anchor="middle" fill="currentColor" font-size="12" opacity=".65">未提供，按 0 計算，仍待確認</text>
        </svg>
        <div><h3>保障明細將顯示在這裡</h3><p>實際報告會依壽險、意外、定額醫療、實支醫療、癌症 / 重大傷病、失能 / 長照與退休生存給付，列出目前保障、建議需求與尚缺金額。</p><p><strong>空白目前保障按 0 計算，但仍標示 missing，不宣稱已確認沒有保障。</strong></p></div>
      </div>
    """
    return {
        "{{REPORT_TITLE}}": "家庭理財行動報告",
        "{{EXECUTIVE_SUMMARY}}": "這是一份使用虛構資料製作的示範報告。案例家庭有正現金流，但預備金不足、投資集中且退休目標尚未完成量化；最重要的不是追求更高報酬，而是先建立可承受意外與市場下跌的財務底盤。",
        "{{AS_OF}}": "2026-06-15（示範）",
        "{{CURRENCY}}": "TWD",
        "{{SCOPE}}": "雙薪家庭 / 虛構案例",
        "{{COMPLETENESS}}": "78% / 尚有待確認項目",
        "{{METRICS}}": "".join([
            metric("每月結餘", "NT$ 23,000", "稅後收入扣除支出、債務付款與年度支出月攤。", "good"),
            metric("儲蓄率", "20.9%", "具備改善空間，需先分配至預備金與目標帳戶。", "good"),
            metric("淨資產", "NT$ 5.56M", "包含自住房估值；流動資產占比偏低。"),
            metric("預備金月數", "2.1 個月", "低於此家庭收入與扶養責任所需的緩衝。", "bad"),
            metric("債務付款率", "28.2%", "房貸為主；應執行升息與收入中斷測試。", "warn"),
            metric("最大單一投資", "46%", "雇主股票集中度高，收入與資產風險重疊。", "bad"),
        ]),
        "{{DIAGNOSIS}}": diagnosis(
            "這個虛構家庭不是失控狀態，因為每月仍有正結餘，也已累積一定淨資產；但財務底盤尚未穩，主要問題集中在流動性不足、保障缺口未量化，以及投資與收入風險重疊。若直接提高投資金額，反而可能在收入中斷或市場下跌時被迫賣出資產。",
            [
                "收入扣除支出與債務付款後仍有約 NT$23,000 的月結餘，代表有調整與重建制度的空間。",
                "家庭已累積淨資產，並非從零開始；若能重新分配流動性、保障與投資集中度，改善效果會很明顯。",
                "已有投資與退休意識，適合進一步用投資政策書和分帳制度降低行為風險。",
            ],
            [
                "緊急預備金約 2.1 個月，低於雙薪家庭加房貸與扶養責任所需的緩衝；收入中斷時容易被迫借款或賣出投資。",
                "雇主股票占投資資產 46%，使工作收入與投資資產同時暴露在同一家公司風險下。",
                "保障資料尚未完整，無法確認主要收入來源中斷、失能或重大醫療時的家庭缺口。",
                "教育與退休目標尚未分帳，短期支出可能侵蝕長期退休資金。",
            ],
            [
                "因此第一順位不是追求更高報酬，而是補足預備金與確認保障缺口。",
                "第二順位是降低單一雇主股票集中度，避免收入與資產同時受損。",
                "第三順位才是把教育、退休與長期投資制度化，讓正現金流持續轉成可追蹤的目標資金。",
            ],
        ),
        "{{RISKS}}": "".join([
            risk("High", "收入中斷時的緩衝不足", "可動用現金約只能支應 2.1 個月必要支出；若主要收入停止，家庭可能被迫使用信用或在不利時點賣出投資。", True),
            risk("High", "收入與投資同時集中於同一雇主", "雇主股票占投資資產 46%。公司營運不佳時，工作收入與資產價值可能同時受損。", True),
            risk("Medium", "家庭保障缺口尚未量化", "已有保單但尚未取得失能、重大醫療與壽險完整保額，無法確認經濟支柱中斷後的缺口。"),
            risk("Medium", "退休與教育目標互相競爭", "兩個目標尚未建立優先順序與分帳，可能因短期教育支出犧牲長期退休資金。"),
        ]),
        "{{PROTECTION_DIAGNOSIS}}": protection_placeholder,
        "{{ACTIONS}}": "".join([
            action(1, "將預備金補至至少 6 個月必要支出", "這是所有投資與重大支出計畫的前置條件。", ["7 天內開立獨立預備金帳戶。", "每月自動轉入 NT$ 18,000，直到達到目標。", "預備金只放高流動、低波動工具。"]),
            action(2, "完成家庭保障缺口盤點", "失能或重病可能同時中斷收入並增加照護支出。", ["整理社會保險、公司團保與商業保單。", "以房貸、扶養年數與每月家庭缺口估算需求。", "調整前先確認健康告知、條款與既有保單權益。"]),
            action(3, "降低雇主股票集中度", "收入與投資集中於同一公司會放大單一事件衝擊。", ["先設定可接受的單一標的上限。", "規劃分批降低集中度，注意稅務與交易限制。", "將資金轉向與目標期限一致的分散配置。"]),
            action(4, "為教育與退休建立獨立目標帳戶", "不同期限的資金不應承擔相同風險。", ["確認教育目標的最低可接受版本與日期。", "退休資金保持長期投入，不以短期支出任意挪用。", "每季追蹤兩個目標的達成率。"]),
            action(5, "完成房貸升息與收入中斷壓力測試", "債務付款率目前可控，但流動性不足會放大升息風險。", ["測試利率增加 1、2、3 個百分點。", "測試單一收入中斷 6 個月。", "寫下縮減支出、延後目標與變現資產的順序。"]),
            action(6, "建立投資政策書與年度再平衡規則", "把市場波動時的決策提前寫好，降低情緒交易。", ["寫明目標、期限、配置、最大可承受跌幅與禁止行為。", "設定每年固定日期或偏離門檻再平衡。", "累積期將配息再投入。"]),
            action(7, "把退休生活與長照納入年度家庭會議", "退休不只是一個金額，也包含居住、健康、照護與人生安排。", ["描繪退休後理想的一週。", "以保守、中性、樂觀三情境試算。", "每年更新退休支出、制度收入與長照偏好。"]),
        ]),
        "{{TIMELINE}}": "".join([
            phase("7 天止血", "把現況變得可見", "開立預備金帳戶、停止增加集中投資、整理所有保單與負債資料。"),
            phase("30 天制度", "建立自動化", "設定先存後花、年度支出準備金、目標分帳與文件整理流程。"),
            phase("90 天配置", "完成風險與投資調整", "完成保障缺口、壓力測試、集中度降低計畫與投資政策書。"),
            phase("365 天追蹤", "用回顧取代猜測", "每季追蹤目標；每年重做資產負債、保險、稅務、投資與退休檢視。"),
        ]),
        "{{NOTES}}": "<strong>這是虛構示範資料，不是任何人的個人建議。</strong> 報告假設家庭稅後月收入 NT$110,000、必要支出 NT$52,000、彈性支出 NT$22,000、債務付款 NT$31,000，另有年度支出月攤 NT$5,000。保單條款、退休制度收入、教育目標金額與稅務狀況仍待確認。所有法規、稅率、保險與金融商品資訊在實際決策前均需查核最新官方資料。",
    }


def build(template, output, values):
    html = template.read_text(encoding="utf-8")
    for placeholder, value in values.items():
        html = html.replace(placeholder, value)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html, encoding="utf-8")
    print(output)


def build_showcase(output_dir):
    options = [
        ("課程編輯風", "示範-課程編輯風.html", "安靜、編輯式閱讀"),
        ("專業儀表板風", "示範-專業儀表板風.html", "卡片化指標與快速掃讀"),
        ("溫暖顧問風", "示範-溫暖顧問風.html", "柔和、家庭溝通導向"),
        ("證據帳本風", "示範-證據帳本風.html", "資料密度與列印優先"),
        ("深夜決策台風", "示範-深夜決策台風.html", "深色、工具感與快速導覽"),
        ("人生規劃書風", "示範-人生規劃書風.html", "長文閱讀與家庭敘事"),
    ]
    buttons = "".join(
        f'<button data-src="{src}" aria-pressed="{str(index == 0).lower()}"><b>{name}</b><span>{note}</span></button>'
        for index, (name, src, note) in enumerate(options)
    )
    showcase = f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>理財報告模板 v0 比較</title><style>
      *{{box-sizing:border-box}}body{{margin:0;background:#111;color:#fff;font-family:"Noto Sans TC","PingFang TC",sans-serif}}.bar{{position:fixed;inset:0 0 auto;z-index:10;padding:10px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;background:rgba(10,10,10,.94);border-bottom:1px solid #333}}button{{min-height:64px;text-align:left;padding:10px 14px;border:1px solid #333;border-radius:8px;background:#191919;color:#aaa;cursor:pointer}}button:hover,button:focus{{border-color:#777}}button[aria-pressed="true"]{{background:#f4efe3;color:#181818;border-color:#f4efe3}}button b,button span{{display:block}}button span{{font-size:11px;margin-top:4px;opacity:.7}}iframe{{position:fixed;inset:85px 0 0;width:100%;height:calc(100vh - 85px);border:0;background:white}}@media(max-width:720px){{.bar{{grid-template-columns:1fr;padding:6px}}button{{min-height:42px}}button span{{display:none}}iframe{{inset:151px 0 0;height:calc(100vh - 151px)}}}}</style></head><body><div class="bar">{buttons}</div><iframe title="模板預覽" src="{options[0][1]}"></iframe><script>const frame=document.querySelector('iframe');document.querySelectorAll('button').forEach(button=>button.addEventListener('click',()=>{{document.querySelectorAll('button').forEach(item=>item.setAttribute('aria-pressed','false'));button.setAttribute('aria-pressed','true');frame.src=button.dataset.src;frame.title=button.querySelector('b').textContent;}}));</script></body></html>"""
    output = output_dir / "理財報告模板比較.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(showcase, encoding="utf-8")
    print(output)


def main():
    parser = argparse.ArgumentParser(description="Build reports from bundled fictional demo data.")
    parser.add_argument("--all", action="store_true", help="Build all six template variants and a comparison page")
    parser.add_argument("--output-dir", type=Path, default=Path.cwd() / "output", help="Destination directory (default: ./output)")
    args = parser.parse_args()
    values = demo_values()
    build(TEMPLATE, args.output_dir / "示範-課程編輯風.html", values)
    if args.all:
        for template, filename in VARIANTS.values():
            build(template, args.output_dir / filename, values)
        build_showcase(args.output_dir)


if __name__ == "__main__":
    main()
