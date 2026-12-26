# Reselling tracker spreadsheet for Google Sheets and Excel

[Español](README.es.md) · [Polski](README.pl.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md)

A free inventory and profit spreadsheet for sneaker and streetwear resellers. You type the purchase and the sale of each pair. The formulas calculate payout, profit, ROI and days to sell, and add up your sales per marketplace and per month.

**[Copy the template to your Google Drive](https://docs.google.com/spreadsheets/d/11fU_LcEjuqec4aoZA--Q4jZcHK5c0q6f7_Lgd8hYI5I/copy)** (Google Sheets, one click)

**[Download reseller-inventory-tracker.xlsx](https://github.com/disable-0001/reseller-inventory-tracker/raw/main/reseller-inventory-tracker.xlsx)** (82 KB, no macros, no scripts, no sign-up)

![Inventory tab: six example pairs with purchase price, marketplace, sale price, fees and the calculated payout, profit, ROI and days to sell](images/inventory-tab.png)

*The figures in the pictures are examples. The decimal sign follows the language of your computer.*

## Open it

- **Google Sheets:** [make a copy](https://docs.google.com/spreadsheets/d/11fU_LcEjuqec4aoZA--Q4jZcHK5c0q6f7_Lgd8hYI5I/copy) of the template, or [look at it](https://docs.google.com/spreadsheets/d/11fU_LcEjuqec4aoZA--Q4jZcHK5c0q6f7_Lgd8hYI5I/edit) first.
- **Excel:** open the file and click Enable Editing.
- **LibreOffice Calc and Apple Numbers** open it too.
- **Other languages:** the folder [translations](translations) holds the same file in Spanish, Polish, German, French and Italian.

Delete the two example rows before you start. The file has 1,000 prepared rows. After row 1,000, copy the formulas of the last row down.

## Columns of the Inventory tab

| Column | You type it, or a formula | What it holds |
|---|---|---|
| SKU / style code | type | The code of the manufacturer, for example DD1391-100 |
| Product | type | A name that you can read |
| Size | type | The size with its system: EU 42.5, US 9, UK 8 |
| Purchase date, Purchase price | type | The price includes the shipping and import costs that you paid |
| Marketplace | list | Where the pair sold, or where it is listed now |
| Listed price | type | Your current ask |
| Sale date, Sale price | type | Leave both empty until the pair sells |
| Fees | type | All deductions of the order: commission, payment, shipping, cash-out |
| Payout | formula | `=IF(I2="","",I2-N(J2))` |
| Profit | formula | `=IF(OR(K2="",E2=""),"",K2-E2)` |
| ROI | formula | `=IF(OR(L2="",N(E2)=0),"",L2/E2)` |
| Days to sell | formula | `=IF(OR(D2="",H2=""),"",H2-D2)` |
| Status | list | In hand, Listed, Sold, Returned |
| Notes | type | Order number, defects, other sites where the pair is listed |

**Example:** you buy a pair for 95 and sell it for 135. The marketplace keeps 16.20. The payout is 135 − 16.20 = 118.80. The profit is 118.80 − 95 = 23.80. The ROI is 23.80 / 95 = 25.1 %.

## Sales summary tab

![Sales summary tab: totals, then units sold, revenue, fees, payout, profit and average days for each marketplace](images/sales-summary-tab.png)

The tab needs one input: the year of the monthly table (cell B37). It shows the units sold and unsold, the money in unsold stock, and the revenue, fees, payout and profit. Change the marketplace list on the Lists tab, and the table follows it.

## Three rules

1. **One row is one pair.** Two pairs of the same code and size are two rows.
2. **A second listing is not a second row.** A pair that is live on three marketplaces is one row. Write the other sites in Notes.
3. **Copy the fees from the payout of the order.** Do not use a fixed percentage. The fee depends on the marketplace, your seller level, your country and the shipping method. The table [sneaker-marketplace-fees](https://github.com/disable-0001/sneaker-marketplace-fees) shows the published fees of the large marketplaces.

A business in the EU that buys from private sellers can often pay VAT on the margin only. [vat-margin-scheme-calculator](https://github.com/disable-0001/vat-margin-scheme-calculator) calculates that VAT for one pair or for a CSV list.

## Weekly check with Python (optional)

`check.py` reads the file and lists the rows that make the totals wrong: a sale without fees, a sale date without a price, a status that does not match, the same pair typed twice. It also shows the unsold pairs that are 60 days or more in stock. It changes nothing in the file.

```sh
pip install openpyxl
python check.py reseller-inventory-tracker.xlsx
python check.py inventory.csv      # an export of the Inventory tab, dates as YYYY-MM-DD, no package needed
python check.py --test
```

The same check is an agent skill for Claude Code, Codex and Cursor: `npx skills add disable-0001/reseller-inventory-tracker`.

## Questions

**How do I calculate the profit of a resale?**
Profit = sale price − all marketplace deductions − what the pair cost you. The tracker calculates it in two steps, payout and then profit, so that you can compare the payout with your bank account.

**Can I use two currencies?**
Not in one file. Convert each amount to one currency before you type it. If you do not, the totals mix units.

**Does the file update itself when a pair sells?**
No. A spreadsheet does not receive a sale from StockX, eBay or Vinted, and it does not remove the listing from the other sites. You do that by hand.

**When is a spreadsheet not enough?**
When the same pair is live on several marketplaces and a late update costs you an order. [This comparison](https://restock.gg/compare/spreadsheets-vs-restocksaio) shows what changes with inventory software.

## About

[RestocksAIO](https://restock.gg), inventory and listing software for resellers, made this file and publishes it here. The [guide on restock.gg](https://restock.gg/blog/sneaker-inventory-spreadsheet-template-vs-software) explains a daily workflow with the tracker. The spreadsheet does not need the software.

Licence: the spreadsheet and the text are CC BY 4.0, `check.py` is MIT. Errors and wishes: open an issue.
