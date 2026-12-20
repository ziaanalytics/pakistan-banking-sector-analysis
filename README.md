# Pakistan Banking Sector Analysis | 2020–2025

**Ziaullah Khan | Economics, finance and data analytics**

A comparative study of five Pakistani listed banks: Bank Alfalah (BAFL), Habib Bank (HBL), MCB Bank (MCB), Meezan Bank (MEBL) and United Bank (UBL). This portfolio project uses standalone annual financial disclosures to examine profitability, operating efficiency, growth, lending, asset quality and capital strength.

**[Live Interactive Dashboard](https://ziaanalytics.github.io/pakistan-banking-sector-analysis/)** · **[Executive report](reports/executive_report.pdf)** · **[Data dictionary](data_dictionary.md)**

The dashboard is self-contained and runs offline. For a public GitHub Pages deployment, use the main branch and `/docs` folder in repository Settings → Pages. Open the resulting Pages URL after GitHub builds it.

## Dataset and quality

- 30 bank-year records (2020–2025); original extraction also includes 2019 baseline observations.
- 63 columns in the combined analysis dataset.
- 665 core observations in the 35-row extraction; 120/120 priority risk observations complete for 2020–2025.
- 210 accounting checks passed in the original 35-row notebook; all 180 corresponding checks independently recomputed on the supplied 30-row export.
- 25 earning-asset observations are missing, and Stage 3 financing is recorded separately for two Meezan bank-years. Neither is used in the composite index.

Monetary balances and flows are PKR million; EPS and DPS are PKR/share. Financial statements are standalone rather than consolidated. Sources were checked against extracted annual report text, not independently audited by this project.

## Key results (2025)

| Bank | ROA % | ROE % | Cost/income % | NPL % | CAR % | Balanced score /100 |
|---|---:|---:|---:|---:|---:|---:|
| BAFL | 0.75 | 15.09 | 63.40 | 4.12 | 15.87 | 15.00 |
| HBL | 0.97 | 15.17 | 54.70 | 4.55 | 18.98 | 40.00 |
| MCB | 1.82 | 18.50 | 37.73 | 6.76 | 19.53 | 48.33 |
| MEBL | 2.04 | 33.84 | 28.93 | 1.84 | 19.20 | 78.33 |
| UBL | 1.24 | 31.41 | 31.03 | 7.50 | 21.00 | 68.33 |

Meezan led on profitability metrics, efficiency and low non-performing financing. UBL led on 2025 CAR and reported asset, deposit and profit growth. UBL's asset CAGR was 43.84% and profit CAGR was 43.69% between 2020 and 2025. These are nominal accounting growth rates, not organic-growth estimates.

![2025 peer score and risk comparison](visualizations/peer_scorecard.png)

## Method

1. Collect annual reports and identify standalone statement pages; extract numerical disclosures with PyMuPDF and reviewed source records.
2. Standardize units, reconcile accounting identities, inspect unusual growth and preserve unknown values as missing.
3. Calculate average-balance ROA/ROE, cost/income, asset allocation, growth and risk ratios using pandas.
4. Compare nine metrics with peer medians, reversing the direction of NPL and cost/income.
5. Normalize each metric to a relative rank score from 0–100, averaging ties. Average metrics within five dimensions, and weight each dimension 20% in the balanced scenario.
6. Test profitability-, risk- and growth-focused weighting scenarios. Meezan ranks first in three; UBL ranks first in the growth case. MCB/HBL/BAFL remain third/fourth/fifth across these scenarios.

## Repository contents

```
data/processed/    Supplied combined dataset and scorecard CSVs
docs/index.html    Interactive offline dashboard (GitHub Pages)
reports/           Executive research report
visualizations/    Recreated chart from the supplied results
src/               Reproducible export validation
data_dictionary.md Definitions, formulas and missingness
```

Run the export checks from the repository root:

```sh
python -m pip install -r requirements.txt
python src/validate_export.py
```

## Reproducibility

The repository includes six original analytical notebooks
and an additional public reproducibility notebook.

[Run the reproducible analysis in Google Colab](https://colab.research.google.com/github/ziaanalytics/pakistan-banking-sector-analysis/blob/main/notebooks/07_reproducible_bank_analysis.ipynb)

The public notebook requires no personal Google Drive
access and reconstructs:

- 665 core financial source observations
- 210 accounting validation checks
- Financial profitability and credit risk ratios
- The integrated 30-record, 63-column dataset
- Composite performance scores
- All four weighting sensitivity scenarios

The original annual report PDFs are not redistributed.
The notebook validates reviewed extraction records and
reproduces analytical results rather than independently
auditing the original financial statements.

## Limitations

The five-bank sample is not the whole sector. Islamic financing and conventional lending may differ in reporting and risk profiles. Growth is nominal, potentially affected by structural changes and not inflation-adjusted. The index is a descriptive ordinal ranking under selected weights; it does not preserve the magnitude of differences, measure absolute safety or constitute a credit rating. CAR is the reported ratio, not an assessment of compliance with bank-specific requirements. Net provisions can contain non-loan impairments. Historical per-share comparisons require consistent corporate-action adjustments; UBL 2025 DPS is adjusted for its two-for-one split, while earlier values are as reported. Earning assets are too incomplete for consistent NIM comparison. No predictions, investment recommendations or causal conclusions are made.
