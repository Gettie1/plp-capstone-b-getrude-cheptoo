
from pathlib import Path

import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

# Save generated CSV files in the same folder as this script
DATA_DIR = Path(__file__).resolve().parent
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Fixed seed ensures reproducible datasets
rng = np.random.default_rng(77)


# --------------------------------------------------
# 2. GENERATE USERS DATASET
# --------------------------------------------------

users = pd.DataFrame({
    "user_id": range(1, 3001),

    "signup_date": (
        pd.to_datetime("2026-01-01")
        + pd.to_timedelta(
            rng.integers(0, 120, 3000),
            unit="D"
        )
    ).strftime("%Y-%m-%d"),

    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        3000
    ),

    "acquisition_channel": rng.choice(
        ["Referral", "Social", "Agent", "Search"],
        3000
    )
})


# --------------------------------------------------
# 3. GENERATE TRANSACTIONS DATASET
# --------------------------------------------------

m = 12000

transactions = pd.DataFrame({
    "txn_id": range(1, m + 1),

    "user_id": rng.integers(1, 3001, m),

    "txn_date": (
        pd.to_datetime("2026-01-15")
        + pd.to_timedelta(
            rng.integers(0, 150, m),
            unit="D"
        )
    ).strftime("%Y-%m-%d"),

    "product": rng.choice(
        ["Airtime", "Bill Pay", "Send Money", "Merchant Pay"],
        m,
        p=[0.30, 0.20, 0.35, 0.15]
    ),

    "amount": rng.lognormal(
        mean=6.8,
        sigma=0.9,
        size=m
    ).round(0)
})


# --------------------------------------------------
# 4. GENERATE A/B EXPERIMENT DATASET
# --------------------------------------------------

experiment = pd.DataFrame({
    "user_id": range(1, 3001),

    "group": rng.choice(
        ["A", "B"],
        3000
    )
})

is_b = experiment["group"] == "B"

experiment["converted"] = np.where(
    is_b,
    rng.random(3000) < 0.14,
    rng.random(3000) < 0.11
).astype(int)


# --------------------------------------------------
# 5. SAVE DATASETS AS CSV FILES
# --------------------------------------------------

users.to_csv(DATA_DIR / "users.csv", index=False)

transactions.to_csv(
    DATA_DIR / "transactions.csv",
    index=False
)

experiment.to_csv(
    DATA_DIR / "experiment.csv",
    index=False
)


# --------------------------------------------------
# 6. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("PESAPAP DATA GENERATION COMPLETED")
print("----------------------------------")

print(f"Users records: {len(users):,}")
print(f"Transactions records: {len(transactions):,}")
print(f"Experiment records: {len(experiment):,}")

print("\nGenerated files:")
print(DATA_DIR / "users.csv")
print(DATA_DIR / "transactions.csv")
print(DATA_DIR / "experiment.csv")

print("\nTransaction products:")
print(transactions["product"].value_counts())

print("\nExperiment groups:")
print(experiment["group"].value_counts())

print("\nAll datasets generated successfully!")
