from pathlib import Path
import pandas as pd
import numpy as np

# =====================================================
# PROJECT PATH SETUP
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "raw_dataset.csv"

# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv(file_path)

# =====================================================
# REMOVE DUPLICATE ROWS
# =====================================================

df = df.drop_duplicates()

# =====================================================
# HANDLE MISSING VALUES
# =====================================================

# Numeric columns
numeric_cols = df.select_dtypes(include=[np.number]).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Categorical columns
categorical_cols = df.select_dtypes(
    include=['object', 'string']
).columns

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# =====================================================
# REMOVE NEGATIVE PURCHASE VALUES
# =====================================================

if 'Purchase Amount (USD)' in df.columns:

    df = df[
        df['Purchase Amount (USD)'] >= 0
    ]

# =====================================================
# STANDARDIZE COLUMN NAMES FOR SQL
# =====================================================

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace(r'[^a-zA-Z0-9_]', '', regex=True)
)

# =====================================================
# CREATE BINARY FLAGS
# =====================================================

# Discount Applied Flag
if 'discount_applied' in df.columns:

    df['discount_flag'] = np.where(
        df['discount_applied'] == 'Yes',
        1,
        0
    )

# Subscription Status Flag
if 'subscription_status' in df.columns:

    df['subscription_flag'] = np.where(
        df['subscription_status'] == 'Yes',
        1,
        0
    )

# =====================================================
# CREATE AGE GROUPS
# =====================================================

if 'age' in df.columns:

    df['age_group'] = pd.cut(
        df['age'],
        bins=[0, 18, 25, 35, 50, 100],
        labels=[
            'Teen',
            'Young_Adult',
            'Adult',
            'Mid_Age',
            'Senior'
        ]
    )

# =====================================================
# CREATE HIGH SPENDER FLAG
# =====================================================

if 'purchase_amount_usd' in df.columns:

    threshold = df['purchase_amount_usd'].quantile(0.75)

    df['high_spender_flag'] = np.where(
        df['purchase_amount_usd'] >= threshold,
        1,
        0
    )

# =====================================================
# CREATE REPEAT CUSTOMER FLAG
# =====================================================

if 'previous_purchases' in df.columns:

    df['repeat_customer_flag'] = np.where(
        df['previous_purchases'] > 10,
        1,
        0
    )

# =====================================================
# EXPORT CLEANED / PREPROCESSED DATASET
# =====================================================

output_path = BASE_DIR / "data" / "cleaned_dataset.csv"

df.to_csv(output_path, index=False)

# =====================================================
# FINAL OUTPUT
# =====================================================

print("\nPreprocessing Completed Successfully!")