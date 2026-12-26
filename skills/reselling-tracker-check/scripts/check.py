"""Weekly check of the reselling tracker.

    python check.py reseller-inventory-tracker.xlsx     (needs: pip install openpyxl)
    python check.py inventory.csv                       (the Inventory tab, dates as YYYY-MM-DD)
    python check.py --test

The script only reads the file. It calculates payout and profit again from your input columns.
"""
import csv
import sys
from collections import defaultdict
from datetime import date, datetime

OLD_STOCK_DAYS = 60
# The translated trackers have the same columns in the same order. Only the words differ.
COLUMNS = ["SKU / style code", "Product", "Size", "Purchase date", "Purchase price", "Marketplace", "Listed price", "Sale date",
           "Sale price", "Fees", "Payout", "Profit", "ROI", "Days to sell", "Status", "Notes"]
SOLD = {"Sold", "Vendido", "Sprzedane", "Verkauft", "Vendu", "Venduto"}
RETURNED = {"Returned", "Devuelto", "Zwrócone", "Retourniert", "Retourné", "Reso"}


def load(path):
    if path.lower().endswith(".csv"):
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
    else:
        import openpyxl
        sheet = next(ws for ws in openpyxl.load_workbook(path) if str(ws["A1"].value).startswith("SKU"))
        rows = [list(r) for r in sheet.iter_rows(values_only=True)]
    head = [str(h or "").strip() for h in rows[0]]
    if len(head) >= len(COLUMNS) and head[0].startswith("SKU"):
        head[:len(COLUMNS)] = COLUMNS
    return [(n, dict(zip(head, r))) for n, r in enumerate(rows[1:], 2) if r and str(r[0] or "").strip()]


def number(value):
    if value in (None, ""):
        return None
    return float(value)


def day(value):
    if value in (None, ""):
        return None
    if isinstance(value, datetime):
        return value.date()
    return value if isinstance(value, date) else date.fromisoformat(str(value)[:10])


def check(rows, today):
    problems, unsold, sold = [], [], defaultdict(lambda: [0, 0.0, 0.0])
    seen = defaultdict(list)
    for n, r in rows:
        name = f"row {n} ({r['SKU / style code']}, {r['Size']})"
        cost, price, fees = (number(r[c]) for c in ("Purchase price", "Sale price", "Fees"))
        bought, sale = day(r["Purchase date"]), day(r["Sale date"])
        if cost is None:
            problems.append(f"{name}: no purchase price")
        if (sale is None) != (price is None):
            problems.append(f"{name}: sale date and sale price must both be filled or both be empty")
        if sale and fees is None:
            problems.append(f"{name}: sold without fees, so the profit is too high")
        if sale and r["Status"] not in SOLD | RETURNED:
            problems.append(f"{name}: has a sale date, but the status is {r['Status'] or 'empty'}")
        if not sale and r["Status"] in SOLD:
            problems.append(f"{name}: status is {r['Status']}, but the sale date is empty")
        if sale and bought and sale < bought:
            problems.append(f"{name}: the sale date is before the purchase date")
        if sale and price is not None:
            s = sold[r["Marketplace"] or "no marketplace"]
            s[0] += 1
            s[1] += price - (fees or 0)
            s[2] += price - (fees or 0) - (cost or 0)
        elif not sale:
            unsold.append(((today - bought).days if bought else -1, name, cost or 0))
            seen[r["SKU / style code"], r["Size"], bought, cost].append(n)
    for (sku, size, _, _), lines in seen.items():
        if len(lines) > 1:
            problems.append(f"rows {', '.join(map(str, lines))}: same code, size, date and price ({sku}, {size}). "
                            "Two pairs, or one pair typed twice?")
    return problems, sorted(unsold, reverse=True), dict(sold)


def show(problems, unsold, sold):
    print(f"Unsold: {len(unsold)} units, {sum(c for _, _, c in unsold):.2f} at cost")
    for days, name, cost in unsold:
        if days >= OLD_STOCK_DAYS:
            print(f"  {days} days in stock: {name}, cost {cost:.2f}")
    print("Sold units per marketplace (units, payout, profit)")
    for market, (n, payout, profit) in sorted(sold.items(), key=lambda x: -x[1][2]):
        print(f"  {market}: {n}, {payout:.2f}, {profit:.2f}")
    print(f"To repair: {len(problems)}")
    for p in problems:
        print("  " + p)


def test():
    cols = ["SKU / style code", "Size", "Purchase date", "Purchase price", "Marketplace", "Sale date", "Sale price", "Fees", "Status"]
    data = [["A", "42", "2026-01-01", "95", "StockX", "2026-01-20", "135", "16.2", "Sold"],
            ["B", "43", "2026-01-01", "100", "eBay", "2026-01-05", "150", "", "Listed"],
            ["C", "44", "2026-01-01", "80", "", "", "", "", "In hand"],
            ["C", "44", "2026-01-01", "80", "", "", "", "", "In hand"]]
    problems, unsold, sold = check([(n, dict(zip(cols, r))) for n, r in enumerate(data, 2)], date(2026, 3, 2))
    assert [round(v, 2) for v in sold["StockX"]] == [1, 118.8, 23.8]
    assert [d for d, _, _ in unsold] == [60, 60]
    assert len(problems) == 3, problems
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 2:
        show(*check(load(sys.argv[1]), date.today()))
    else:
        sys.exit(__doc__)
