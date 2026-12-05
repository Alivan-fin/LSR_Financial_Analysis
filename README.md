# LSR Financial Analysis

A Python-based financial analysis project focused on **LSR Group**, a Russian real estate development company.

The project uses the company's consolidated IFRS financial statements for 2020–2024 to calculate key financial indicators and examine the relationship between profitability, debt burden, and operating cash flow.

## Project Objectives

- Analyze the company's financial performance over five years.
- Calculate key profitability and leverage ratios.
- Examine operating cash flow and capital expenditures.
- Reconcile operating cash flow using changes in working capital, taxes, and interest paid.

## Tools and Technologies

- **Python** — financial calculations and data processing.
- **CSV** — structured storage of financial data.
- **Git and GitHub** — version control and project hosting.

## Financial Metrics

The script calculates:

- EBITDA (calculated as operating result plus depreciation and amortization)
- Gross profit margin
- Operating profit margin
- EBITDA margin
- Net profit margin
- Total debt and net debt
- Debt / EBITDA
- Net Debt / EBITDA
- EBITDA / Interest Paid
- Operating Cash Flow (CFO)
- Cash Flow after Capital Expenditures

It also reconstructs operating cash flow using operating profit before working capital changes, changes in working capital and provisions, income tax paid, and interest paid.

The reconstructed cash flow matches the reported operating cash flow for all five years (2020–2024), with a difference of zero in each year.

## Project Structure

```text
LSR_Financial_Analysis/
│
├── data/
│   └── lsr_financial_data.csv
│
├── main.py
└── README.md
```

## Data Sources

The financial data was collected manually from LSR Group's consolidated IFRS financial statements for 2020–2024.

All monetary values are presented in **RUB millions**.

## Methodological Notes

- EBITDA is independently calculated as operating result plus depreciation and amortization. It may differ from company-reported Adjusted EBITDA.
- Net debt is calculated excluding restricted escrow cash.
- EBITDA / Interest Paid is an analytical indicator, not the conventional EBIT / Interest Expense coverage ratio.
- Cash Flow after CapEx is calculated as operating cash flow less capital expenditures. It should not be interpreted as a complete FCFF or FCFE measure.
- Historical financial figures are used for independent analytical purposes.

## Key Findings

The initial five-year analysis indicates:

- EBITDA increased from RUB 24.7 billion in 2020 to RUB 67.9 billion in 2024.
- EBITDA margin increased from 20.89% to 28.39%.
- Net debt increased from RUB 28.8 billion in 2020 to RUB 210.7 billion in 2024.
- Net Debt / EBITDA reached 5.24x in 2022 and stood at 3.10x in 2024.
- Operating cash flow was negative in 2024 despite the highest EBITDA in the analyzed period, largely due to substantial cash outflows related to working capital.

## Financial Data Visualization

### 1. EBITDA and EBITDA Margin
![EBITDA and EBITDA Margin](charts/ebitda_margin.png)

### 2. Net Debt and Net Debt / EBITDA
![Net Debt and Net Debt / EBITDA](charts/net_debt.png)

### 3. Operating Cash Flow and CapEx
![CFO and CapEx](charts/cfo_capex.png)

## Project Status

**Initial analytical version.**

Further development may include data visualization, additional financial ratios, and more detailed analysis of working capital and cash flow dynamics.