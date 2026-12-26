"""Makes the translated trackers from reseller-inventory-tracker.xlsx: python translations/build.py (needs: pip install openpyxl)"""
import re
from pathlib import Path

import openpyxl
from texts import FILES, HOWTO, KEYS, SHEET_NAMES, SHEETS, T

ROOT = Path(__file__).resolve().parent
ROWS = [1, *range(3, 13), *range(14, 18), 19, 20]

for lang, words in T.items():
    assert len(words) == len(KEYS) and len(HOWTO[lang]) == len(ROWS), lang
    tr, names = dict(zip(KEYS, words)), dict(zip(SHEETS, SHEET_NAMES[lang]))
    wb = openpyxl.load_workbook(ROOT.parent / "reseller-inventory-tracker.xlsx")
    fix = lambda f: re.sub(r"\b(Inventory|Lists)!", lambda m: names[m[1]] + "!", f)
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.value = fix(c.value) if c.value.startswith("=") else tr.get(c.value, c.value)
        for dv in ws.data_validations.dataValidation:
            dv.formula1 = fix(dv.formula1)
        for area in ws.conditional_formatting:
            for rule in area.rules:
                rule.formula = [fix(f) for f in rule.formula]
    for n, text in zip(ROWS, HOWTO[lang]):
        wb["How to use"].cell(n, 1).value = text
    for ws, row in ((wb["Inventory"], 1), (wb["Sales summary"], 16)):  # wide enough for the longer words
        for cell in ws[row]:
            col = ws.column_dimensions[cell.column_letter]
            col.width = max(col.width, len(str(cell.value)) * 1.25 + 2)
    wb["Sales summary"].column_dimensions["A"].width = 36
    for ws in wb:
        ws.title = names[ws.title]
    wb.save(ROOT / FILES[lang])
    print(FILES[lang])
