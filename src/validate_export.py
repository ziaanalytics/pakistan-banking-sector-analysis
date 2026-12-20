"""Recheck the supplied analysis export, not the original PDF source extraction."""
from pathlib import Path
import numpy as np
import pandas as pd

base = Path(__file__).resolve().parents[1] / "data" / "processed"
d = pd.read_csv(base / "combined_bank_performance.csv")
assert len(d) == 30 and len(d.columns) == 63
assert not d.duplicated(["Ticker", "Year"]).any()
assert set(d.Ticker) == {"BAFL","HBL","MCB","MEBL","UBL"}
assert set(d.Year) == set(range(2020, 2026))
assert d.groupby("Ticker").size().eq(6).all()
residuals = {
    "Balance sheet": d.Total_Assets-d.Total_Liabilities-d.Total_Equity,
    "Net interest": d.Interest_Earned-d.Interest_Expensed-d.Net_Interest_Income,
    "Total income": d.Net_Interest_Income+d.Non_Interest_Income-d.Total_Income,
    "Profit before provisions": d.Total_Income-d.Total_Non_Interest_Expenses-d.Profit_Before_Provisions,
    "Profit before tax": d.Profit_Before_Provisions-d.Net_Provisions-d.Profit_Before_Tax,
    "Profit after tax": d.Profit_Before_Tax-d.Tax_Expense-d.Profit_After_Tax,
}
for check, values in residuals.items():
    assert np.allclose(values, 0, atol=0.01, rtol=0), check
assert d[["Gross_Advances","Non_Performing_Loans","Capital_Adequacy_Ratio","Dividend_Per_Share"]].notna().all().all()
assert d.Gross_Advances.ge(d.Net_Advances).all()
assert d.Non_Performing_Loans.between(0,d.Gross_Advances).all()
assert np.allclose(d.NPL_Ratio_Pct,100*d.Non_Performing_Loans/d.Gross_Advances)
b = pd.read_csv(base/"benchmark_2025.csv").set_index("Ticker")
assert np.allclose(b, d.query("Year == 2025").set_index("Ticker").loc[b.index,b.columns])
w = pd.read_csv(base/"scoring_weights.csv",index_col=0)
s = pd.read_csv(base/"performance_scorecard_2025.csv").set_index("Ticker")
scores = pd.read_csv(base/"sensitivity_scores.csv").set_index("Ticker")
ranks = pd.read_csv(base/"sensitivity_rankings.csv").set_index("Ticker")
assert np.allclose(w.sum(),1)
assert np.allclose(s[w.index] @ w,scores.loc[s.index,w.columns])
assert (scores.rank(ascending=False,method="min").astype(int)==ranks.loc[scores.index,scores.columns]).all().all()
print("PASS: 180 accounting identities and priority, benchmark and sensitivity consistency checks.")
