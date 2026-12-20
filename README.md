# Colombian sovereign bonds | What does a 100 bp yield increase cost?
**Maria Camila Fernández Giraldo · Fixed income research · COP**

A 15-year model bond lost **6.11%** when its yield rose by one percentage point, roughly twice the **3.02%** loss on the four-year bond. The longer bond offered 1.816 percentage points more initial yield, but exposed an investor selling immediately after the shock to a larger price decline.

[Download the Excel model](https://github.com/mariacamilafernandezg-alt/colombian-sovereign-bond-valuation/raw/refs/heads/main/TES-Valuation.xlsx)

| TES reference | Model term | Base YTM | Price at −100 bp | Price at +100 bp | Change at +100 bp |
|---|---:|---:|---:|---:|---:|
| 2029 | 4 years | 11.304% | 103.15 | 96.98 | −3.02% |
| 2033 | 8 years | 12.494% | 105.06 | 95.28 | −4.72% |
| 2040 | 15 years | 13.120% | 106.77 | 93.89 | −6.11% |

## Source and model
The [Colombian Ministry of Finance auction release, 11 June 2025, page 1](https://www.minhacienda.gov.co/documents/d/portal/tes-50?download=true) provides the three cut-off yields. Each hypothetical bond pays annual coupons set equal to its starting yield to maturity (YTM), so it starts at 100 per 100 of face value. Actual TES coupon schedules and market prices differ.

The workbook discounts every coupon and principal at the shocked yield, holding cash flows constant. Longer maturities place more weight on distant payments. Positive convexity also matters. For the 15-year model, a 100 bp yield decline raises the price by 6.77%, more than the 6.11% loss from an equal yield rise.

## Reproduce
1. Open the workbook in Excel. Change D4 to 50 to test a half-point shock. B4 controls face value.
2. Compare columns F and G with E. H and I report percentage changes. The grid tests eight fixed shifts independently.
3. Run `python verify.py` with Python 3.9+ on the original workbook to check 39 cached outputs against an independent cash-flow calculation.

These are instantaneous scenarios, excluding carry, accrued interest, taxes, currency moves and transaction costs. They do not estimate default probability or forecast future returns. AI assisted with modeling, code and editing.
