# Company sales analysis, 2023 to 2025

An analysis of 1,000 company sales transactions across 10 products, from January 2023 to December 2025. I cleaned the data, tested relationships in SPSS, built a Power BI dashboard and presented the findings in a 14-slide report.

![Sales Performance Dashboard](images/sales-dashboard.jpg)

## Question

Which products, departments and regions drive revenue and profit, and what is holding profit back?

## Data

One row per transaction, with: `Date`, `Product`, `Customer_Rating`, `Revenue_Before_Discount`, `Revenue_After_Discount`, `Profit_Margin` (%) and `Profit`.

The data file is not included in this repository. To rerun the analysis, put it in a `data/` folder and run `python analysis.py data/sales.sav` (needs `pandas` and `pyreadstat`).

## Method

1. Cleaned and structured the data in Excel.
2. Ran correlation tests in SPSS.
3. Built an interactive dashboard in Power BI.
4. Presented findings and recommendations in a PowerPoint report.
5. Checked the headline figures with `analysis.py`.

## Findings

- **Total revenue after discount:** 1,150,823,595. **Total profit:** 253,811,968 (a 22% margin on revenue).
- **Revenue by year:** 366.5M in 2023, 347.3M in 2024 (down 5.2%), 437.0M in 2025 (up 25.8%).
- **Profit by product:** Smartwatch, Keyboard and Router earned the most profit. Monitor and Mouse earned the least.
- **Discounts:** 81% of orders carried a discount, averaging 10% and reaching 20%.
- **Customer rating and profit:** Pearson r = 0.013, so ratings did not explain profit in this dataset.

## Recommendations

- Focus stock and marketing on high-margin, high-revenue products.
- Review discounting: 81% of orders were discounted, so small changes to the policy affect most sales.
- Expand online logistics, and grow B2B partnerships for wholesale.

## Files

- `analysis.py`: reproduces the figures above
- `images/sales-dashboard.jpg`: dashboard from the report

**Author:** Nehemiah Olaiya · [LinkedIn](https://www.linkedin.com/in/olaiya-nehemiah-6a7bba3ba)
