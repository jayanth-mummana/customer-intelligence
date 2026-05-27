# D2C Customer Intelligence & Retention Strategy

## Project Overview & Business Objective
This project delivers an end-to-end customer intelligence engine for a US-based Direct-to-Consumer (D2C) fashion brand. The core objective is to shift the brand away from expensive promotion dependency and toward sustainable, organic customer retention. 

## Detailed Project Architecture & Directory Structure

Customer_Intelligence/
│
├── data/                             # Data Storage Layer
│   ├── raw_dataset.csv               # Unprocessed raw transaction logs
│   ├── cleaned_dataset.csv           # Output of preprocessing script (SQL ready)
│   └── processed_dataset.csv         # Output of feature engineering (Segmentation ready)
│
├── database/                         # Relational Storage Layer
│   └── customer_intelligence.db      # Pre-compiled SQLite database file
│
├── scripts/                          # Python Processing Pipeline
│   ├── preprocessing.py              # Cleans data, formats columns, and builds base flags
│   ├── feature_engineering.py        # Computes business scoring and segments
│   └── database_push.py              # Automates table creation and schema insertion
│
├── sql/                              # Analytics & Query Layer
│   └── queries.sql                   # Production-ready business logic queries
│
├── dashboard/                        # Visual Intelligence Layer
│   └── Founder_Dashboard.pbix        # Interactive Power BI dashboard file
│
├── briefings/                        # Stakeholder Deliverables
│   ├── playbook.pdf                  # Promotion Sunset Plan & Recommendation
│   └── executive_summary.pdf         # Concise one-page executive summary
│
├── requirements.txt                  # Environment dependencies
└── README.md                         # Project documentation

## Workflow Pipeline & Data Lifecycle
The project handles data systematically through an automated data lifecycle

raw_dataset.csv
        ↓
preprocessing.py
        ↓
cleaned_dataset.csv
        ↓
feature_engineering.py
        ↓
processed_dataset.csv
        ↓
database_push.py
        ↓
customer_intelligence.db
        ↓
queries.sql
        ↓
Power BI Dashboard
        ↓
Final Business Recommendations