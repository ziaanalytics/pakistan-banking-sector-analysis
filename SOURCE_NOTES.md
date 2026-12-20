# Source notes and completion checklist

Primary inputs: bank standalone annual reports for BAFL, HBL, MCB, MEBL and UBL, 2020–2025, with 2019 comparative/opening balance information for average-balance metrics. Exact source report filenames, PDF pages and units are in the extraction logs on Drive. This release package includes the user-exported analytical CSVs, not a complete original-source archive.

Copy the following from `MyDrive/Pakistan_Banking_Project/` before publishing:
- `checkpoints/validated_core_data/financial_data_validated.csv` and `financial_source_log.csv` → `data/sources/` (confirm filenames in Drive).
- `checkpoints/credit_risk/final_data/risk_source_log.csv` and `risk_review_gaps.csv` → `data/sources/`.
- The original Colab notebooks (locate in Drive, download .ipynb copies) → `notebooks/`.
- Optional: original project visualizations from saved checkpoints → `visualizations/`.

Specific reconciliations: Meezan 2020 NPL = PKR 14,933.473 million (2020 report PDF p175); 2024 = 25,243.173 and 2025 = 31,018.123 million (2025 report PDF p276). UBL 2025 full-year DPS = PKR 29.50 on post-split basis (2025 report PDF pp13,45,65,88): 11/2 + 8 + 8 + 8. The report uses extracted disclosure evidence; original report URLs were not independently verified in this preparation. A few previously extracted values were rounded as reported or calculated from disclosed component balances (see source log).
