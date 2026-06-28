#!/usr/bin/env python3
"""Check completeness and structure of the bundled Markdown financial intake."""

import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "## 0. 本次希望解決的問題",
    "## 1. 家庭、人生階段與責任",
    "## 2. 財務與人生目標",
    "## 3. 每月收入與現金流",
    "## 4. 資產盤點",
    "## 5. 負債與信用",
    "## 7. 保險與家庭風險",
    "## 8. 稅務、法律與文件",
    "## 9. 投資盤點與行為",
    "## 10. 退休生活與長照",
    "## 12. 信用報告與貸款規劃（台灣）",
    "## 14. 房產與居住決策（有房產或購屋規劃者填寫）",
    "## 15. 企業主、自營工作與接案（適用者填寫）",
    "## 16. 補充截圖、PDF 與其他財務資料",
]

REQUIRED_PARAMETERS = [
    "profile_version",
    "as_of",
    "currency",
    "jurisdiction",
    "planning_scope",
    "output_folder",
    "report_filename",
    "report_style",
]

CRITICAL_LABELS = [
    "每月稅後收入合計",
    "每月必要支出合計",
    "每月可調整支出合計",
    "可立即使用且專供緊急狀況的金額",
    "資產總額",
    "負債總額",
    "希望可選擇退休的年齡",
    "退休每月生活費",
]


def label_is_unfilled(text, label):
    found = False
    for line in text.splitlines():
        if label in line:
            found = True
            if "待填" in line or "未知" in line:
                return True
    return not found


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_markdown_intake.py path/to/intake.md")

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    missing_sections = [section for section in REQUIRED_SECTIONS if section not in text]
    missing_parameters = [
        key for key in REQUIRED_PARAMETERS
        if not re.search(rf"(?m)^{re.escape(key)}:\s*.+$", text)
    ]
    unresolved = len(re.findall(r"待填", text))
    critical_unfilled = [label for label in CRITICAL_LABELS if label_is_unfilled(text, label)]
    urgent_yes = [
        line.strip()
        for line in text.splitlines()
        if line.startswith("| 是否") and re.search(r"\|\s*是\s*\|", line)
    ]
    goal_section = text.split("## 2. 財務與人生目標", 1)[-1].split("## 3.", 1)[0]
    goal_rows = [
        line for line in goal_section.splitlines()
        if line.startswith("| ")
        and line.count("|") >= 9
        and "目標名稱" not in line
        and "---" not in line
        and "待填" not in line
        and "未知" not in line
    ]

    print(f"檔案：{path}")
    print(f"缺少必要章節：{len(missing_sections)}")
    for item in missing_sections:
        print(f"- {item}")
    print(f"缺少必要參數：{len(missing_parameters)}")
    for item in missing_parameters:
        print(f"- {item}")
    print(f"尚有「待填」標記：{unresolved}")
    print(f"關鍵欄位未完成：{len(critical_unfilled)}")
    for item in critical_unfilled:
        print(f"- {item}")
    print(f"偵測到急迫風險回答「是」：{len(urgent_yes)}")
    for item in urgent_yes:
        print(f"- {item}")
    print(f"可辨識的已填目標列：約 {len(goal_rows)}")
    ready = not missing_sections and not missing_parameters and not critical_unfilled and len(goal_rows) >= 3
    print(f"可進行完整分析：{'是' if ready else '否，建議先補齊關鍵欄位；仍可做初步健檢'}")


if __name__ == "__main__":
    main()
