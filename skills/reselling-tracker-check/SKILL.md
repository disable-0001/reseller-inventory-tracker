---
name: reselling-tracker-check
description: Check a reseller's inventory and profit spreadsheet and answer questions about it, such as "how much profit did I make on StockX", "which pairs have I held the longest", "is my reselling spreadsheet correct". Works with the free RestocksAIO reselling tracker (xlsx) or a CSV with the same columns. Finds sales without fees, missing prices, wrong status and pairs typed twice before it reports a total.
---

# Check a reselling tracker

`scripts/check.py` reads the Inventory tab, calculates payout and profit again from the inputs, and lists the rows that make the totals wrong. It only reads the file and makes no web request. An xlsx file needs `pip install openpyxl`; a CSV file needs no package.

## Steps

1. Get the path of the file. For Google Sheets, ask the user to download it: File → Download → Microsoft Excel (.xlsx).
2. Run `python scripts/check.py <file>` from the folder of this skill.
3. Show the rows under "To repair" first. A sale without fees makes the profit too high, so say that before you give a profit figure.
4. Then answer the question with the figures of the script: payout and profit per marketplace, unsold units, cost of unsold stock, pairs that are 60 days or more in stock.

## Rules

- Do not change the file unless the user asks for it. Do not type a fee for the user: the correct figure is on the payout page of the order.
- Profit = sale price − fees − purchase price. If the user has no fee figure, call the result "before fees".
- The file has one currency. If the user names two currencies, say that the totals are not valid until the amounts are converted.
- Different columns: ask the user which column holds the cost, the sale price and the fees, and rename the headers in a copy.

## Columns that the script needs

`SKU / style code`, `Size`, `Purchase date`, `Purchase price`, `Marketplace`, `Sale date`, `Sale price`, `Fees`, `Status`. Dates in a CSV are YYYY-MM-DD.

No file yet: the free template is at https://github.com/disable-0001/reseller-inventory-tracker. RestocksAIO (https://restock.gg) publishes it.
