# Analytical data dictionary

File: `data/processed/combined_bank_performance.csv` (30 rows, 63 columns). Monetary figures in PKR million unless otherwise specified. Missing values remain blank. Percent values use percentage units (not decimals).

| Field | Unit / type | Definition | Missing (of 30) |
|---|---|---|---:|
| `Ticker` | Text | Bank trading symbol (BAFL, HBL, MCB, MEBL, UBL). | 0 |
| `Year` | Year | Financial year ended December 31. | 0 |
| `Bank` | Text | Full bank name. | 0 |
| `Banking_Type` | Text | Conventional or Islamic bank classification. | 0 |
| `Total_Assets` | PKR million | Total balance sheet assets. | 0 |
| `Total_Liabilities` | PKR million | Total balance sheet liabilities. | 0 |
| `Total_Equity` | PKR million | Total standalone equity / net assets. | 0 |
| `Deposits` | PKR million | Deposits and other accounts. | 0 |
| `Net_Advances` | PKR million | Net advances / Islamic financing after allowances. | 0 |
| `Net_Interest_Income` | PKR million | Net mark-up/interest income or Islamic net spread. | 0 |
| `Non_Interest_Income` | PKR million | Non-mark-up/interest income. | 0 |
| `Operating_Expenses` | PKR million | Operating expense line item. | 0 |
| `Profit_Before_Tax` | PKR million | Profit before taxation. | 0 |
| `Profit_After_Tax` | PKR million | Profit after taxation. | 0 |
| `EPS` | PKR/share | Reported earnings per share. | 0 |
| `Currency` | Text | Currency of monetary amounts (PKR). | 0 |
| `Monetary_Unit` | Text | Monetary balance and flow scaling (million). | 0 |
| `Statement_Type` | Text | Reporting basis (Standalone). | 0 |
| `Investments` | PKR million | Reported investment balance. | 0 |
| `Interest_Earned` | PKR million | Gross interest/mark-up earned or Islamic equivalent. | 0 |
| `Interest_Expensed` | PKR million | Interest/mark-up expensed or Islamic equivalent. | 0 |
| `Total_Income` | PKR million | Net interest income plus non-interest income. | 0 |
| `Total_Non_Interest_Expenses` | PKR million | Total non-interest/mark-up expenses, including other relevant charges. | 0 |
| `Profit_Before_Provisions` | PKR million | Total income less total non-interest expenses. | 0 |
| `Net_Provisions` | PKR million | Net impairment/provisions and other applicable charges; negative means net reversal. | 0 |
| `Tax_Expense` | PKR million | Taxation expense. | 0 |
| `Opening_Assets` | PKR million | Prior year-end total assets. | 0 |
| `Opening_Equity` | PKR million | Prior year-end equity. | 0 |
| `Average_Assets` | PKR million | Arithmetic average of opening and closing total assets. | 0 |
| `Average_Equity` | PKR million | Arithmetic average of opening and closing equity. | 0 |
| `ROA_Pct` | % | Profit after tax / average assets × 100. | 0 |
| `ROE_Pct` | % | Profit after tax / average equity × 100. | 0 |
| `Net_Profit_Margin_Pct` | % | Profit after tax / total income × 100. | 0 |
| `Effective_Tax_Rate_Pct` | % | Tax expense / profit before tax × 100. | 0 |
| `Cost_to_Income_Pct` | % | Operating expenses / total income × 100. | 0 |
| `Total_Expense_to_Income_Pct` | % | Total non-interest expenses / total income × 100. | 0 |
| `Equity_to_Assets_Pct` | % | Total equity / closing assets × 100. | 0 |
| `Liabilities_to_Assets_Pct` | % | Total liabilities / closing assets × 100. | 0 |
| `Equity_Multiplier` | Multiple (x) | Average assets / average equity. | 0 |
| `Decomposed_ROE_Pct` | % | ROA × equity multiplier. | 0 |
| `ROE_Difference` | Percentage points | Difference between direct and decomposed ROE, a reconciliation residual. | 0 |
| `Net_Advances_to_Deposits_Pct` | % | Net advances / deposits × 100. | 0 |
| `Investments_to_Assets_Pct` | % | Investments / total assets × 100. | 0 |
| `Net_Advances_to_Assets_Pct` | % | Net advances / total assets × 100. | 0 |
| `Deposits_to_Assets_Pct` | % | Deposits / total assets × 100. | 0 |
| `Deposits_to_Liabilities_Pct` | % | Deposits / total liabilities × 100. | 0 |
| `Other_Assets_Pct` | % | (Assets − investments − net advances) / total assets × 100. | 0 |
| `Total_Assets_Growth_Pct` | % | Year-over-year nominal change in total assets: (current / prior − 1) × 100. | 0 |
| `Deposits_Growth_Pct` | % | Year-over-year nominal change in deposits: (current / prior − 1) × 100. | 0 |
| `Net_Advances_Growth_Pct` | % | Year-over-year nominal change in net advances: (current / prior − 1) × 100. | 0 |
| `Investments_Growth_Pct` | % | Year-over-year nominal change in investments: (current / prior − 1) × 100. | 0 |
| `Total_Income_Growth_Pct` | % | Year-over-year nominal change in total income: (current / prior − 1) × 100. | 0 |
| `Profit_After_Tax_Growth_Pct` | % | Year-over-year nominal change in profit after tax: (current / prior − 1) × 100. | 0 |
| `Gross_Advances` | PKR million | Gross advances / Islamic financing before financing allowances. | 0 |
| `Non_Performing_Loans` | PKR million | Gross non-performing loans / Islamic financing. | 0 |
| `Capital_Adequacy_Ratio` | % | Reported standalone total regulatory CAR. | 0 |
| `Dividend_Per_Share` | PKR/share | Cash dividends attributable to year, including announced/recommended final; UBL 2025 split-adjusted. | 0 |
| `Earning_Assets` | PKR million | Reported year-end earning assets when comparable disclosure available. | 25 |
| `Stage3_Financing` | PKR million | IFRS 9 Stage 3 financing exposure; supplementary, not a general substitute for NPL. | 28 |
| `NPL_Ratio_Pct` | % | Non-performing financing / gross advances × 100. | 0 |
| `Gross_Advances_to_Deposits_Pct` | % | Gross advances / deposits × 100. | 0 |
| `Net_Provisions_to_Advances_Pct` | % | Net provisions / year-end gross advances × 100; not a pure loan impairment measure. | 0 |
| `Dividend_Payout_Pct` | % | DPS / EPS × 100; indicative, requires consistent share basis. | 0 |

## Additional exported tables

- `benchmark_2025.csv`: nine peer indicators in percentage units.
- `bank_cagr_summary.csv`: nominal compound annual growth, (2025/2020)^(1/5) − 1, multiplied by 100.
- `performance_scorecard_2025.csv`: dimension scores and composite score (0–100), ordinal rank.
- `scoring_weights.csv`: fractional scenario weights summing to one.
- `sensitivity_scores.csv`: scenario composite scores (0–100).
- `sensitivity_rankings.csv`: peer ranks from 1 (highest) to 5 (lowest).
