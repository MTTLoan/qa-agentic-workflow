"""Export QA pipeline markdown deliverables to one consolidated Excel workbook.

Gom 3 file markdown do pipeline qa-workflow sinh ra thành 1 file .xlsx 3 sheet:
    Risks       <- Data/Risk-Analysis_<Module>.md  (bang RISK + bang GAP, them cot Type)
    Test_Cases  <- Data/Test-Cases_<Module>.md     (bang 18 cot, nhan dien qua header TC_ID)
    UAT_Script  <- Data/UAT-Script_<Module>.md     (bang 9 cot, nhan dien qua header US-ID)

Usage:
    python export_excel.py --module ArcShare
    python export_excel.py --module ArcShare --data-dir Data --out Data/QA-Deliverables_ArcShare.xlsx
    python export_excel.py --risk r.md --tc t.md --uat u.md --out out.xlsx

Thieu file nao thi bo qua sheet do (WARN); khong tim thay bang nao hop le -> exit 2.
"""

import argparse
import os
import re
import sys

# Python cai o root o dia (vd D:\) tinh sys.prefix = "D:" -> site-packages thanh
# duong dan drive-relative "D:Lib\site-packages" va khong bao gio duoc nap.
# Chen duong dan tuyet doi truoc khi import openpyxl.
_sp = os.path.join(os.path.dirname(sys.executable), "Lib", "site-packages")
if os.path.isdir(_sp) and _sp not in sys.path:
    sys.path.insert(0, _sp)

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit(
        "ERROR: thieu thu vien openpyxl. Cai bang:\n"
        "  python -m pip install openpyxl\n"
        "(neu pip bao 'No module named pip': chay "
        "$env:PYTHONPATH='<PythonDir>\\Lib\\site-packages' truoc, roi cai lai)"
    )

SEPARATOR_RE = re.compile(r"\|(?:\s*:?-+:?\s*\|)+\s*$")
BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


# ---------------------------------------------------------------- markdown ---

def read_text(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return f.read()


def split_row(line):
    line = line.strip().strip("|")
    line = line.replace("\\|", "\x00")
    return [c.replace("\x00", "|").strip() for c in line.split("|")]


def clean_cell(text):
    text = BR_RE.sub("\n", text)
    text = text.replace("**", "")
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", text)
    return text.strip()


def parse_tables(text):
    """Tra ve list (headers, rows) cho moi bang markdown trong text."""
    tables = []
    block = []
    for line in text.splitlines() + [""]:
        if line.lstrip().startswith("|"):
            block.append(line.strip())
            continue
        if block:
            rows = [split_row(l) for l in block if not SEPARATOR_RE.match(l)]
            if len(rows) >= 2:  # header + it nhat 1 dong data
                tables.append((rows[0], rows[1:]))
            block = []
    return tables


def find_table(tables, keyword):
    """Bang co header chua keyword (khong phan biet hoa thuong); nhieu bang khop -> lay bang nhieu dong nhat."""
    matches = [t for t in tables if any(keyword in h.casefold() for h in t[0])]
    return max(matches, key=lambda t: len(t[1])) if matches else None


# ------------------------------------------------------------ sheet builders ---

def build_risks(text):
    """Gop bang RISK va bang GAP thanh 1 sheet, them cot Type dau tien."""
    tables = parse_tables(text)
    risk = find_table(tables, "mô tả risk")
    gap = find_table(tables, "mô tả gap")
    base = risk or gap
    if not base:
        return None

    def norm(h):
        return "Mô tả" if "mô tả" in h.casefold() else h

    headers = ["Type"] + [norm(h) for h in base[0]]
    rows, counts = [], {}
    for label, table in (("RISK", risk), ("GAP", gap)):
        if not table:
            continue
        col_of = {norm(h).casefold(): i for i, h in enumerate(table[0])}
        for r in table[1]:
            row = [label]
            for h in headers[1:]:
                i = col_of.get(h.casefold())
                row.append(clean_cell(r[i]) if i is not None and i < len(r) else "")
            rows.append(row)
        counts[label] = len(table[1])
    return headers, rows, counts


def build_plain(text, keyword):
    """Sheet 1-bang: lay nguyen bang co header chua keyword."""
    table = find_table(parse_tables(text), keyword)
    if not table:
        return None
    headers, raw = table
    rows = [[clean_cell(c) for c in r] + [""] * (len(headers) - len(r)) for r in raw]
    return headers, [r[: len(headers)] for r in rows], {}


# ----------------------------------------------------------------- styling ---

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(bold=True, color="FFFFFF")
PRIORITY_FILLS = {
    "HIGH": PatternFill("solid", fgColor="F8CBAD"),
    "MEDIUM": PatternFill("solid", fgColor="FFE699"),
    "LOW": PatternFill("solid", fgColor="C6EFCE"),
}
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

WIDE_KEYS = ("steps", "mô tả", "expected", "acceptance", "scenario",
             "precondition", "comment", "evidence", "remark", "test_data", "us name")
NARROW_KEYS = ("id", "type", "priority", "severity", "candidate", "status",
               "uat_script", "converted")


def col_width(header):
    h = header.casefold()
    if any(k in h for k in WIDE_KEYS):
        return 55
    if any(k in h for k in NARROW_KEYS):
        return 14
    return 22


def write_sheet(wb, name, headers, rows):
    ws = wb.create_sheet(name)
    ws.append(headers)
    for c, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=c)
        cell.fill, cell.font, cell.border = HEADER_FILL, HEADER_FONT, BORDER
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(c)].width = col_width(header)
    pri_col = next((i for i, h in enumerate(headers, 1) if "priority" in h.casefold()), None)
    for r, row in enumerate(rows, 2):
        for c, val in enumerate(row, 1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.border = BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            if c == pri_col:
                fill = PRIORITY_FILLS.get(val.strip().upper())
                if fill:
                    cell.fill = fill
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows) + 1}"
    return ws


# -------------------------------------------------------------------- main ---

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--module", help="ten module, dung de suy ra duong dan mac dinh trong Data/")
    ap.add_argument("--data-dir", default="Data")
    ap.add_argument("--risk", help="path file Risk-Analysis .md")
    ap.add_argument("--tc", help="path file Test-Cases .md")
    ap.add_argument("--uat", help="path file UAT-Script .md")
    ap.add_argument("--out", help="path file .xlsx output")
    args = ap.parse_args()

    if args.module:
        d, m = args.data_dir, args.module
        args.risk = args.risk or os.path.join(d, f"Risk-Analysis_{m}.md")
        args.tc = args.tc or os.path.join(d, f"Test-Cases_{m}.md")
        args.uat = args.uat or os.path.join(d, f"UAT-Script_{m}.md")
        args.out = args.out or os.path.join(d, f"QA-Deliverables_{m}.xlsx")
    if not (args.risk or args.tc or args.uat):
        ap.error("can --module hoac it nhat mot trong --risk/--tc/--uat")
    if not args.out:
        ap.error("can --out (hoac --module de dung ten mac dinh)")

    wb = Workbook()
    wb.remove(wb.active)
    summary = []

    jobs = [
        ("Risks", args.risk, lambda t: build_risks(t)),
        ("Test_Cases", args.tc, lambda t: build_plain(t, "tc_id")),
        ("UAT_Script", args.uat, lambda t: build_plain(t, "us-id")),
    ]
    for sheet, path, builder in jobs:
        if not path or not os.path.isfile(path):
            print(f"WARN: bo qua sheet {sheet} - khong tim thay file: {path}")
            continue
        built = builder(read_text(path))
        if not built:
            print(f"WARN: bo qua sheet {sheet} - khong tim thay bang hop le trong: {path}")
            continue
        headers, rows, counts = built
        write_sheet(wb, sheet, headers, rows)
        detail = f" ({', '.join(f'{k} {v}' for k, v in counts.items())})" if counts else ""
        summary.append(f"  {sheet}: {len(rows)} dong{detail} <- {path}")

    if not wb.sheetnames:
        sys.exit("ERROR: khong sheet nao duoc tao - kiem tra lai duong dan/noi dung 3 file .md")

    wb.save(args.out)
    print(f"OK: da ghi {args.out}")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
