from pathlib import Path
import pandas as pd
import numpy as np

# =====================================================
# PROJECT PATH SETUP
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "cleaned_dataset.csv"

# =====================================================
# LOAD CLEANED DATASET
# =====================================================

df = pd.read_csv(file_path)

# =====================================================
# CUSTOMER LEVEL AGGREGATION
# =====================================================

customer_df = df.groupby('customer_id').agg({
    'purchase_amount_usd': ['sum', 'mean'],
    'previous_purchases': 'max',
    'review_rating': 'mean',
    'discount_flag': 'mean',
    'category': pd.Series.nunique
}).reset_index()

# =====================================================
# FLATTEN COLUMN NAMES
# =====================================================

customer_df.columns = [
    'customer_id',
    'total_spend',
    'avg_order_value',
    'previous_purchases',
    'avg_review_rating',
    'promo_dependency',
    'category_diversity'
]

# =====================================================
# NORMALIZATION FUNCTION
# =====================================================

def normalize(series):

    return (
        (series - series.min()) /
        (series.max() - series.min())
    )

# =====================================================
# NORMALIZED VARIABLES
# =====================================================

customer_df['norm_spend'] = normalize(
    customer_df['total_spend']
)

customer_df['norm_purchases'] = normalize(
    customer_df['previous_purchases']
)

customer_df['norm_rating'] = normalize(
    customer_df['avg_review_rating']
)

customer_df['norm_aov'] = normalize(
    customer_df['avg_order_value']
)

# =====================================================
# FEATURE ENGINEERING
# =====================================================

customer_df['retention_score'] = (
    0.6 * customer_df['previous_purchases'] +
    0.4 * customer_df['avg_review_rating']
)

customer_df['high_value_score'] = (
    (
        0.5 * customer_df['norm_spend'] +
        0.3 * customer_df['norm_purchases'] +
        0.2 * customer_df['norm_rating']
    ) * 100
)

customer_df['margin_risk'] = (
    customer_df['promo_dependency'] *
    (1 - customer_df['norm_purchases'])
)

customer_df['organic_demand_score'] = (
    customer_df['total_spend'] *
    (1 - customer_df['promo_dependency'])
)

customer_df['cross_sell_potential'] = (
    customer_df['total_spend'] /
    (customer_df['category_diversity'] + 1)
)

customer_df['subscription_probability'] = (
    customer_df['norm_purchases']
)

# =====================================================
# CUSTOMER SEGMENTS
# =====================================================

conditions = [

    (
        (customer_df['high_value_score'] > 60) &
        (customer_df['promo_dependency'] < 0.50) &
        (customer_df['retention_score'] > 15)
    ),

    (
        customer_df['promo_dependency'] > 0.75
    ),

    (
        (
            customer_df['avg_review_rating'] < 3.8
        ) &
        (
            customer_df['norm_purchases'] < 0.35
        )
    )
]

choices = [
    'Premium',
    'Discount_Dependent',
    'Disengaged'
]

customer_df['customer_segment'] = np.select(
    conditions,
    choices,
    default='Moderate'
)

# =====================================================
# MERGE BACK INTO ORIGINAL DATASET
# =====================================================

final_df = df.merge(
    customer_df,
    on='customer_id',
    how='left'
)

# =====================================================
# SAVE PROCESSED DATASET
# =====================================================

output_path = BASE_DIR / "data" / "processed_dataset.csv"

final_df.to_csv(output_path, index=False)

# =====================================================
# FINAL OUTPUT
# =====================================================

print("\nFeature Engineering Completed Successfully!")