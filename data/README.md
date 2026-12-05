# PesaPap Growth Analytics – Dataset Documentation

## 1. Project Overview

This directory contains synthetic datasets generated for the PLP Data Analytics Capstone, Track B: Fintech and Mobile Money.

The datasets simulate a mobile money platform called PesaPap. They are designed to support customer behaviour analysis, transaction performance analysis, customer retention analysis and A/B testing.

## 2. Dataset Source

- **Source:** Original synthetic data generated using `generate_data.py`.
- **Generation method:** Python with NumPy and Pandas.
- **Random seed:** 77.
- **Generation date:** 5 December 2026.
- **External data source:** None. No real customer or financial records were used.

## 3. Dataset Files

| File | Records | Description |
|---|---:|---|
| users.csv | 3,000 | Customer registration information |
| transactions.csv | 12,000 | Simulated mobile money transactions |
| experiment.csv | 3,000 | A/B experiment groups and conversion outcomes |

### users.csv

| Field | Description |
|---|---|
| user_id | Unique synthetic customer identifier |
| signup_date | Customer registration date |
| county | Customer's simulated county |
| acquisition_channel | Channel through which the customer was acquired |

### transactions.csv

| Field | Description |
|---|---|
| txn_id | Unique transaction identifier |
| user_id | Customer identifier linking to users.csv |
| txn_date | Transaction date |
| product | Mobile money service used |
| amount | Transaction amount in Kenyan Shillings (KES) |

### experiment.csv

| Field | Description |
|---|---|
| user_id | Customer identifier linking to users.csv |
| group | Experiment group A or B |
| converted | Whether the customer converted (1 = Yes, 0 = No) |

## 4. Dataset Relationships

The three datasets are related through `user_id`.

- `users.csv` contains one record per customer.
- `transactions.csv` may contain multiple transactions per customer.
- `experiment.csv` contains one experiment record per customer.

The logical primary key for users is `user_id`, while `txn_id` uniquely identifies transactions.

## 5. Licence and Usage

These datasets are synthetic and were created specifically for educational and analytical purposes.

No external dataset licence applies. They may be used for learning, analysis and demonstration within this capstone project.

## 6. Reproducing the Datasets

To regenerate the datasets:

1. Ensure Python is installed.
2. Install the required dependencies from the project's `requirements.txt`.
3. Open the project root directory in the terminal.
4. Run:

```bash
python data/generate_data.py
```

The script generates the three CSV files in this directory.

The fixed random seed (77) ensures reproducibility.

## 7. Ethics and Privacy Statement

All records in these datasets are artificially generated. They do not represent actual PesaPap customers or real financial transactions.

Privacy considerations:

- No real names, phone numbers, email addresses or account details are included.
- `user_id` values are synthetic identifiers.
- County and acquisition channel are simulated attributes.
- Analysis and reporting will focus on aggregate trends and group-level findings.
- No attempt will be made to identify real individuals.

The datasets are intended strictly for educational analysis and should not be interpreted as actual financial or customer performance data.

## 8. Limitations

- The data is simulated and may not represent real mobile money behaviour.
- Transaction amounts and customer activity are generated using artificial distributions.
- The experiment outcomes are simulated and do not establish real-world product effectiveness.
- Some generated dates may contain inconsistencies that will be investigated during the data-cleaning phase.