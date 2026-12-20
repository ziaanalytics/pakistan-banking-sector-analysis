# Financial Data Sources and Verification

## Primary Sources

Standalone annual financial statements of:

- Bank Alfalah Limited (BAFL)
- Habib Bank Limited (HBL)
- MCB Bank Limited (MCB)
- Meezan Bank Limited (MEBL)
- United Bank Limited (UBL)

The analysis covers 2020–2025, with 2019 comparative
balances used for historical growth and average-balance
calculations.

## Source Documentation

- [Validated Financial Dataset](data/sources/financial_data_validated.csv)
- [Financial Source Log](data/sources/financial_source_log.csv)
- [Credit Risk Source Log](data/sources/risk_source_log.csv)
- [Risk Review Gaps](data/sources/risk_review_gaps.csv)

## Data Verification

- 665 core financial observations
- 210 accounting validation checks passed
- 120 priority credit risk and dividend observations
  available for the main analysis period

Source logs document financial disclosures,
report filenames, PDF page references, monetary
units and verification notes.

## Specific Reconciliations

Meezan Bank non-performing financing:

- 2020: PKR 14,933.473 million
- 2024: PKR 25,243.173 million
- 2025: PKR 31,018.123 million

UBL 2025 full-year dividend per share:

PKR 29.50, adjusted for the two-for-one stock split.

## Limitations

Original annual report PDFs are not redistributed.
Some direct annual report URLs are unavailable in
the published source logs.

Source reconciliation was conducted using extracted
annual report disclosures and does not constitute
an independent financial audit.

Missing observations are retained rather than
replaced with artificial estimates.
